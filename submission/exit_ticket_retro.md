# Exit ticket và retro - dữ kiện để thành viên xác nhận

Bản tổng hợp do trợ lý soạn từ kết quả thật; chưa thay lời tự đánh giá/trải nghiệm cá nhân của 4 thành viên. Không tự nhận điểm từ các kết quả không độc lập.

## Ba câu tự chấm

1. **Chỉ số nào thay đổi từ v0 sang v1?** F1 kỹ thuật dung↔hieu: 0,0000 → 0,8042 trên 50 frame. V1 có trợ lý chung nên không kết luận cải thiện đồng thuận độc lập. Lane có 72 track-frame khớp, lệch trung bình 8,0 px; kappa style/color = 1,000, alpha = 1,000 [1,000;1,000] chỉ mô tả cặp hiện tại. Traffic_sign.group không xác định vì 1 nhóm áp đảo; traffic_light không có cặp.
2. **Ca biên nào cần giải thích?** Ví dụ theo vai được giao, không khẳng định đây là lựa chọn cá nhân đã xác nhận:

| Thành viên | Ca có bằng chứng để trình bày |
|---|---|
| Dũng | clip_052 f43/44: đèn vẫn còn một phần rồi ra khỏi ảnh; R-TRK-03. Hai clip riêng sau sửa có 2/3 track, còn 17/6 ứng viên máy. |
| Hiếu | EC-H04, clip_086 f19-25: biển bị che 7 frame; R-TRK-01. Giữ nguyên v0, v1 quay lại cùng ID f26; cần xác nhận cách xử lý che dài. |
| Huy | EC-H06, clip_226 f20: chân bó vỉa khác mép sơn; R-TRK-02, CR-H02 đề xuất; có 19 mẫu bó vỉa còn pending trong QC-AI. |
| Quân | QC-AI67/70, clip_357 f25/f48: endpoint lane gần/xuyên vùng xe che, occluded=0; R-TRK-01. Đây là tự rà AI, chưa phải Quân đã xác nhận. |

3. **Quyết định là gì và căn cứ?** ⏸ Hold: 70 lượt tự rà hình/7 clip, 23 ca mơ hồ, 0 kiểm chéo người độc lập. Phiếu ghi 0 lỗi có mã vì chưa có lỗi được xác nhận; không diễn giải thành tỷ lệ lỗi thực = 0. Tham chiếu gold AI có nguồn chung, chưa phải phân xử khách quan.

## Ba câu retro

1. **Bước nên giữ:** đề xuất giữ snapshot và hash export. 20 tọa độ cũ của 011/052 đã phải lấy lại sau sửa ID/hình học; không tái sử dụng kết quả snapshot cũ.
2. **Nút thắt còn thấy trong hồ sơ:** 23 ca pending, 0 CR duyệt và 0 kiểm chéo người độc lập; không có căn cứ để khẳng định bước nào tốn nhiều phút nhất.
3. **Việc tiếp theo:** đề xuất Quân hoặc người thay thế kiểm 23 ca và phân xử task54; Dũng/Hiếu xác nhận v1 độc lập; Huy/Guideline Owner theo dõi 3 CR. Đây là đề xuất phân công, chưa phải lời hứa hoặc xác nhận của các thành viên.
