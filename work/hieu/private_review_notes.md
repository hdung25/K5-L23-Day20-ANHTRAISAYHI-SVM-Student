# Review clip riêng của Hiếu · 2026-12-04

Trạng thái: **⏸ Hold** cho hai bản clip riêng; đây là bản sửa để nhóm kiểm, chưa phải kết luận QC2 của nhóm.

## Clip_226

- Bản xuất mới: `exports_review/N99_clip_226_hieu.xml`, 50 frame, 6 track: 2 lane, 2 road_curb, 2 traffic_sign.
- Đối chiếu video gốc ở f0/10/20/25/35/40/44/47/49. Sửa đường bó vỉa phía phải theo góc bo thực ở f0–34; kết thúc biên trái tại f19 khi giao thông che phần cần gán.
- Hai biển cấm đỗ là hai vật thể khác nhau: biển gần phía phải (bổ sung tại f10–25) và biển bên kia nút giao (mở rộng track cũ ra f35–47). Hộp cũ f47 lệch vật thể đã được dò lại theo phần màu xanh của biển.
- Bản cũ có 22 ứng viên check_tracks; bản mới có 44 ứng viên. Không diễn giải đây là tỷ lệ chất lượng giảm/tăng: bản mới có thêm track và frame, đường bó vỉa chuyển động nhanh khi xe rẽ.
- QCV-21 của biển xa tại f41–47 cần đối chiếu chuyển động camera; không tự tách thành 7 vật thể để làm mất cảnh báo. Bản này chưa xác nhận mọi ứng viên đều là cảnh báo giả.
- Làm mờ đã chạy lại trên 50 frame để giữ vùng biển mới gán; kiểm lại f20 cho thấy mặt biển không bị lớp mờ che lấn. Chưa có chứng nhận kiểm chéo 50/50 frame về dữ liệu riêng tư.
- Còn cần soi thời điểm biển gần bắt đầu xuất hiện trước f10; một phần biên trái bị che và các đường nội suy vẫn cần kiểm từng frame.

## Clip_357

- Bản xuất mới: `exports_review/N99_clip_357_hieu.xml`, 50 frame, 11 track: 3 lane, 5 traffic_sign, 3 road_arrow.
- Bản Task 2 `submission/prelabel/N99_clip_357_review.xml` giữ nguyên 8 track; số liệu acceptance vẫn dùng đúng cặp model/review đó. Những sửa ngoài phạm vi 10 ID chỉ nằm trong bản clip riêng.
- Bỏ track #5 của XML Task 2: đoạn sơn vạch đứt bị gán thành road_arrow; đã được đường lane bao quát. Lấp các khoảng outside một frame của track #3/#4/#6 sau đối chiếu ảnh.
- Thêm 2 biển tam giác riêng biệt tại f18–27 (đi chậm và hướng đường cong); f28 đã ra khỏi hình. Thêm 2 polygon mũi tên sơn thật về cuối clip, đối chiếu trực tiếp f40. CVAT đánh lại ID khi export; không dùng ID nội bộ của helper để điền QC2.
- Giảm zíc zắc điểm trên 3 đường lane và sửa đường giữa ở f25–49. Bản mới có 22 ứng viên check_tracks so với 26 ở bản Task 2; số này không phải số lỗi được xác nhận hoặc điểm IAA.
- Còn cần kiểm lại thời điểm bắt đầu mũi tên cuối, các frame bị che và biên lane. Các ngưỡng box/polygon nhảy có thể bị kích hoạt bởi chuyển động thật; không sửa track chỉ nhằm đưa số cảnh báo về 0.

## Phạm vi độc lập và xác nhận

- Không sửa XML overlap v0 của Hiếu và không mở XML overlap của Dũng/Huy.
- Không tự điền 10 dòng QC-H01..10: đó là kiểm chéo clip_224 của Huy, khác với tự review hai clip này.
- Chưa đổi guideline chính thức, chưa ghi CR được duyệt và chưa tạo số liệu IAA/team-gold.

## Cập nhật vòng kiểm 66 cảnh báo

- Các con số 44/22 phía trên là bản nguồn e52fb77; bản XML hiện tại có 33/29 ứng viên. Không dùng hai tổng này để tính tỷ lệ lỗi hoặc đánh giá cải thiện khi số frame nhãn đã thay đổi.
- Nhật ký warning_audit_round2.md ghi từng dòng của tập 66 ban đầu: 16 chuyển động/rời khung có bằng chứng, 28 dẫn tới sửa nháp, 22 ca quy ước bó vỉa còn mở.
- Clip_357: biển chữ còn tới f16 (outside f17), mũi tên đầu còn một phần f8 (outside f9), hai mũi tên cuối được sửa vùng bám ở f36–37 và còn một phần f41 (outside f42). Biên trái được dò lại trên vạch trắng f30–49; cảnh báo mới ở đoạn nối f29–30 chưa được coi là đạt.
- Clip_226: dừng lane phải ở f13 theo đề xuất phân biệt sơn trên bó vỉa với sơn làn trên mặt đường. Bó vỉa giữ bản trước vì dò màu thử tạo zíc zắc; không đưa kết quả dò nhiễu vào bản xuất. CR-H02 cần chốt trước v1.
- Task hiện dùng video làm mờ mới: 40 (086), 41 (226), 42 (357). Chưa chốt v1 hay Release cho hai clip riêng.
