"""Trình dựng PDF chuyên nghiệp cho Guideline (đúng 1 trang A4) và Slide trình bày (đúng 5 trang 16:9).

Chỉ dùng thư viện chuẩn Python 3.10+ kết hợp Google Chrome / Microsoft Edge Headless có sẵn trên máy.
Tự động kiểm tra đúng số trang yêu cầu của rubric (`guideline_v0/v1.pdf`: ≤ 1 trang; `present.pdf`: đúng 5 trang).

Ví dụ:
  py scripts/render_docs.py present    # Dựng submission/present.pdf từ 4 file nháp slide trong work/
  py scripts/render_docs.py html --in work/dung/guideline_v1.html --out submission/guideline_v1.pdf --max-pages 1
"""
from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "work"
SUBMISSION = ROOT / "submission"

BROWSER_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def _find_browser() -> str:
    for c in BROWSER_CANDIDATES:
        if Path(c).is_file():
            return c
    raise FileNotFoundError("Không tìm thấy Chrome hoặc Edge để xuất PDF headless.")


def _count_pdf_pages(pdf_path: Path) -> int:
    data = pdf_path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page\b", data))


def _render_html_to_pdf(html_content: str, pdf_out: Path) -> int:
    browser = _find_browser()
    pdf_out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(html_content)
        tmp_path = Path(tf.name)
    try:
        subprocess.run(
            [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_out.resolve()}",
                tmp_path.as_uri(),
            ],
            check=True,
            capture_output=True,
        )
    finally:
        tmp_path.unlink(missing_ok=True)
    return _count_pdf_pages(pdf_out)


def _inline_md(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return escaped


def _md_slide_to_html(title: str, lines: list[str], idx: int) -> str:
    body_parts: list[str] = []
    in_list = False
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if s.startswith("- ") or s.startswith("* "):
            if not in_list:
                body_parts.append("<ul>")
                in_list = True
            body_parts.append(f"<li>{_inline_md(s[2:].strip())}</li>")
        else:
            if in_list:
                body_parts.append("</ul>")
                in_list = False
            body_parts.append(f"<p>{_inline_md(s)}</p>")
    if in_list:
        body_parts.append("</ul>")

    return f"""
    <section class="slide">
      <header class="slide-header">
        <span class="badge">NHÓM N99 · ANHTRAISAYHI · L2</span>
        <span class="page-num">Slide {idx} / 5</span>
      </header>
      <h1>{_inline_md(title)}</h1>
      <div class="slide-body">
        {''.join(body_parts)}
      </div>
      <footer class="slide-footer">Day 20 · Xưởng nhãn video Road/SVM · Phiên D20-AI20k (b89154a4)</footer>
    </section>
    """


def _extract_slides(files: list[Path]) -> list[tuple[str, list[str]]]:
    slides: list[tuple[str, list[str]]] = []
    for f in files:
        if not f.is_file():
            continue
        cur_title: str | None = None
        cur_lines: list[str] = []
        for ln in f.read_text(encoding="utf-8-sig").splitlines():
            if ln.startswith("## "):
                if cur_title is not None:
                    slides.append((cur_title, cur_lines))
                cur_title = ln[3:].strip()
                cur_lines = []
            elif cur_title is not None:
                cur_lines.append(ln)
        if cur_title is not None:
            slides.append((cur_title, cur_lines))
    return slides


def cmd_present(args: argparse.Namespace) -> int:
    sources = [
        WORK / "dung" / "slides_1_2.md",
        WORK / "hieu" / "slide_3.md",
        WORK / "huy" / "slide_4.md",
        WORK / "quan" / "slide_5.md",
    ]
    slides = _extract_slides(sources)
    if len(slides) != 5:
        print(f"[CẢNH BÁO] Tìm thấy {len(slides)} slide (rubric yêu cầu đúng 5 slide).", file=sys.stderr)

    placeholders = []
    for i, (t, ls) in enumerate(slides, 1):
        txt = t + "\n" + "\n".join(ls)
        if "..." in txt or "[✓" in txt:
            placeholders.append(i)
    if placeholders and not args.allow_draft:
        print(f"[CHẶN] Slide {placeholders} vẫn còn chỗ trống (`...` hoặc `[...]`) chưa điền số liệu thật!")
        print("Điền số liệu thật từ báo cáo trước, hoặc thêm `--allow-draft` nếu chỉ muốn xem trước bố cục.")
        return 2

    sections = "\n".join(_md_slide_to_html(t, ls, i) for i, (t, ls) in enumerate(slides, 1))
    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Day 20 Present · Nhóm N99 (ANHTRAISAYHI)</title>
<style>
  @page {{ size: 254mm 142.875mm; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #0f172a; background: #ffffff; }}
  .slide {{
    width: 254mm;
    height: 142.875mm;
    padding: 12mm 16mm 10mm 16mm;
    display: flex;
    flex-direction: column;
    page-break-after: always;
    position: relative;
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
  }}
  .slide:last-child {{ page-break-after: auto; }}
  .slide-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6mm;
  }}
  .badge {{
    background: #0f2c59;
    color: #ffffff;
    font-size: 9pt;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 999px;
    letter-spacing: 0.4px;
  }}
  .page-num {{ font-size: 9.5pt; font-weight: 600; color: #475569; }}
  h1 {{
    font-size: 20pt;
    color: #0f2c59;
    margin: 0 0 6mm 0;
    border-bottom: 2px solid #2563eb;
    padding-bottom: 3mm;
  }}
  .slide-body {{ flex: 1; font-size: 12.5pt; line-height: 1.48; }}
  .slide-body ul {{ margin: 0; padding-left: 20px; }}
  .slide-body li {{ margin-bottom: 3.5mm; }}
  code {{
    font-family: Consolas, monospace;
    font-size: 11pt;
    background: #e2e8f0;
    padding: 1px 5px;
    border-radius: 4px;
    color: #0f2c59;
  }}
  .slide-footer {{
    font-size: 8.5pt;
    color: #64748b;
    border-top: 1px solid #cbd5e1;
    padding-top: 2.5mm;
  }}
</style>
</head>
<body>
{sections}
</body>
</html>
"""
    out = Path(args.out)
    pages = _render_html_to_pdf(doc, out)
    print(f"[OK] Đã xuất {out} ({pages} trang).")
    if pages != 5:
        print(f"[CẢNH BÁO] PDF có {pages} trang (cần đúng 5 trang — rút gọn chữ trong slide bị tràn).", file=sys.stderr)
        return 1
    return 0


def cmd_html(args: argparse.Namespace) -> int:
    src = Path(args.src)
    out = Path(args.out)
    pages = _render_html_to_pdf(src.read_text(encoding="utf-8-sig"), out)
    print(f"[OK] Đã xuất {out} ({pages} trang).")
    if args.max_pages and pages > args.max_pages:
        print(f"[CẢNH BÁO] PDF vượt giới hạn {args.max_pages} trang (hiện có {pages} trang).", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Xuất PDF Guideline (1 trang) và Present (5 slide 16:9).")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_pr = sub.add_parser("present", help="Gộp 4 file nháp slide thành submission/present.pdf (5 trang 16:9)")
    p_pr.add_argument("--out", default=str(SUBMISSION / "present.pdf"))
    p_pr.add_argument("--allow-draft", action="store_true", help="Cho phép xuất bản nháp khi vẫn còn placeholder")

    p_ht = sub.add_parser("html", help="Xuất một file HTML thành PDF và kiểm số trang")
    p_ht.add_argument("--in", dest="src", required=True)
    p_ht.add_argument("--out", required=True)
    p_ht.add_argument("--max-pages", type=int, default=1)

    args = ap.parse_args(argv)
    if args.cmd == "present":
        return cmd_present(args)
    if args.cmd == "html":
        return cmd_html(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
