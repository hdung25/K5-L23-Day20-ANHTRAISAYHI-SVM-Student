# Nháp Slide 1–3 (Phụ trách: Hà Huy Dũng)

## Slide 1 · Clip được phân & Đánh giá Pre-label
- Phiên `session_tag`: [...] · 1 overlap (`[...]`) + 6 clip riêng (`[...]`)
- 4–5 lớp cốt lõi Road v2.0 đã chọn: [...]
- Kết quả `prelabel_report.md` trên clip `[...]`: accept `...%`, edit `...%`, delete `...%`, missed `...` track (trên `...` track đã review)
- 1–3 ví dụ `missed` tiêu biểu (clip/frame)

## Slide 2 · Quy trình & Phân vai 2 thành viên (đổi vai ở Task 6)
- Vòng 1: Dũng (Guideline/Repo + Annotator 1: overlap + Clip 1–3) | Hiếu (Pre-label/Edge-case + Annotator 2: overlap + Clip 4–6)
- Vòng 2: Giữ độc lập v1 trên overlap → Đổi vai kiểm chéo (Hiếu phân xử `team-gold` + QC Clip 1–3; Dũng QC Clip 4–6 + `gold_compare` + memo)
- Đồng bộ song song không xung đột qua `work/dung/`, `work/hieu/` và `scripts/team_sync.py`

## Slide 3 · Đồng thuận v0 → v1 (trên overlap clip)
- Bảng số liệu thật từ `submission/iaa_report.md`:
  - F1 theo lớp: v0 → v1
  - Độ lệch polyline (px): v0 → v1
  - Cohen's kappa & Krippendorff α (CI 95%): v0 → v1
  - ID switch / 100 track-frame & Flicker: v0 → v1
- Nhận xét ngắn gắn liền với con số cụ thể
