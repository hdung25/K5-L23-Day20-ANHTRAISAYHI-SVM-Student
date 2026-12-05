# Trạng thái hoàn thiện nhóm — 05/12/2026

## Làm thêm trong lượt này

- [x] Phục hồi đúng nguồn và mốc metadata cho clip_164 và clip_224: mỗi clip 50 frame, 5 fps, rộng 1280 px.
- [x] Tạo 2 task CVAT local có tên AI_ASSISTED_DRAFT_NOT_INDEPENDENT; xuất XML video 1.1 đã scrub vào work/huy/assisted_drafts.
- [x] Kiểm định dạng 2/2 XML: đạt. check_tracks: 43 ứng viên clip_164, 0 clip_224. Đây chưa phải kết quả QC.
- [x] Nháp Slide 4: 10 ca biên (A5/B4/C1), 3 CR đề xuất, 0 có bằng chứng gửi/duyệt.

## Chưa hoàn tất

- [ ] Hoàn thiện hình học/vòng đời và rà nhãn sót của 2 bản nháp Huy; các ca cụ thể ghi trong work/huy/assisted_drafts/README.md.
- [ ] Bổ sung overlap Huy v0 và Dũng/Huy v1 đáp ứng quy trình gán độc lập. Có 2 bản v0 và 1 bản v1 trong submission. Một trợ lý làm cả các bản thay thế không tạo ra 3 annotator độc lập.
- [ ] Phân xử team-gold sau các bản v1; chưa có team-gold trong submission.
- [ ] QC2 trên các bản cuối: mới có 20 tọa độ đang chờ kiểm, chưa đủ 60 nhãn đã kiểm. Không ghi 0 lỗi như bằng chứng đạt.
- [ ] Chạy IAA đủ vòng và gold_compare khi có các đầu vào thật; iaa_report.md/gold_report.md cuối chưa có.
- [ ] Xác nhận xử lý riêng tư trên video phục hồi; không đưa video/ảnh vào Git.
- [ ] Chốt memo, present.pdf cuối và exit ticket theo kết quả thực tế. Đã có present_draft.pdf 5 trang và các nháp có ghi giới hạn.

Guideline v1 giữ nguyên v0; changelog ghi Chưa áp dụng thay đổi, đúng phương án dự phòng khi 0 CR được duyệt. Không có xác nhận Coach được tự tạo.

Lệnh session verify vừa chạy vẫn báo thiếu 2 clip riêng cuối, báo cáo IAA/Gold, present.pdf, các bản overlap và team-gold. Bản nháp trong work không được tính là bản nộp hoàn tất. Chi tiết kiểm tra trước đó: RUN_ALL_RESULTS.md; không đổi các snapshot frozen Task2/v0 Hiếu.
