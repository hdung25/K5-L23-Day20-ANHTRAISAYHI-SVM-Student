"""Local privacy draft from manually inspected frames; no face-recognition model.

Uses stdlib and the existing make_clips FFmpeg helpers. Original clips stay intact.
Masks deliberately cover people/vehicle clusters and require visual review.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from svmlab.make_clips import _run, cut_cmd

# Keyframes use source pixel coordinates (1280x720), inclusive active ranges.
# A region covers a privacy-sensitive cluster, not a Road annotation class.
REGIONS = {
    "clip_086": [
        {"span": [0, 10], "keys": {0: [0, 392, 360, 625], 5: [0, 405, 355, 650], 10: [0, 430, 175, 660]}},
        {"span": [0, 49], "keys": {0: [280, 375, 485, 720], 10: [465, 406, 610, 682], 20: [620, 424, 760, 635], 30: [735, 432, 865, 607], 40: [760, 436, 885, 608], 49: [765, 445, 910, 655]}},
        {"span": [0, 49], "keys": {0: [510, 435, 735, 540], 20: [510, 430, 745, 545], 49: [510, 425, 775, 560]}},
        {"span": [0, 49], "keys": {0: [755, 418, 1280, 600], 15: [775, 430, 1280, 615], 30: [765, 418, 1280, 635], 49: [800, 415, 1280, 695]}},
        {"span": [3, 16], "keys": {3: [0, 420, 315, 595], 10: [0, 410, 320, 620], 16: [0, 445, 245, 640]}},
        {"span": [17, 27], "keys": {17: [180, 427, 370, 555], 22: [0, 405, 380, 635], 27: [0, 470, 100, 655]}},
        {"span": [0, 49], "keys": {0: [0, 420, 115, 570], 25: [0, 420, 340, 550], 49: [0, 435, 435, 605]}},
    ],
    "clip_226": [
        {"span": [0, 12], "keys": {0: [0, 350, 460, 560], 5: [0, 345, 450, 595], 10: [0, 360, 190, 660], 12: [0, 395, 145, 690]}},
        {"span": [0, 49], "keys": {0: [500, 420, 850, 530], 10: [410, 410, 870, 565], 20: [245, 395, 850, 590], 30: [0, 390, 835, 650], 40: [0, 435, 560, 630], 49: [0, 445, 225, 640]}},
        {"span": [8, 18], "keys": {8: [430, 430, 600, 575], 12: [60, 395, 480, 720], 18: [0, 430, 145, 720]}},
        {"span": [12, 34], "keys": {12: [380, 430, 630, 580], 20: [0, 350, 570, 720], 28: [0, 305, 635, 720], 34: [0, 385, 335, 720]}},
        {"span": [0, 49], "keys": {0: [765, 425, 920, 550], 20: [830, 425, 1080, 595], 30: [835, 432, 1140, 620], 40: [815, 430, 1280, 640], 49: [1085, 420, 1280, 660]}},
        {"span": [10, 49], "keys": {10: [900, 425, 1130, 565], 25: [850, 430, 1150, 580], 35: [520, 440, 1030, 630], 49: [0, 430, 1140, 695]}},
        {"span": [0, 49], "keys": {0: [235, 420, 420, 515], 15: [345, 440, 570, 565], 30: [0, 470, 210, 630], 49: [0, 470, 80, 640]}},
    ],
    "clip_357": [
        {"span": [0, 12], "keys": {0: [235, 335, 480, 635], 4: [410, 343, 590, 570], 8: [545, 355, 680, 535], 12: [580, 370, 700, 520]}},
        {"span": [1, 16], "keys": {1: [0, 335, 160, 650], 5: [215, 340, 470, 595], 10: [500, 365, 665, 535], 16: [575, 380, 695, 525]}},
        {"span": [0, 49], "keys": {0: [735, 360, 900, 505], 15: [685, 350, 870, 495], 30: [680, 345, 865, 500], 49: [690, 340, 900, 525]}},
        {"span": [0, 49], "keys": {0: [1040, 390, 1280, 475], 10: [1050, 395, 1280, 475], 20: [1160, 395, 1280, 495], 49: [1200, 405, 1280, 495]}},
        {"span": [21, 49], "keys": {21: [0, 335, 140, 665], 25: [135, 335, 380, 650], 30: [360, 350, 540, 595], 40: [545, 370, 655, 555], 49: [585, 365, 735, 565]}},
        {"span": [0, 49], "keys": {0: [1080, 365, 1155, 425], 15: [1100, 350, 1215, 430], 30: [1170, 340, 1280, 430], 49: [1250, 350, 1280, 430]}},
        {"span": [36, 49], "keys": {36: [825, 370, 960, 565], 42: [885, 350, 1090, 620], 49: [1080, 325, 1280, 690]}},
    ],
}


def box_at(region, frame):
    keys = sorted(region["keys"])
    left = max((k for k in keys if k <= frame), default=keys[0])
    right = min((k for k in keys if k >= frame), default=keys[-1])
    a, b = region["keys"][left], region["keys"][right]
    t = (frame - left) / (right - left) if right != left else 0
    return [round(x + (y - x) * t) for x, y in zip(a, b)]


def main():
    out = ROOT / "data/privacy_draft"
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"status": "draft_requires_visual_QA", "method": "manual cluster masks, gaussian sigma 30", "clips": {}}
    for clip, regions in REGIONS.items():
        masks = out / (clip + "_masks")
        masks.mkdir(exist_ok=True)
        frame_boxes = []
        for f in range(50):
            pixels = bytearray(1280 * 720)
            boxes = []
            for region in regions:
                if not region["span"][0] <= f <= region["span"][1]:
                    continue
                x1, y1, x2, y2 = box_at(region, f)
                x1, x2 = max(0, x1 - 12), min(1280, x2 + 12)
                y1, y2 = max(0, y1 - 12), min(720, y2 + 12)
                for y in range(y1, y2):
                    pixels[y * 1280 + x1:y * 1280 + x2] = b"\xff" * (x2 - x1)
                boxes.append([x1, y1, x2, y2])
            (masks / f"{f:03d}.pgm").write_bytes(b"P5\n1280 720\n255\n" + pixels)
            frame_boxes.append(boxes)
        src = ROOT / "data/clips" / (clip + ".mp4")
        dst = out / (clip + ".mp4")
        cmd = cut_cmd(str(src), 0, str(dst))
        vf = cmd.index("-vf")
        cmd[vf:vf + 2] = [
            "-framerate", "5", "-i", str(masks / "%03d.pgm"),
            "-filter_complex", "[0:v]format=gbrp,split[clean][b];[b]gblur=sigma=30[blur];[1:v]format=gbrp[mask];[clean][blur][mask]maskedmerge,format=yuv420p[v]",
            "-map", "[v]", "-frames:v", "50",
        ]
        rc = _run(cmd, False)
        if rc:
            return rc
        manifest["clips"][clip] = {"source": str(src.relative_to(ROOT)), "output": str(dst.relative_to(ROOT)), "frame_boxes": frame_boxes}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Created 3 LOCAL DRAFT videos; visual QA required before use in CVAT.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
