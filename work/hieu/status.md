# Trạng thái làm việc · Triệu Hoàng Hiếu (`hieu` · `@hieuwewe123`)

> **Phân clip của Hiếu (nhóm `N99` · phiên `D20-AI20k`):**
> - **Overlap clip (gán độc lập, KHÔNG xem bài Dũng trước khi xuất v0):** `clip_086` (`night`, đường đô thị, `lane`)
> - **3 clip riêng (Riêng 4–6):** `clip_224` (`day`, `road_curb`), `clip_226` (`day`, `road_curb`), `clip_357` (`day`, cầu/lối lên cầu, `road_arrow / traffic_sign`, 2 track YOLOE-26s-seg)
> - **5 lớp cốt lõi áp dụng cả 2 vòng (xem `submission/guideline_v0.pdf`):** `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow` (KHÔNG gán xe/người)

- [ ] Accept invite Collaborator, clone/pull repo & chạy `py check_setup.py` + `py scripts/selftest.py`
- [ ] Tải video clip từ Coach vào `data/clips/` (không commit video)
- [ ] Task 1: Đọc `submission/guideline_v0.pdf`, gán thử 3 frame trên `clip_086` + ghi ≥ 3 ca chưa rõ vào `work/hieu/edge_cases_hieu.csv` (mã `EC-H01..`)
- [ ] Task 2 (Pre-label): Review tối đa 10 track trên `clip_357` (hoặc clip riêng có XML pre-label của Coach) → lưu `submission/prelabel/N99_clip_357_model.xml` & `N99_clip_357_review.xml` + ghi `--reviewed-ids` bên dưới để Dũng chạy báo cáo
- [ ] Task 3: Gán độc lập overlap `clip_086` (50 frame, Track mode) → `submission/cvat_export/v0/N99_clip_086_hieu.xml` + chạy `check_tracks` + gán 3 clip riêng (`clip_224`, `clip_226`, `clip_357`)
- [ ] Task 4: Cùng Dũng mở CVAT soi 3 ca bất đồng trên `clip_086` từ `work/iaa_v0.md`
- [ ] Task 5: Chốt Triage A/B/C và hoàn thiện ≥ 5 ca trong `work/hieu/edge_cases_hieu.csv`
- [ ] Task 6A: Sửa overlap `clip_086` theo Guideline v1 (vẫn độc lập!) → `submission/cvat_export/v1/N99_clip_086_hieu.xml` + xuất 3 clip riêng (`N99_clip_224_hieu.xml`, `N99_clip_226_hieu.xml`, `N99_clip_357_hieu.xml`)
- [ ] Task 6B: Phân xử `team-gold` → `submission/cvat_export/v1/N99_clip_086_team-gold.xml` + Reviewer chéo `team-gold` (9 nhãn) & 3 clip của Dũng `clip_011`, `clip_052`, `clip_164` (27 nhãn) = **36 nhãn** vào `work/hieu/qc2_hieu.csv` (mã `QC-H01..QC-H36`)
- [ ] Task 7: Nháp Slide 4–5 (`work/hieu/slides_4_5.md`) + điền `work/hieu/exit_hieu.md`
- [ ] Nộp bài: Kiểm tra fork Public ở tab ẩn danh → tự nộp link fork trên LMS

Ghi chú bàn giao mới nhất cho Dũng (`@hdung25`):
- (Khi xong Task 2, ghi `--reviewed-ids` tại đây; xong mỗi bước chạy `py scripts/team_sync.py sync --who hieu --merge -m "xong ..."` để tự động đẩy lên cho Dũng)
