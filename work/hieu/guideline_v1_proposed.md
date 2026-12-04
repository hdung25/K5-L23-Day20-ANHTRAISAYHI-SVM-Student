# Guideline v1 · đề xuất để nhóm N99 chốt

**Trạng thái: proposed, chưa là guideline v1 chính thức.** Bản này cụ thể hóa 3 nháp CR-H01..03, không ghi Coach đã duyệt. Các ví dụ từ clip riêng; chưa dùng bất đồng overlap của người khác và chưa có số liệu IAA v1.

## Phạm vi và hình học

Áp dụng 5 lớp của nhóm: lane/polyline; road_curb/polyline; traffic_light/rectangle; traffic_sign/rectangle; road_arrow/polygon. Không thêm xe/người. Giữ tên và tập thuộc tính theo taxonomy: lane.position/style/color/kind; traffic_light.color/type; traffic_sign.group; road_arrow.direction.

## Quy tắc video giữ cùng ID

1. **R-TRK-01 – Cùng vật thể, cùng track.** Khi bị che tạm không quá 5 frame và nhận diện lại được cùng phần tử đường, giữ track_id. Không tách ID chỉ vì box dịch nhanh hoặc IoU giữa hai frame thấp. Trường hợp khuất lâu hơn 5 frame cần ghi ca biên, chưa có phân xử từ đề xuất này.
2. **R-TRK-02 – Hình học và che khuất.** Chỉ đặt điểm theo biên có bằng chứng; occluded khi bị che nhưng còn suy ra được, outside khi mất hoàn toàn. Mục tiêu đánh giá vẫn là polyline ≤5 px và IoU ≥0,5; chưa tuyên bố các bản nháp hiện tại đạt. **CR-H02 cần nhóm chốt:** road_curb theo chân bó vỉa giáp lòng đường hay mép trên; đề xuất theo chân giáp đường. Dải trắng chỉ nằm trên bó vỉa không tự động được gán thêm lane. Dải sơn làn tách biệt trên lòng đường mới là lane. Clip_226 f13–34 là ví dụ cần kiểm theo lựa chọn này.
3. **R-TRK-03 – Kết thúc đúng frame.** Đặt outside ở frame đầu không còn quan sát/nhận diện được theo ngưỡng v0; phần còn thấy của đối tượng đã có ID có thể được cắt theo khung ảnh. Mũi tên bị nắp ca-pô che hết phải kết thúc, không giữ polygon trôi trên nắp xe. CR-H03: luôn xem frame trước/đúng/sau cảnh báo; không đổi ngưỡng jump của script. Ví dụ clip_357 biển cảnh báo f27 còn, f28 mất; mũi tên cuối f41 còn một phần, f42 mất.
4. **R-TRK-04 – Tạo mới theo bằng chứng.** Giữ ngưỡng v0 ≥10×10 px cho box, ≥15 px cho polyline; polygon mũi tên phải nhận ra đầu tên. CR-H01: đoạn vạch đứt không có đầu tên thuộc lane, không tạo road_arrow trùng lên nó. Các biển xếp chồng là các mặt biển riêng khi phân biệt được; không gộp biển 10 tấn với biển cấm người đi bộ ở clip_357 f0.
5. **R-LIGHT-01 – Màu đèn theo quan sát.** Giữ màu mới khi nhìn rõ và ổn định ≥3 frame, trừ nhấp nháy thật; unknown khi chưa đọc được. Không dùng median để xóa nhấp nháy có thật. Đèn cảnh báo thuộc type=beacon khi xác định được; chưa có thống kê flicker đã xác nhận trong đề xuất này.

## Kiểm trước khi dùng bản này cho v1

- Nhóm ghi quyết định thực tế cho 3 CR, đặc biệt CR-H02; không điền giả chữ ký/xác nhận.
- Cập nhật cùng Rule ID trong phiếu CR, guideline chính thức, changelog và ca biên.
- Sau khi đủ 3 v0 và kết thúc gán độc lập mới mở chéo overlap; chạy IAA từ XML thật.
- Tự review không thay 10 nhãn QC-H01..10 trên clip_224 của Huy; chưa tạo quyết định Release cho nhóm.
