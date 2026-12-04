# Nháp Slide 1–2 (Phụ trách: Hà Huy Dũng · `@hdung25`)

## Slide 1 · Clip được phân & Đánh giá Pre-label
- Nhóm `N99` (ANHTRAISAYHI · L2 · 4 thành viên) · Phiên `b89154a4` (pool 30 clip): 1 overlap (`clip_086`, đêm) + 6 clip riêng (`clip_011`, `clip_052`, `clip_164`, `clip_224`, `clip_226`, `clip_357`)
- 5 lớp cốt lõi Road v2.0 (phủ 7/7 clip): `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`
- Kết quả `prelabel_report.md` (do Hiếu review trên `clip_357`): accept `...%`, edit `...%`, delete `...%`, missed `...` track (trên `...` track đã review) + 1–3 ví dụ `missed` có clip/frame

## Slide 2 · Quy trình & Phân vai 4 thành viên (đổi vai kiểm chéo Task 6)
- Vòng 1: 3 Annotator độc lập trên `clip_086` + chia đều 2 clip riêng/người (`Dũng`: Guideline/Repo + `clip_011/052`; `Hiếu`: Pre-label + `clip_226/357`; `Huy`: Edge-case/CR + `clip_164/224`) + `Quân` (Reviewer/QA độc lập, test guideline & rà `check_tracks`)
- Vòng 2: 3 bản độc lập v1 trên `clip_086` → `Quân` phân xử `team-gold` khách quan + kiểm chéo 100% (70 nhãn = 10 nhãn/clip × 7 clip)
- Đồng bộ song song không xung đột qua `work/{dung,hieu,huy,quan}/` + `scripts/team_sync.py`
