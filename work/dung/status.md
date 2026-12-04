# Trạng thái làm việc · Hà Huy Dũng (`dung` · `@hdung25`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Guideline Owner + Data/Repo Lead + Annotator 1
> **Clip của Dũng:** Overlap **`clip_086`** (v0 & v1 độc lập) + 2 clip riêng **`clip_011`**, **`clip_052`** · Kiểm chéo Task 6B: **`clip_226`** (10 nhãn QC2)

- [x] Clone repo & chạy `check_setup.py` + `scripts/selftest.py` (xanh)
- [x] Khởi tạo `PLAN.md`, `TEAM.md`, `submission/`, `work/` & `scripts/team_sync.py` (nâng cấp đội hình 4 người)
- [x] Mời đủ 3 thành viên (`hieuwewe123`, `MHuy21`, `phamminhquan1101`) làm Collaborator
- [x] Bước 0: Nhập `submission/clip_metadata.csv` & xuất `submission/session.md` (`N99`, `b89154a4`)
- [x] Task 1: Chốt 5 lớp cốt lõi & xuất `submission/guideline_v0.pdf` (đúng 1 trang)
- [ ] Task 2: Chạy `prelabel_acceptance` trên 2 XML `clip_357` của Hiếu → `submission/prelabel_report.md`
- [ ] Task 3: Gán độc lập `clip_086` → `v0/N99_clip_086_dung.xml` + gán `clip_011`, `clip_052`
- [ ] Task 4: Chạy `py scripts/team_sync.py run-reports --v0-only` (3 annotator: `dung`, `hieu`, `huy`)
- [ ] Task 5: Gửi ≥ 3–4 CR (do Huy soạn) tới Coach → cập nhật `cr_form.csv`, `changelog.md`, xuất `submission/guideline_v1.pdf`
- [ ] Task 6A: Gán độc lập `clip_086` v1 (`v1/N99_clip_086_dung.xml`) + xong `clip_011`, `clip_052` → `iaa_report.md`
- [ ] Task 6B: Kiểm chéo `clip_226` (10 nhãn → `work/dung/qc2_dung.csv`) → `merge` → `run-reports` (`gold_report.md`) → `decision.md`
- [ ] Task 7: Slide 1–2 (`work/dung/slides_1_2.md`) + tổng hợp `submission/present.pdf` + `work/dung/exit_dung.md`
- [ ] Nộp bài: `py scripts/team_sync.py verify --code D20-AI20k` xanh → push `main` → nộp link trên LMS

Ghi chú bàn giao mới nhất:
- Đã cập nhật kế hoạch & công cụ đồng bộ song song cho cả 4 thành viên (`dung`, `hieu`, `huy`, `quan`). Mọi người `git pull` rồi chạy `py scripts/team_sync.py status` để xem clip & việc của mình ngay nhé!
