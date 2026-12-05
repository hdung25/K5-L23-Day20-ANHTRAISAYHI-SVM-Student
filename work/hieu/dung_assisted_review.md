# Hỗ trợ phần Dũng — 2026-12-05

Theo yêu cầu Hiếu, trợ lý rà thêm 10 nhãn clip_226 trong video data/clips_blurred_local3 với XML v1 đã push a9e972f. Đã xem 10/10 crop có overlay; 5 sheet ở data/dung_assist, chỉ lưu local. Lấy mẫu bao phủ cả 6 track và các đoạn đầu/giữa/cuối. Đây là tự rà tiếp bởi cùng trợ lý đã hỗ trợ gán, không phải 10 nhãn kiểm chéo độc lập của Dũng. Không điền QC-D01..10 hoặc gộp vào submission/qc2_sheet.csv.

| Mẫu hỗ trợ | Frame | Track | Lớp | Quan sát từ ảnh |
|---|---:|---:|---|---|
| ASSIST-D01 | 42 | 0 | traffic_sign | Hộp bám biển tròn, chưa thấy sai vật thể rõ trong crop |
| ASSIST-D02 | 10 | 5 | traffic_sign | Hộp bám biển nhỏ gần cây, chưa thấy sai vật thể rõ trong crop |
| ASSIST-D03 | 0 | 1 | lane | Cần chỉnh: đường nằm phía trên dải sơn ở đoạn giữa, chưa bám đúng vạch |
| ASSIST-D04 | 10 | 1 | lane | Đường gần dải sơn, chưa thấy lỗi rõ trong crop; chưa đo độ lệch với gold |
| ASSIST-D05 | 2 | 2 | lane | Đường nằm trên dải trắng, chưa thấy lỗi rõ trong crop |
| ASSIST-D06 | 10 | 2 | lane | Đường nằm trên dải trắng, chưa thấy lỗi rõ trong crop |
| ASSIST-D07 | 5 | 3 | road_curb | Cần chỉnh: đường cắt qua vùng mặt vỉa thay vì theo mép chân quan sát được |
| ASSIST-D08 | 15 | 3 | road_curb | Cần xử lý che khuất: đường đi qua xe máy, occluded=0 trong XML |
| ASSIST-D09 | 20 | 4 | road_curb | Đã xem đường sửa bên phải; chưa thấy lỗi rõ trong crop, chưa chứng minh sai số ≤5 px |
| ASSIST-D10 | 30 | 4 | road_curb | Đã xem đường sửa bên phải; chưa thấy lỗi rõ trong crop, chưa chứng minh sai số ≤5 px |

Tổng trước sửa: 3 mẫu cần xử lý hình học/che khuất, 7 chưa thấy lỗi rõ trong crop. Không quy đổi thành tỷ lệ lỗi nhóm hoặc 7 nhãn đạt. Hai phát hiện ở curb trái nằm ngoài lượt trước chỉ tập trung 21 cảnh báo curb phải; việc hết cảnh báo máy không bảo đảm hết lỗi.

## Bản sửa local6 sau rà

Đã sửa 19 frame f0–18 cho lane trái #1 và curb trái #3, tổng 38 shape. Soi lại 19/19 crop có overlay hai đường; đặt occluded=1 ở f11–18 cho phần bị xe che. Phần bị che được suy ra từ các đoạn còn thấy, chưa đo với gold. Ngoài hai track này, 4 track khác giữ nguyên.

Đã nạp lại task 47/job 46 và export CVAT for video 1.1, scrub metadata vào submission/cvat_export/v1/N99_clip_226_hieu.xml. 50 frame, 6 track, 114 track-frame; kiểm khớp bản nhập/xuất. SHA-256 mới: `535f28c5316ceb578ede2541e21cf7790950d3835ccdbb11984b7c808354562f`. Các bảng hash cũ trong nhật ký vòng trước chỉ dành cho snapshot trước sửa.

Máy vẫn báo 28 ứng viên (7 QCV-21 + 21 QCV-23), đều nằm ở 4 track không thay đổi. Hai track vừa sửa không có cảnh báo máy cả trước lẫn sau. Vì vậy 3 phát hiện nhìn ảnh này không thể suy từ số cảnh báo giảm. Xem check_tracks_226_local6.md; các cảnh báo còn lại đã được tự rà ở vòng trước, chưa có reviewer độc lập xác nhận.

## Phần Dũng xử lý được trong đợt này

- Cập nhật nội dung Slide 1–2 với pre-label thật: 1 accept, 1 edit, 8 delete trên 10 track, 4 missed gồm 3 lane dựng lại và 1 biển 10 tấn.
- Soạn dữ kiện exit ticket; giữ rõ câu chờ IAA/gold và phần Dũng cần tự xác nhận trải nghiệm.
- Rà thêm 10 nhãn clip_226 như bảng trên, sửa các phát hiện mới và export lại bản Hiếu; không tạo kết quả giả dưới bí danh Dũng.

## Các phần chưa thể hoàn tất

- Không tạo N99_clip_086_dung.xml v1 từ nhãn Hiếu hoặc nhãn của cùng trợ lý rồi gọi là bản độc lập. Bản v1 do Dũng/nguồn độc lập thực hiện vẫn thiếu trên Git. Chưa mở overlap của Dũng/Huy vì chưa đủ v0 của Huy.
- Chưa có video/task CVAT của Dũng cho clip_011/052 nên chưa xác nhận bằng mắt hoặc chỉnh nhãn 2 clip đó. XML riêng đã có; 20 mẫu Quân đã được kiểm cấu trúc, chưa được kiểm video.
- QC clip_226 cần một người/nguồn khác kiểm độc lập. Lượt hỗ trợ này cung cấp bằng chứng sửa lỗi nhưng không thay tính độc lập.
- Guideline/CR/changelog vẫn tạm dừng theo chỉ đạo trước; chưa tự ghi CR đã gửi hoặc được duyệt.
- Thiếu v1 độc lập/gold/QC2 nên chưa hoàn thiện IAA, gold_report, quyết định và present.pdf cuối.

Các thay đổi hiện giữ local, chưa commit/push.
