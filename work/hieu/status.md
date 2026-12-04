# Trạng thái làm việc · Triệu Hoàng Hiếu (`hieu` · `@hieuwewe123`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Pre-label Lead + Annotator 2
> **Clip của Hiếu:** Overlap **`clip_086`** (v0 & v1 độc lập) + 2 clip riêng **`clip_226`** (`road_curb`), **`clip_357`** (`road_arrow / traffic_sign`, 2 YOLOE — dùng làm **Task 2 Pre-label**)
> **Kiểm chéo Task 6B:** **`clip_224`** của Huy (10 nhãn QC2 → `work/hieu/qc2_hieu.csv`, mã `QC-H01..10`)

- [ ] Pull repo & chạy `py check_setup.py` + `py scripts/selftest.py`
- [ ] Đọc `submission/guideline_v0.pdf` (5 lớp: `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`)
- [ ] Task 2 (Pre-label · Chủ trì): Review tối đa 10 track trên `clip_357` → lưu `submission/prelabel/N99_clip_357_model.xml` & `N99_clip_357_review.xml` + ghi `--reviewed-ids` và 1–3 ví dụ `missed` bên dưới rồi `sync`
- [ ] Task 3: Gán độc lập `clip_086` (50 frame, Track mode) → `submission/cvat_export/v0/N99_clip_086_hieu.xml` + gán `clip_226`, `clip_357`
- [ ] Task 4: Cùng Dũng, Huy, Quân soi 3 ca bất đồng trên `clip_086` từ `work/iaa_v0.md`
- [ ] Task 5: Đóng góp ca biên vào `work/hieu/edge_cases_hieu.csv` (`EC-H01..`)
- [ ] Task 6A: Sửa độc lập `clip_086` theo Guideline v1 → `v1/N99_clip_086_hieu.xml` + xuất `v1/N99_clip_226_hieu.xml`, `v1/N99_clip_357_hieu.xml`
- [ ] Task 6B: Kiểm chéo `clip_224` của Huy (10 nhãn trải đều đầu/giữa/cuối → `work/hieu/qc2_hieu.csv`)
- [ ] Task 7: Nháp Slide 3 (`work/hieu/slide_3.md` — IAA v0 → v1) + điền `work/hieu/exit_hieu.md`
- [ ] Nộp bài: Kiểm tra fork Public → tự nộp link fork trên LMS

Ghi chú bàn giao mới nhất:
- (Khi xong Task 2, ghi `--reviewed-ids` và 1–3 ví dụ `missed` tại đây rồi chạy `py scripts/team_sync.py sync --who hieu --merge -m "xong Task 2 pre-label"`)
