# Trạng thái làm việc · Hà Huy Dũng (`dung` · `@hdung25`)

- [x] Clone repo & chạy `check_setup.py` + `scripts/selftest.py` (xanh)
- [x] Khởi tạo `PLAN.md`, `TEAM.md` (Level L2, `N99`, `hdung25` & `hieuwewe123`), `submission/`, `work/` và `scripts/team_sync.py`
- [x] Mời `hieuwewe123` làm Collaborator trên GitHub repo
- [x] Bước 0: Nhập `submission/clip_metadata.csv` (30 clip) & chạy `session assign --team N99 --code D20-AI20k` → tạo `submission/session.md`
- [x] Task 1: Chốt 5 lớp cốt lõi (`lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`) & xuất `submission/guideline_v0.pdf` (đúng 1 trang)
- [ ] Task 2: Chạy `prelabel_acceptance` trên XML của Hiếu (`clip_357` hoặc clip có pre-label) → `submission/prelabel_report.md`
- [ ] Task 3: Gán độc lập overlap `clip_086` → `submission/cvat_export/v0/N99_clip_086_dung.xml` + `check_tracks` + gán 3 clip riêng (`clip_011`, `clip_052`, `clip_164`)
- [ ] Task 4: Chạy `py scripts/team_sync.py run-reports --v0-only` → cùng Hiếu soi 3 ca bất đồng trên `clip_086`
- [ ] Task 5: Gửi ≥ 3 CR tới Coach → cập nhật `cr_form.csv`, `changelog.md`, xuất `submission/guideline_v1.pdf`
- [ ] Task 6A: Gán độc lập overlap `clip_086` v1 (`v1/N99_clip_086_dung.xml`) + xong `clip_011`, `clip_052`, `clip_164` → chạy `iaa_video` 2 vòng
- [ ] Task 6B: Reviewer chéo `clip_224`, `clip_226`, `clip_357` của Hiếu (27 nhãn vào `work/dung/qc2_dung.csv`) → `merge` → `run-reports` (`scrub` + `gold_compare`) → viết `decision.md`
- [ ] Task 7: Slide 1–3 + xuất `submission/present.pdf` + điền `work/dung/exit_dung.md`
- [ ] Nộp bài: `py scripts/team_sync.py verify --code D20-AI20k` xanh → push `main` → nộp link trên LMS

Ghi chú bàn giao mới nhất cho Hiếu (`@hieuwewe123`):
- Đã chốt mã nhóm **`N99`** (phiên `D20-AI20k`, `session_tag: b89154a4`), cập nhật `TEAM.md`, `submission/session.md`, `submission/clip_metadata.csv`, và xuất xong **`submission/guideline_v0.pdf`** (1 trang, 5 lớp: `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`).
- **Clip của Hiếu:** Overlap **`clip_086`** (gán độc lập `N99_clip_086_hieu.xml`) + 3 clip riêng **`clip_224`**, **`clip_226`**, **`clip_357`** (gợi ý dùng `clip_357` có 2 track YOLOE-26s-seg để làm Task 2 Pre-label!).
- Anh accept invite repo, `git pull` rồi làm song song ngay Task 1 (gán thử 3 frame `clip_086` + ghi ≥ 3 dòng `work/hieu/edge_cases_hieu.csv`) và Task 2 (review pre-label), xong chạy `py scripts/team_sync.py sync --who hieu --merge -m "..."` nhé!
