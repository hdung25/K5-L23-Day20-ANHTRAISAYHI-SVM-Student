# Trạng thái làm việc · Hà Huy Dũng (`dung` · `@hdung25`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Guideline Owner + Data/Repo Lead + Annotator 1
> **Clip của Dũng:** Overlap **`clip_086`** (v0 & v1 độc lập) + 2 clip riêng **`clip_011`**, **`clip_052`** · Kiểm chéo Task 6B: **`clip_226`** (10 nhãn QC2)

- [x] Clone repo & chạy `check_setup.py` + `scripts/selftest.py` (xanh)
- [x] Khởi tạo `PLAN.md`, `TEAM.md`, `submission/`, `work/` & `scripts/team_sync.py` (nâng cấp đội hình 4 người)
- [x] Mời đủ 3 thành viên (`hieuwewe123`, `MHuy21`, `phamminhquan1101`) làm Collaborator
- [x] Bước 0: Nhập `submission/clip_metadata.csv` & xuất `submission/session.md` (`N99`, `b89154a4`), đối chiếu khớp 100% `pool.txt` (30 clip)
- [x] Task 1: Chốt 5 lớp cốt lõi & xuất `submission/guideline_v0.pdf` (đúng 1 trang)
- [x] Chuẩn bị CVAT & Pre-label: Cắt đủ 7/7 clip (50 frame, 1280×720), dựng CVAT Project #5 (`Day20-N99-Road-v2`), chạy `YOLOE-26s-seg` (5 lớp Road v2.0) nạp vào Tasks #25–#28 & đẩy `submission/prelabel/N99_clip_357_model.xml` (12 tracks)
- [ ] Task 2: Review 10 track đầu (`0..9`) trên `clip_357` → xuất `submission/prelabel/N99_clip_357_review.xml` & chạy `prelabel_acceptance` → `submission/prelabel_report.md`
- [x] Task 3: Đã xuất & scrub `v0/N99_clip_086_dung.xml`, `v1/N99_clip_011_dung.xml`, `v1/N99_clip_052_dung.xml` từ CVAT Tasks #25–#27 (chờ bổ sung thêm vạch `lane` trên `clip_086` & dọn QCV-22/24 ở vòng v1)
- [ ] Task 4: Chạy `py scripts/team_sync.py run-reports --v0-only` (3 annotator: `dung`, `hieu`, `huy`)
- [ ] Task 5: Gửi ≥ 3–4 CR (do Huy soạn) tới Coach → cập nhật `cr_form.csv`, `changelog.md`, xuất `submission/guideline_v1.pdf`
- [ ] Task 6A: Gán độc lập `clip_086` v1 (`v1/N99_clip_086_dung.xml`) + xong `clip_011`, `clip_052` → `iaa_report.md`
- [ ] Task 6B: Kiểm chéo `clip_226` (10 nhãn → `work/dung/qc2_dung.csv`) → `merge` → `run-reports` (`gold_report.md`) → `decision.md`
- [ ] Task 7: Slide 1–2 (`work/dung/slides_1_2.md`) + tổng hợp `submission/present.pdf` + `work/dung/exit_dung.md`
- [ ] Nộp bài: `py scripts/team_sync.py verify --code D20-AI20k` xanh → push `main` → nộp link trên LMS

Ghi chú bàn giao mới nhất:
- Đã cập nhật kế hoạch & công cụ đồng bộ song song cho cả 4 thành viên (`dung`, `hieu`, `huy`, `quan`). Mọi người `git pull` rồi chạy `py scripts/team_sync.py status` để xem clip & việc của mình ngay nhé!

## Hỗ trợ theo yêu cầu Hiếu · 2026-12-05

- Sau lần sửa cuối: 011 bỏ 2 track gương xe buýt bị nhầm là traffic_light, sửa hai ID/group biển báo; 052 bỏ bảng/logo và track đèn trùng, nối đúng ba cụm đèn/vòng đời. Đã export lại task49/50, 50 frame mỗi file, 2/3 track. Bản này do trợ lý sửa theo yêu cầu Hiếu, không phải thao tác Dũng đã xác nhận. Các số 4 lỗi/9 pending phía dưới là lịch sử trước sửa, không phải QC của bản mới.

- Cập nhật mới hơn ghi chú bên dưới: đã khôi phục 011/052 từ đúng URL/mốc metadata và nạp vào CVAT local task49/50. Lượt QC hỗ trợ đã xem 20 mẫu, có 4 lỗi track, 7 chưa thấy lỗi rõ và 9 ca mơ hồ; chưa sửa XML Dũng trong lượt QC này. Xem work/hieu/recovered_qc_review.md.
- Đã ghi 3 CR đề xuất, guideline_v1.pdf giữ nội dung v0 và changelog chưa áp dụng thay đổi vì 0 CR có xác nhận duyệt. Bản thuyết trình 5 trang còn là nháp, không có số IAA/gold cuối. Xem work/hieu/PROGRESS_2026-12-05.md để phân biệt phần đã làm với phần còn thiếu.

- Task 2 do Hiếu đã hoàn thành và push trước đó: review 10 track, 1 accept/1 edit/8 delete, 4 missed. Checklist Task 2 cũ bên trên chưa phản ánh việc chuyển chủ trì sang Hiếu.
- Trợ lý đã cập nhật nội dung slides_1_2.md bằng số liệu thật và soạn dữ kiện exit_dung.md. Phần trải nghiệm Dũng cần tự xác nhận; chưa xuất deck cuối khi thiếu IAA/gold/QC2.
- Lượt kiểm hỗ trợ clip_226 chọn 10 mẫu trên 6 track, thấy 3 mẫu cần sửa. Đã sửa lane/curb trái 19 frame mỗi track và export lại bản Hiếu, 50 frame/6 track. Đây là cùng trợ lý đã hỗ trợ gán, không tính là 10 nhãn QC2 độc lập của Dũng. Chi tiết work/hieu/dung_assisted_review.md.
- Chưa có video/task clip_011/052 trên máy để sửa hoặc xác nhận 20 mẫu QC của Quân. Bản overlap v1 của Dũng vẫn cần nguồn độc lập; chưa tạo bản sao từ nhãn Hiếu.
- Guideline/CR/changelog vẫn tạm dừng theo yêu cầu Hiếu. Các thay đổi đợt hỗ trợ này đang local, chưa commit/push.
