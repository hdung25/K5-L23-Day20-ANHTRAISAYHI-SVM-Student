> Cập nhật 05/12/2026: Hiếu báo nhóm đã tự kiểm chéo và thống nhất. Số mẫu/người kiểm chưa được cung cấp; 70 dòng QC-AI vẫn là tự rà AI. Đọc submission/TEAM_REVIEW_CONFIRMATION.md. Các câu “0 kiểm chéo” dưới đây mô tả hồ sơ trước xác nhận, không phải khẳng định nhóm chưa kiểm.

# Nguồn nhãn và giới hạn bắt buộc

## Không coi bộ số này là bằng chứng đạt 90% rubric

Hiếu yêu cầu trợ lý hoàn thiện phần còn thiếu. Các XML làm thay và 70 lượt tự rà hình do cùng trợ lý hỗ trợ, KHÔNG phải Dũng/Huy/Quân đã tự thao tác hoặc kiểm chéo độc lập. File đầy đủ và checker chạy thành công không chứng minh điều kiện độc lập/Coach approval.

- Giữ nguyên 2 v0 đã có (dung/hieu), không dựng thêm v0 Huy sau trao đổi. Đề cho phép 2–3 annotator; TEAM/PLAN ghi bộ chính gồm 2 bí danh.
- Giữ nguyên model/review Task2: 1 accept, 1 edit, 8 delete, 4 missed trong 10 ID review.
- Các task v1: clip_011/052 = 49/50 (2/3 track); clip_086/226/357 Hiếu = 46/47/48 (3/6/13 track); clip_164/224 = 51/52 (10/2 track). Có AI hỗ trợ; video phục hồi theo URL/mốc metadata chưa có hash chứng minh giống encode gốc.
- V1 clip_086 dung là task53, trợ lý dựng 2 lane và biển cấm đỗ từ video, bỏ các hộp v0 bám bảng/đèn trang trí. Cùng trợ lý đã xem/sửa Hiếu, nên v1 KHÔNG độc lập. F1 kỹ thuật v0 0,0000 → v1 0,8042 là số thật từ XML, không phải bằng chứng cải thiện do CR hoặc đồng thuận con người.
- team-gold là task54 có tên AI_PROVISIONAL_REFERENCE_NOT_INDEPENDENT. Đây là THAM CHIẾU AI TẠM, chưa được Quân/người khác phân xử: giữ trace lane trái của Hiếu, guide lane phải và hộp biển từ lượt hỗ trợ. F1 so tham chiếu = 1,0000 (dung), 0,8042 (hieu) có thiên lệch nguồn chung. Không dùng điểm F1 do script in ra để tự nhận điểm rubric hoặc chất lượng độc lập.
- QC-AI01..70: 70 lượt tự rà hình/7 clip, 0 kiểm chéo người độc lập. Đã xử lý 23 ca mở theo ảnh nguồn và quyết định nội bộ; 0 pending trong phạm vi lượt tự rà này. Không suy ra tỷ lệ lỗi thực bằng 0.
- 19 ca bó vỉa chọn chân giáp lòng đường theo CR-H02; cắt đoạn trái clip_226 sau f9, sửa mép trái clip_224. Sửa hộp đèn nhìn bên hông và lane vàng clip_164; dựng lại lane giữa clip_357 từ vạch sơn nhìn thấy ở 50 frame. Xuất lại 4 task47/48/51/52 qua CVAT. QC-AI55 đổi f18 thành f9, có ghi tọa độ/hash trước sau trong work/hieu/case_adjudications_23.csv.
- 4 CR có 2 áp dụng và 2 làm rõ, do Hiếu ủy quyền trong chat ngày 05/12/2026; 0 Coach duyệt. Guideline v1 thêm 1 trang phụ lục nội bộ sau trang v0 giữ nguyên; changelog và CR ghi rõ nguồn quyết định. CR-H04 xử lý nhận lại ID biển sau 7 frame che khi có chứng cứ cùng vật thể.
- Quyết định hàm decide: ✓ Release chỉ đối với phiếu tự rà AI có 70 mẫu, 0 pending. formal_lab_release = false: chưa có kiểm chéo người độc lập, phân xử gold khách quan hoặc Coach phê duyệt. Không biến kết quả máy thành xác nhận đạt điều kiện chính thức.

## Riêng tư và dữ liệu

AI local đã chạy 2 lượt làm mờ cho 4 video phục hồi (200 frame/lượt). Lượt 2 tăng phát hiện bằng các ô ảnh gốc chồng nhau; rà contact sheet đầu 10 frame của mỗi clip thấy còn che nhầm (clip_224 có mảng lớn che cảnh) và chưa chứng nhận hết thông tin cá nhân. Không dùng các bản này thay video task cuối hoặc chia sẻ như đã sạch. Ba video Hiếu có bản xử lý local riêng, cũng chưa có kiểm riêng tư độc lập. Mọi video/ảnh chỉ local/ignored, không có trong Git.

## Đọc các báo cáo

iaa_report.md và gold_report.md chứa số do script chạy trên export thật. Gold giữ đúng định dạng tự sinh để session verify đối chiếu; giới hạn nguồn chung phải đọc cùng tài liệu này, memo và present.pdf. Không sửa ngưỡng, không tạo số đồng thuận/QC giả, không trình bày machine PASS hoặc Release nội bộ AI thành chứng nhận lab chính thức.
