# Trạng thái làm việc · Hà Huy Dũng (`dung`)

- [x] Clone repo & chạy `check_setup.py` + `scripts/selftest.py` (xanh)
- [x] Khởi tạo `PLAN.md`, `TEAM.md` (Level L2), `submission/`, `work/` và `scripts/team_sync.py`
- [x] Nhập `submission/clip_metadata.csv` (30 clip: 21 day, 2 dusk, 7 night) & xác định overlap clip phiên `D20-AI20k` là **`clip_086`** (`night`, `lane`)
- [ ] Cấp quyền Collaborator cho Hiếu trên GitHub repo
- [ ] Bước 0: Xác nhận mã nhóm (`--team`) + `data/pool.txt` & `data/clips/`, chạy `session assign` → push `submission/session.md`
- [ ] Task 1: Chốt 4–5 lớp & xuất `submission/guideline_v0.pdf` (≤ 1 trang)
- [ ] Task 2: Chạy `prelabel_acceptance` trên XML của Hiếu → `submission/prelabel_report.md`
- [ ] Task 3: Gán độc lập overlap clip (`v0/..._dung.xml`) + chạy `check_tracks` + gán Clip riêng 1–3
- [ ] Task 4: Chạy `iaa_video` v0 → cùng Hiếu soi 3 ca bất đồng
- [ ] Task 5: Gửi ≥ 3 CR tới Coach → cập nhật `cr_form.csv`, `changelog.md`, `guideline_v1.pdf`
- [ ] Task 6A: Gán độc lập overlap clip v1 (`v1/..._dung.xml`) + xong Clip riêng 1–3 + chạy `iaa_video` 2 vòng
- [ ] Task 6B: Reviewer chéo Clip 4–6 của Hiếu (27 nhãn vào `work/dung/qc2_dung.csv`) → `merge` → `scrub` → `gold_compare` → `decision.md`
- [ ] Task 7: Slide 1–3 + xuất `present.pdf` + điền `work/dung/exit_dung.md`
- [ ] Nộp bài: `session verify --submission` xanh → push `main` → nộp link trên LMS

Ghi chú bàn giao mới nhất cho Hiếu:
- Đã tạo sẵn cấu trúc song song. Anh chỉ cần chỉnh trong `work/hieu/` và thư mục XML của anh, rồi chạy `py scripts/team_sync.py sync --who hieu -m "..."` để đồng bộ liên tục.
