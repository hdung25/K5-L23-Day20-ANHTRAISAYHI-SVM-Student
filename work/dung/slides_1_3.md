# Nháp Slide 1–3 (Phụ trách: Hà Huy Dũng)

## Slide 1 · Clip được phân & Đánh giá Pre-label
- Nhóm `N99` (ANHTRAISAYHI · L2) · Phiên `b89154a4` (pool 30 clip): 1 overlap (`clip_086`, đêm) + 6 clip riêng (`clip_011`, `clip_052`, `clip_164`, `clip_224`, `clip_226`, `clip_357`)
- 5 lớp cốt lõi Road v2.0 đã chọn (phủ 7/7 clip): `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`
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
