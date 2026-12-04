# Trạng thái làm việc · Dương Mạnh Huy (`huy` · `@MHuy21`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Edge-case & CR Drafting Lead + Annotator 3
> **Clip của Huy:** Overlap **`clip_086`** (v0 & v1 độc lập) + 2 clip riêng **`clip_164`** (`traffic_sign`, 1 YOLOE), **`clip_224`** (`road_curb`)
> **Kiểm chéo Task 6B:** **`clip_357`** của Hiếu (10 nhãn QC2 → `work/huy/qc2_huy.csv`, mã `QC-Y01..10`)

- [ ] Accept invite Collaborator, clone/pull repo & chạy `py check_setup.py` + `py scripts/selftest.py`
- [ ] Đọc `submission/guideline_v0.pdf` (5 lớp: `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`; KHÔNG gán xe/người)
- [ ] Task 1–2 (Song song): Xem nhanh `clip_164` & `clip_224`, ghi nhận ca khó tiềm năng vào `work/huy/edge_cases_huy.csv` (`EC-Y01..`)
- [ ] Task 3: Gán độc lập `clip_086` (50 frame, Track mode, KHÔNG xem bài Dũng/Hiếu) → `submission/cvat_export/v0/N99_clip_086_huy.xml` + gán `clip_164`, `clip_224`
- [ ] Task 4: Cùng nhóm soi 3 ca bất đồng trên `clip_086` từ `work/iaa_v0.md`
- [ ] Task 5 (Chủ trì Edge-cases & CR): Chốt Triage A/B/C nâng tổng lên **8–10 ca** có clip/frame + Rule ID (`edge_cases`), soạn câu chữ **3–4 CR sắc bén có số liệu IAA v0** chuyển Dũng gửi Coach duyệt
- [ ] Task 6A: Sửa độc lập `clip_086` theo Guideline v1 → `v1/N99_clip_086_huy.xml` + xuất `v1/N99_clip_164_huy.xml`, `v1/N99_clip_224_huy.xml`
- [ ] Task 6B: Kiểm chéo `clip_357` của Hiếu (10 nhãn trải đều đầu/giữa/cuối → `work/huy/qc2_huy.csv`)
- [ ] Task 7: Nháp Slide 4 (`work/huy/slide_4.md` — 2 edge cases + CR & kết quả duyệt) + điền `work/huy/exit_huy.md`
- [ ] Nộp bài: Kiểm tra fork Public → tự nộp link fork trên LMS

Ghi chú bàn giao mới nhất:
- (Mỗi khi xong 1 bước, chạy `py scripts/team_sync.py sync --who huy --merge -m "xong ..."` để tự động đồng bộ không conflict)
