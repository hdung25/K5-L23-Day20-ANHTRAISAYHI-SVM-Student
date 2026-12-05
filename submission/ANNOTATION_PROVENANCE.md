# Nguồn nhãn và giới hạn bắt buộc

## Không coi bộ số này là bằng chứng đạt 90% rubric

Hiếu yêu cầu trợ lý hoàn thiện phần còn thiếu. Các XML làm thay và 70 lượt tự rà hình do cùng trợ lý hỗ trợ, KHÔNG phải Dũng/Huy/Quân đã tự thao tác hoặc kiểm chéo độc lập. File đầy đủ và checker chạy thành công không chứng minh điều kiện độc lập/Coach approval.

- Giữ nguyên 2 v0 đã có (dung/hieu), không dựng thêm v0 Huy sau trao đổi. Đề cho phép 2–3 annotator; TEAM/PLAN ghi bộ chính gồm 2 bí danh.
- Giữ nguyên model/review Task2: 1 accept, 1 edit, 8 delete, 4 missed trong 10 ID review.
- Các task v1: clip_011/052 = 49/50 (2/3 track); clip_086/226/357 Hiếu = 46/47/48 (3/6/13 track); clip_164/224 = 51/52 (10/2 track). Có AI hỗ trợ; video phục hồi theo URL/mốc metadata chưa có hash chứng minh giống encode gốc.
- V1 clip_086 dung là task53, trợ lý dựng 2 lane và biển cấm đỗ từ video, bỏ các hộp v0 bám bảng/đèn trang trí. Cùng trợ lý đã xem/sửa Hiếu, nên v1 KHÔNG độc lập. F1 kỹ thuật v0 0,0000 → v1 0,8042 là số thật từ XML, không phải bằng chứng cải thiện do CR hoặc đồng thuận con người.
- team-gold là task54 có tên AI_PROVISIONAL_REFERENCE_NOT_INDEPENDENT. Đây là THAM CHIẾU AI TẠM, chưa được Quân/người khác phân xử: giữ trace lane trái của Hiếu, guide lane phải và hộp biển từ lượt hỗ trợ. F1 so tham chiếu = 1,0000 (dung), 0,8042 (hieu) có thiên lệch nguồn chung. Không dùng điểm F1 do script in ra để tự nhận điểm rubric hoặc chất lượng độc lập.
- QC-AI01..70: đã xem 70 hình mẫu có overlay/crop, 10 mẫu/clip, source là XML hiện tại; mỗi dòng ghi rõ AI IMAGE SELF-REVIEW và hash. Đây là 70 lượt tự rà hình, 0 kiểm chéo người độc lập. 47 mẫu chưa thấy lỗi rõ; 23 mẫu chưa chắc, không ghi đạt. 0 lỗi được gán mã không chứng minh tỷ lệ lỗi thực bằng 0.
- 23 pending gồm 19 mẫu bó vỉa (CR-H02/chân-mép/che), 1 đèn nhìn bên hông tối (QC-AI31), 1 lane vàng mờ/bị che (QC-AI40), 2 lane gần xe che nhưng occluded=0 (QC-AI67/70). Quyết định máy và memo: ⏸ Hold.
- Có 3 CR đề xuất, 0 bằng chứng gửi/duyệt. Guideline v1 giữ nguyên v0; changelog Chưa áp dụng thay đổi. Không có xác nhận Coach được tự tạo.

## Riêng tư và dữ liệu

AI local đã chạy lượt làm mờ đầu cho 4 video phục hồi (200 frame); đã xem thumbnail 100/100 frame của 164/224. Vẫn có bỏ sót/che nhầm (ví dụ che cả biển giao thông ở 164 cuối clip); KHÔNG dùng bản first-pass đó thay video task cuối hoặc chia sẻ như đã sạch. Ba video Hiếu có bản xử lý local riêng, cũng chưa có kiểm riêng tư độc lập. Mọi video/ảnh chỉ lưu local/ignored, không có trong Git.

## Đọc các báo cáo

iaa_report.md và gold_report.md chứa số do script chạy trên export thật. Gold giữ đúng định dạng tự sinh để session verify đối chiếu; giới hạn nguồn chung phải đọc cùng tài liệu này, memo và present.pdf. Không sửa ngưỡng, không tạo số đồng thuận/QC giả, không trình bày machine PASS thành Release.
