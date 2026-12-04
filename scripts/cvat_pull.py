"""Xuất trực tiếp XML CVAT for video 1.1 từ CVAT Docker cục bộ (http://localhost:8080) vào `submission/`.

Chỉ dùng thư viện chuẩn Python 3.10+. Tự động:
  1. Lấy API token từ container `cvat_server` (user mặc định `hahuydung`)
  2. Export định dạng `CVAT for video 1.1` (Save images = false)
  3. Giải nén đúng `annotations.xml` vào đường dẫn đích (không lưu file .zip trong `submission/`)
  4. Chạy `svmlab.cvat_video scrub` làm sạch metadata nhạy cảm
  5. Chạy `scripts/qa_helper.py check-xml` kiểm tra đủ 50 frame, đúng 5 lớp N99 & cảnh báo QCV-21..24

Ví dụ:
  py scripts/cvat_pull.py --task 25 --out submission/cvat_export/v0/N99_clip_086_dung.xml
  py scripts/cvat_pull.py --task 28 --out submission/prelabel/N99_clip_357_review.xml
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://localhost:8080/api"


def _get_token(username: str) -> str:
    cmd = [
        "docker", "exec", "cvat_server", "python3", "manage.py", "shell", "-c",
        (
            "from django.contrib.auth import get_user_model; "
            "from rest_framework.authtoken.models import Token; "
            f"u = get_user_model().objects.get(username={username!r}); "
            "tok, _ = Token.objects.get_or_create(user=u); "
            "print('TOK:' + tok.key)"
        ),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    for ln in res.stdout.splitlines():
        if ln.startswith("TOK:"):
            return ln.split("TOK:", 1)[1].strip()
    raise RuntimeError("Không lấy được token từ cvat_server.")


def _req(url: str, token: str, method: str = "GET") -> tuple[int, bytes]:
    req = urllib.request.Request(url, method=method, headers={"Authorization": f"Token {token}"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.status, resp.read()


def export_task(task_id: int, out_xml: Path, username: str) -> None:
    token = _get_token(username)
    fmt = urllib.parse.quote("CVAT for video 1.1")
    init_url = f"{BASE}/tasks/{task_id}/dataset/export?format={fmt}&save_images=false"
    status, body = _req(init_url, token, method="POST")
    if status not in (200, 201, 202):
        raise RuntimeError(f"Export thất bại (HTTP {status}): {body[:300]!r}")

    data = json.loads(body.decode("utf-8"))
    rq_id = data.get("rq_id")
    result_url = None
    t0 = time.time()
    while rq_id and time.time() - t0 < 120:
        _, rbody = _req(f"{BASE}/requests/{rq_id}", token, method="GET")
        rdata = json.loads(rbody.decode("utf-8"))
        st = rdata.get("status")
        if st == "finished":
            result_url = rdata.get("result_url")
            break
        if st == "failed":
            raise RuntimeError(f"CVAT export failed: {rdata.get('message')}")
        time.sleep(1.0)

    if not result_url:
        raise RuntimeError("Không nhận được result_url từ CVAT export.")

    _, zip_bytes = _req(result_url, token, method="GET")
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        xml_names = [n for n in zf.namelist() if n.lower().endswith(".xml")]
        if not xml_names:
            raise RuntimeError("ZIP export từ CVAT không chứa file .xml.")
        xml_bytes = zf.read(xml_names[0])

    out_xml.parent.mkdir(parents=True, exist_ok=True)
    out_xml.write_bytes(xml_bytes)
    print(f"[EXPORT] Task #{task_id} -> {out_xml} ({len(xml_bytes)} bytes)")

    subprocess.run([sys.executable, "-m", "svmlab.cvat_video", "scrub", str(out_xml)], cwd=str(ROOT), check=True)
    subprocess.run([sys.executable, "scripts/qa_helper.py", "check-xml", str(out_xml)], cwd=str(ROOT), check=False)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Xuất XML CVAT for video 1.1 trực tiếp từ CVAT cục bộ.")
    ap.add_argument("--task", type=int, required=True, help="ID của Task trong CVAT (vd. 25, 26, 27, 28)")
    ap.add_argument("--out", required=True, help="Đường dẫn lưu file XML (vd. submission/cvat_export/v0/N99_clip_086_dung.xml)")
    ap.add_argument("--user", default="hahuydung", help="Tài khoản CVAT (mặc định: hahuydung)")
    args = ap.parse_args(argv)
    export_task(args.task, Path(args.out), args.user)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
