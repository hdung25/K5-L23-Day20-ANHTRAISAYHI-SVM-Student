# Nháp Slide 5 (Phụ trách: Phạm Minh Quân · `@phamminhquan1101`)

## Slide 5 · Kết quả QA (70 nhãn), Quyết định & 1 Bài học rút ra

**Cập nhật sau sửa:** các số 4 lỗi/7 chưa thấy lỗi/9 pending ở đoạn snapshot dưới thuộc bản trước sửa. Hiện 011/052 đã sửa và xuất lại, 20 mẫu được lấy lại theo XML mới, đều pending kiểm độc lập. Chưa có tỷ lệ lỗi mới hoặc 20 mẫu đạt. Xem work/hieu/REPAIR_STATUS_LATEST.md và bản PDF nháp mới.
- F1 so team-gold: chưa tính, chưa có XML team-gold và đủ 3 v1 độc lập.
- Mẫu QC trợ lý hỗ trợ Hiếu làm thay Quân: 20 nhãn trên 2/7 clip (011/052), gồm 4 lỗi track xác nhận được, 7 mẫu chưa thấy lỗi rõ và 9 mẫu còn mơ hồ. Phiếu có 0 dòng sai cấu trúc trong phạm vi 2 XML đã đối chiếu. Chưa đạt mẫu tối thiểu 60.
- Hàm quyết định thật của gold_compare trả “Kiểm thêm”: 20/60 nhãn. Tỷ lệ 4/20 = 20% chỉ thuộc mẫu hai clip đang rà, chưa phải chất lượng cuối của nhóm. Chưa có quyết định Release/Hold/Rework cuối.
- Bài học từ dữ liệu: clip_226 vẫn có 3 mẫu hình học/che khuất cần sửa dù 2 track liên quan không bị check_tracks gắn cờ. Phải kết hợp kiểm ảnh và cảnh báo máy.

Nguồn: work/hieu/qc_report_partial.md, recovered_qc_review.md, dung_assisted_review.md. Nội dung do trợ lý soạn theo yêu cầu Hiếu, không ghi thành Quân đã trực tiếp kiểm. Guideline v1 hiện giữ nguyên v0 vì 0 CR được duyệt.
