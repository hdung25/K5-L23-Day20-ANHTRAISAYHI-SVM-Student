"""Trợ lý kiểm định XML & lấy mẫu phân tầng QC 2 cho nhóm N99 (Day 20 · L2).

Chỉ dùng thư viện chuẩn Python 3.10+ và đọc XML thật qua `svmlab.cvat_video`.
KHÔNG bịa nhãn hay kết quả QC: công cụ chỉ kiểm tra kỹ thuật XML và gợi ý tọa độ
`(clip, frame, track_id, label)` phân tầng đầu/giữa/cuối để Reviewer mở đúng frame
trong CVAT tự chấm và điền vào `work/<who>/qc2_<who>.csv`.

Lệnh hỗ trợ:
  1. `py scripts/qa_helper.py check-xml [đường dẫn file/thư mục]`
     - Kiểm tra chuẩn CVAT for video 1.1, đủ 50 frame, chỉ dùng 5 lớp đã chọn
       (`lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`),
       không chứa lớp xe/người, và chạy `check_tracks` báo ứng viên QCV-21..24.
  2. `py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_011_dung.xml --n 10 --prefix QC-Q`
     - Chọn ngẫu nhiên phân tầng (đầu 0–15 / giữa 16–33 / cuối 34–49, ưu tiên đa dạng lớp & track)
       ra đúng N tọa độ thật tồn tại trong XML v1 để Reviewer kiểm trong CVAT (để trống kết quả
       lỗi cho Reviewer tự xác nhận).
"""
from __future__ import annotations

import argparse
import csv
import io
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from svmlab import check_tracks as ct  # noqa: E402
from svmlab import cvat_video as cv  # noqa: E402

ALLOWED_5_CLASSES = {"lane", "road_curb", "traffic_light", "traffic_sign", "road_arrow"}
QC2_HEADER = ["label_id", "clip", "frame", "track_id", "label", "qc_code", "severity", "rule_id", "ambiguous_pending", "note"]


def _collect_xmls(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            out.extend(sorted(p.rglob("*.xml")))
        elif p.is_file():
            out.append(p)
    return out


def cmd_check_xml(args: argparse.Namespace) -> int:
    targets = _collect_xmls(args.paths or ["submission/cvat_export", "submission/prelabel"])
    if not targets:
        print("Chưa tìm thấy file .xml nào trong đường dẫn chỉ định.")
        return 0

    bad_count = 0
    for xml_path in targets:
        rel = xml_path.relative_to(ROOT) if xml_path.is_absolute() and ROOT in xml_path.parents else xml_path
        print(f"\n=== KIỂM TRA: {rel} ===")
        try:
            video = cv.load(xml_path)
        except Exception as exc:
            print(f"  [LỖI ĐỊNH DẠNG] {exc}")
            bad_count += 1
            continue

        issues: list[str] = []
        if video.n_frames != 50:
            issues.append(f"Số frame = {video.n_frames}/50 (phải xuất đủ 50 frame)")

        label_counts: Counter[str] = Counter()
        extra_classes: set[str] = set()
        for track in video.tracks:
            label_counts[track.label] += 1
            if track.label not in ALLOWED_5_CLASSES:
                extra_classes.add(track.label)

        if extra_classes:
            issues.append(
                f"Có lớp ngoài 5 lớp Guideline N99: {sorted(extra_classes)} "
                f"(chỉ được dùng {sorted(ALLOWED_5_CLASSES)})"
            )

        candidates = ct.run_checks(video)
        print(f"  Task: {video.name!r} | Frames: {video.n_frames} | Tracks: {len(video.tracks)} | Phân bố lớp: {dict(label_counts)}")
        if issues:
            bad_count += 1
            for it in issues:
                print(f"  [LỖI] {it}")
        else:
            print("  [OK] Định dạng CVAT video 1.1, đủ 50 frame, đúng 5 lớp Guideline N99.")

        if candidates:
            print(f"  [CẢNH BÁO TRACK] Phát hiện {len(candidates)} ứng viên QCV-21..24 (mở CVAT kiểm tra):")
            for c in candidates[:15]:
                print(f"    - {c.code} ({c.severity}) | track #{c.track} {c.label} f{c.frame}: {c.detail}")
            if len(candidates) > 15:
                print(f"    ... và {len(candidates) - 15} ứng viên nữa (chạy `py -m svmlab.check_tracks {rel}` để xem hết).")
        else:
            print("  [OK] Không phát hiện ứng viên lỗi QCV-21..24.")

    return 1 if bad_count else 0


def _bucket(frame: int) -> int:
    if frame <= 15:
        return 0  # đầu clip
    if frame <= 33:
        return 1  # giữa clip
    return 2      # cuối clip


def cmd_sample_qc(args: argparse.Namespace) -> int:
    xml_path = Path(args.xml)
    if not xml_path.is_file():
        print(f"[LỖI] Không thấy file {xml_path}", file=sys.stderr)
        return 2

    video = cv.load(xml_path)
    clip_name = args.clip
    if not clip_name:
        parts = xml_path.stem.split("_")
        # N99_clip_011_dung -> clip_011
        if len(parts) >= 4 and parts[1].lower() == "clip":
            clip_name = f"{parts[1]}_{parts[2]}"
        else:
            clip_name = video.name

    # Thu thập tất cả nhãn hiển thị (frame, track_id, label)
    buckets: dict[int, list[tuple[int, int, str]]] = {0: [], 1: [], 2: []}
    for track in video.tracks:
        if track.label not in ALLOWED_5_CLASSES:
            continue
        for frame_idx in sorted(track.shapes.keys()):
            buckets[_bucket(frame_idx)].append((frame_idx, track.id, track.label))

    rng = random.Random(args.seed)
    for b in buckets.values():
        rng.shuffle(b)

    # Phân tầng đều 3 vùng đầu / giữa / cuối, ưu tiên đa dạng track_id và lớp
    picked: list[tuple[int, int, str]] = []
    seen: set[tuple[int, int]] = set()
    n_target = args.n
    per_bucket = [n_target // 3 + (1 if i < n_target % 3 else 0) for i in range(3)]

    for b_idx, quota in enumerate(per_bucket):
        used_tracks: set[int] = set()
        # Lượt 1: ưu tiên mỗi track khác nhau trước
        for item in buckets[b_idx]:
            if len([x for x in picked if _bucket(x[0]) == b_idx]) >= quota:
                break
            f, tid, lbl = item
            if (f, tid) not in seen and tid not in used_tracks:
                picked.append(item)
                seen.add((f, tid))
                used_tracks.add(tid)
        # Lượt 2: điền đủ quota trong vùng
        for item in buckets[b_idx]:
            if len([x for x in picked if _bucket(x[0]) == b_idx]) >= quota:
                break
            f, tid, lbl = item
            if (f, tid) not in seen:
                picked.append(item)
                seen.add((f, tid))

    # Nếu một vùng thiếu nhãn, bù từ các vùng còn lại
    if len(picked) < n_target:
        rest = [item for b in buckets.values() for item in b if (item[0], item[1]) not in seen]
        for item in rest:
            if len(picked) >= n_target:
                break
            picked.append(item)
            seen.add((item[0], item[1]))

    picked.sort(key=lambda x: (x[0], x[1]))

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=QC2_HEADER)
    if not args.append_to:
        writer.writeheader()
    start = args.start_index
    rows_out = []
    for idx, (frame_idx, tid, lbl) in enumerate(picked, start):
        row = {
            "label_id": f"{args.prefix}{idx:02d}",
            "clip": clip_name,
            "frame": str(frame_idx),
            "track_id": str(tid),
            "label": lbl,
            "qc_code": "",
            "severity": "",
            "rule_id": "",
            "ambiguous_pending": "no",
            "note": "CHỜ REVIEWER MỞ CVAT XÁC NHẬN",
        }
        rows_out.append(row)
        writer.writerow(row)

    if args.append_to:
        dest = Path(args.append_to)
        dest.parent.mkdir(parents=True, exist_ok=True)
        need_header = not dest.is_file() or dest.stat().st_size == 0
        with dest.open("a", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=QC2_HEADER)
            if need_header:
                w.writeheader()
            w.writerows(rows_out)
        print(f"Đã thêm {len(rows_out)} tọa độ mẫu phân tầng (đầu/giữa/cuối) từ {xml_path.name} vào {dest}.")
        print("QUAN TRỌNG: Reviewer PHẢI mở từng frame này trong CVAT kiểm tra thật rồi sửa cột qc_code/severity/rule_id/note!")
    else:
        print(buf.getvalue().strip())
        print(f"\n# Đã gợi ý {len(rows_out)}/{n_target} tọa độ thật phân tầng từ {xml_path.name} (đầu/giữa/cuối clip).")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Trợ lý kiểm XML & lấy mẫu phân tầng QC 2 cho nhóm N99.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check-xml", help="Kiểm tra định dạng 50 frame, đúng 5 lớp & chạy check_tracks")
    p_chk.add_argument("paths", nargs="*", help="File hoặc thư mục XML (mặc định: submission/cvat_export & prelabel)")

    p_smp = sub.add_parser("sample-qc", help="Gợi ý N tọa độ phân tầng (đầu/giữa/cuối) từ XML v1 để Reviewer mở CVAT kiểm")
    p_smp.add_argument("--xml", required=True, help="File XML v1 nguồn QC của clip (vd. submission/cvat_export/v1/N99_clip_011_dung.xml)")
    p_smp.add_argument("--clip", help="Mã clip (tự đọc từ tên file nếu bỏ trống)")
    p_smp.add_argument("--n", type=int, default=10, help="Số nhãn lấy mẫu trên clip này (mặc định: 10)")
    p_smp.add_argument("--prefix", default="QC-Q", help="Tiền tố label_id (QC-D, QC-H, QC-Y, QC-Q)")
    p_smp.add_argument("--start-index", type=int, default=1, help="Số thứ tự bắt đầu của label_id")
    p_smp.add_argument("--seed", type=int, default=20, help="Seed cố định để lặp lại mẫu")
    p_smp.add_argument("--append-to", help="Ghi nối tiếp vào file work/<who>/qc2_<who>.csv")

    args = ap.parse_args(argv)
    if args.cmd == "check-xml":
        return cmd_check_xml(args)
    if args.cmd == "sample-qc":
        return cmd_sample_qc(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
