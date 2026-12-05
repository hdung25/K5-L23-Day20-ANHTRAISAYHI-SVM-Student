### @hieuwewe123 (Triệu Hoàng Hiếu)

1. Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.
   - Chưa đủ số liệu để kết luận chỉ số thay đổi rõ nhất. Git tại 8fc94b0 có 2/3 overlap v0 (Dũng, Hiếu), 1/3 overlap v1 (Hiếu); báo cáo của Quân mới là IAA v0 hai người. Chưa có IAA v1 để so sánh, không thay bằng số cảnh báo máy.
2. Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.
   - EC-H04, R-TRK-01: vòng đời biển báo #2 của clip_086 khi bị xe che. Ở bản v1 Hiếu đã tự rà 50 frame: outside f19–25 (7 frame), quay lại cùng ID tại f26; bản v0 cũ giữ nguyên khoảng f21–29 để bảo toàn vòng độc lập. Bài học từ lần sửa này: phải soi frame sát hai đầu đoạn che, không lấy vị trí cuối trước che kéo xuyên cả đoạn. Chưa ghi CR đã được duyệt; quy tắc chính thức vẫn đang tạm dừng.
3. Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.
   - Chưa có gold_report/team-gold và QC2 đã xác nhận để dẫn tỷ lệ lỗi hoặc kết luận quyết định nhóm. Quân có 40 dòng dự thảo, trong đó 20 có tọa độ ở clip_011/052 nhưng note còn chờ mở CVAT; không tính các dòng này là 40 nhãn đã kiểm. Quyết định nhóm giữ chờ đủ bằng chứng, không tự ghi Release hoặc 0 lỗi.

## Bằng chứng phần cá nhân đã hoàn thành

- Task 2: review ID 0–9, kết quả script 1 accept, 1 edit, 8 delete, 4 missed; 4 missed gồm 3 lane dựng lại và 1 biển 10 tấn. Đây là kết quả snapshot Task 2, không tính lại từ bản v1 về sau.
- Đã push 1 XML overlap v0 và 3 XML v1; mỗi XML đủ 50 frame. Bản v1 có 3/6/13 track tương ứng clip_086/226/357. Nhật ký tự rà cảnh báo v1: 0/28/35 ứng viên; không phải IAA, F1 hoặc lỗi QC2 đã xác nhận.
- Hiếu kiểm chéo clip_224 vẫn 0/10 nhãn vì chưa có XML/video tương ứng. Kiểm riêng tư độc lập chưa hoàn tất. Có trợ lý AI hỗ trợ, không trình bày thành người khác đã review.
