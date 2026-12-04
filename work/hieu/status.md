# Trạng thái làm việc · Triệu Hoàng Hiếu (`hieu` · `@hieuwewe123`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Pre-label Lead + Annotator 2
> **Clip của Hiếu:** Overlap **`clip_086`** (v0 & v1 độc lập) + 2 clip riêng **`clip_226`** (`road_curb`), **`clip_357`** (`road_arrow / traffic_sign`, 2 YOLOE — dùng làm **Task 2 Pre-label**)
> **Kiểm chéo Task 6B:** **`clip_224`** của Huy (10 nhãn QC2 → `work/hieu/qc2_hieu.csv`, mã `QC-H01..10`)

- [x] Pull repo & chạy `py check_setup.py` + `py scripts/selftest.py`
- [ ] Đọc `submission/guideline_v0.pdf` (5 lớp: `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`)
- [x] Task 2 (Pre-label · Chủ trì): Review tối đa 10 track trên `clip_357` → lưu `submission/prelabel/N99_clip_357_model.xml` & `N99_clip_357_review.xml` + ghi `--reviewed-ids` và 1–3 ví dụ `missed` bên dưới rồi `sync`
- [ ] Task 3: Gán độc lập `clip_086` (50 frame, Track mode) → `submission/cvat_export/v0/N99_clip_086_hieu.xml` + gán `clip_226`, `clip_357`
- [ ] Task 4: Cùng Dũng, Huy, Quân soi 3 ca bất đồng trên `clip_086` từ `work/iaa_v0.md`
- [x] Task 5: Đóng góp ca biên vào `work/hieu/edge_cases_hieu.csv` (`EC-H01..`)
- [ ] Task 6A: Sửa độc lập `clip_086` theo Guideline v1 → `v1/N99_clip_086_hieu.xml` + xuất `v1/N99_clip_226_hieu.xml`, `v1/N99_clip_357_hieu.xml`
- [ ] Task 6B: Kiểm chéo `clip_224` của Huy (10 nhãn trải đều đầu/giữa/cuối → `work/hieu/qc2_hieu.csv`)
- [ ] Task 7: Nháp Slide 3 (`work/hieu/slide_3.md` — IAA v0 → v1) + điền `work/hieu/exit_hieu.md`
- [ ] Nộp bài: Kiểm tra fork Public → tự nộp link fork trên LMS

Ghi chú bàn giao mới nhất:
- Task 2: `--reviewed-ids 0,1,2,3,4,5,6,7,8,9`. Biển giới hạn 10 tấn bị sót tại clip_357 f0–5, track #7 trong XML review. Ba đường lane dựng lại được script đếm thêm vào missed; không phải 4 vật thể mới hoàn toàn.
- Không dùng `team_sync.py sync` trên nhánh `hiếu` vì script push cố định main. Đã commit trên nhánh riêng, merge cập nhật Quân và push trực tiếp HEAD vào main sau kiểm tra.

## Chuẩn bị trên máy Hiếu · 2026-12-04

- Nhánh làm việc: `hiếu`; đã cập nhật từ `origin/main` tới commit `515f447`.
- Đã chạy lại setup và selftest sau cập nhật: cả 2 lệnh thoát mã 0; 5 CLI trong selftest đạt.
- Đã đọc bản nguồn guideline tại `work/dung/guideline_v0.md`; chưa đánh dấu đã đọc PDF.
- Đã nhận `data/pool.txt` (30 clip), 3 video của Hiếu và XML pre-label `clip_357`/`clip_226`; xem tiến độ cập nhật bên dưới.
- Lưu ý kỹ thuật cho Dũng: `scripts/team_sync.py` hiện push cố định `origin main`; không đẩy commit của nhánh `hiếu`. Chưa chạy sync hoặc push.
- Chưa mở nhãn overlap của annotator khác.

## Tiến độ thực tế sau cập nhật 410b1bd · 2026-12-04

- Có hỗ trợ AI theo xác nhận của Hiếu trong chat; không trình bày đây là toàn bộ thao tác gán bằng tay của sinh viên. Được phép dùng môi trường AI local riêng; svmlab và dependency của repo giữ nguyên.
- Task 2: đã import 12 track gốc, review ID 0–9, xuất XML review 8 track từ CVAT Task 32; giữ hình học gốc của ID 10–11 (export đổi thành 5–6). Báo cáo thật: accept 1/10, edit 1/10, delete 8/10, missed 4; gồm 3 đường dựng lại và 1 biển 10 tấn mới. Còn 26 ứng viên check_tracks cần kiểm ở bản cuối.
- Overlap v0: đã xuất submission/cvat_export/v0/N99_clip_086_hieu.xml từ Task 33, đủ 50 frame, 3 track (2 lane, 1 traffic_sign); còn 1 ứng viên QCV-24 ở f21–f29. Không mở XML overlap của Dũng/Huy; chưa chạy IAA.
- Clip_226: đã nhập pre-label 1 track vào Task 34 và tạo bản gán đầu 5 track (2 lane, 2 road_curb, 1 traffic_sign). Đây là bản nháp theo v0, chưa phải bản cuối v1.
- Làm mờ: xử lý 150 frame trên 3 clip bằng detector local, bù vùng theo chuyển động và khoanh thủ công. File ở data/clips_blurred/; 10 giây, 5 fps, 50 frame, 1280x720, không audio. Không commit video/ảnh. Các bản data/privacy_draft và data/privacy_ai là thử nghiệm cũ, không dùng để gán.
- Đã ghi 5 ca quan sát thật vào work/hieu/edge_cases_hieu.csv; 1 ca còn pending, không tự tạo phản hồi/duyệt CR.
- Kiểm thử repo: 107 unit test đạt. Chưa có guideline v1/CR đã duyệt, đủ 3 XML overlap v0/v1 hoặc gold/QC2 để điền Slide 3, kết luận và exit ticket theo số liệu cuối.
- Đồng bộ: script team_sync vẫn push cố định origin main; không dùng sync trên nhánh hiếu. Các thay đổi sẽ được bàn giao ở nhánh riêng, tránh đẩy nhầm main.

## CVAT dùng video đã làm mờ

- Task 40: clip_086, 50 frame / 3 track; mở http://localhost:8080/tasks/40/jobs/39. Nạp lại đúng bản v0 đã đóng băng lên video làm mờ mới.
- Task 41: clip_226, 50 frame / 6 track; mở http://localhost:8080/tasks/41/jobs/40. Bản xuất mới ở work/hieu/exports_review/N99_clip_226_hieu.xml.
- Task 42: clip_357, 50 frame / 11 track; mở http://localhost:8080/tasks/42/jobs/41. Bản xuất mới ở work/hieu/exports_review/N99_clip_357_hieu.xml.
- Tiếp tục sửa trên Task 40/41/42. Task 35/37/39 đổi tên before_privacy_round2_backup; các task cũ hơn cũng giữ làm backup, không xóa lịch sử.
- Nguồn video hiện dùng: data/privacy_refined → data/clips_blurred. Đã kiểm định dạng 3/3 clip; việc soi toàn bộ vùng riêng tư vẫn cần kiểm chéo, chưa khẳng định không sót mặt/biển số.
- Cảnh báo ở bản đầu: 1 ứng viên trên overlap v0, 22 trên clip_226 nháp, 26 trên review Task 2 clip_357. Đây là ứng viên cần soi ảnh, không phải số lỗi QC đã xác nhận; số liệu bản sửa mới nằm bên dưới.
- Chờ đủ 3 bản overlap v0 trước khi mở chéo; CR và guideline v1 cần ghi đúng xác nhận phân xử thực tế của nhóm trước khi làm số liệu IAA v1, team-gold và kết luận nhóm.

## Vòng sửa clip riêng tiếp theo

- Theo trao đổi mới: nhóm tự phân xử quy tắc khi không nhận được phản hồi Coach; không ghi giả xác nhận Coach. Đã soạn 3 nháp CR ở work/hieu/cr_proposals.md để chủ trì gộp và nhóm chốt.
- Clip_357: bỏ 1 track mũi tên sai, thêm 2 biển cảnh báo và 2 mũi tên thật; tổng 11 track. Clip_226: thêm 1 biển cấm đỗ, sửa góc bó vỉa; tổng 6 track.
- Hai bản XML đã xuất từ CVAT thật, đủ 50/50 frame; giữ ở exports_review, chưa tự đổi thành v1 khi guideline chưa chốt. Báo cáo check_tracks mới: 44 ứng viên ở clip_226 và 22 ở clip_357, chưa phải số lỗi QC2.
- Đã giữ nguyên XML review Task 2 và overlap v0. Chi tiết ảnh đã soi, chỉnh sửa và các điểm chưa kiểm hết: work/hieu/private_review_notes.md.
- Đồng bộ hoàn tất: commit nội dung d745135, merge 96b3b3c đã push lên cả origin/hiếu và origin/main, giữ 3 ca biên mới của Quân. Nhóm có thể git pull để nhận XML và ghi chú; video vẫn chỉ ở local.
- Kiểm cuối: 2/2 XML mới đúng video 1.1, 50 frame, ID track duy nhất và frame nằm trong 0–49; không đổi lớp ngoài 5 lớp nhóm chọn. Diff của 3 file overlap v0 / review Task 2 / acceptance report so với bản trước bằng 0.

## Vòng kiểm 66 cảnh báo và riêng tư

- Nhật ký work/hieu/warning_audit_round2.md có đủ 66/66 dòng từ commit e52fb77: 16 motion_observed, 28 revised_draft, 22 pending_convention. Đây là tự review, không phải 66 nhãn QC2 và không tự tính revised_draft là đạt.
- Sửa polygon mũi tên cuối clip_357 để không bám mép cầu ở f36–37; bổ sung mũi tên còn nhìn thấy tới f41, outside f42. Mũi tên đầu còn một phần ở f8, outside f9. Biển chữ cấm tụ tập còn f15–16, outside f17.
- Sửa biên trái clip_357 f30–49 theo vạch trắng; đoạn nối f29–30 của bản mới còn ứng viên cần soi. Lane phải clip_226 dừng ở f13 để tránh kéo đường qua mặt bó vỉa; vẫn chờ chốt quy ước dải trắng với CR-H02. Không sửa bó vỉa theo detector nhiễu; 22 ca giữ mở.
- Sau xuất CVAT mới: clip_226 còn 33 ứng viên; clip_357 có 29 ứng viên vì đã thêm frame vòng đời và dựng lại polygon. Không diễn giải chênh số cảnh báo thành điểm chất lượng hoặc lỗi QC đã xác nhận.
- Đã sàng lọc 150/150 frame làm mờ qua 15 trang, mở crop gốc ở 18 mốc; thêm 6 vùng bù theo chuyển động và chạy lại cả 3 clip. Xem work/hieu/privacy_review_round2.md. Đây chưa phải kiểm chéo riêng tư độc lập.
- Đã có guideline_v1_proposed.md gắn 3 nháp CR-H01..03. Không thay guideline chính thức, không ghi giả Coach/nhóm đã duyệt, không mở overlap của người khác. Chưa có file v0 của Huy ở lần kiểm tên file này.
