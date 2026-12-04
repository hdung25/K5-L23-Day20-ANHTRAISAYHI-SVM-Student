# Báo cáo pre-label

- Model: XML nhom N99 ban giao (mo ta YOLOE-26s-seg; chua co cau hinh chay goc); review co AI ho tro
- Pre-label: N99_clip_357_model.xml (12 track)
- Đã sửa: N99_clip_357_review.xml (8 track)
- Đã review: 10/12 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 1 (10%) | 1 (10%) | 8 (80%) | 4 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Model bỏ sót (dài nhất trước, chọn tối đa 3 điểm cho báo cáo)

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #0 | lane | f0–f49 | 50 |
| #1 | lane | f0–f49 | 50 |
| #2 | lane | f0–f49 | 50 |
| #7 | traffic_sign | f0–f5 | 6 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| edit | 7 | 3 | traffic_sign | vòng đời |
| accept | 9 | 4 | road_arrow | — |
| delete | 0 | — | traffic_sign | — |
| delete | 1 | — | lane | — |
| delete | 2 | — | traffic_sign | — |
| delete | 3 | — | road_arrow | — |
| delete | 4 | — | road_arrow | — |
| delete | 5 | — | lane | — |
| delete | 6 | — | lane | — |
| delete | 8 | — | traffic_sign | — |

## Giải thích kết quả review của Hiếu

- Phạm vi review: đúng **10 ID gốc 0–9** trong `N99_clip_357_model.xml`. Hai ID **10–11** không được chủ động sửa. CVAT đánh lại chúng thành **#5–#6** khi xuất; đã đối chiếu hình học tại các frame gốc, chênh lệch tối đa cho phép khi so định dạng là **0,011 px** và kết quả khớp.
- Các ID gốc **0, 2, 8** là bảng quảng cáo/cửa hàng, loại khỏi `traffic_sign`. ID **4** được gộp vào cùng đường phân làn với **3**; ID **6** được gộp với đường biên trái **1**. Các polyline **1, 3, 5** phải dựng lại hình học từ video vì đường gợi ý nối zíc zắc qua mặt đường. Đây là review có AI hỗ trợ, không phải kết quả gán hoàn toàn bằng tay của sinh viên.
- Script đếm **8 delete, 4 missed** vì **3** đường dựng lại không đạt điều kiện ghép với hình học nhiễu ban đầu. Vì vậy, **4 missed không đồng nghĩa 4 vật thể đường mới bị model bỏ sót**: gồm **3 track thay thế hình học** và **1 biển hạn chế tải trọng 10 tấn** bổ sung thật.
- Ví dụ missed thực: `clip_357`, **f0–f5**, track **#7** trong XML review (ID bổ sung trước khi nhập CVAT là **12**), `traffic_sign.group=prohibitory`. Tại **f0** biển nằm phía trên biển cấm người đi bộ; không gộp 2 biển thành 1 hộp. Track đặt `outside=1` ở **f6**.
- ID gốc **7** được nội suy các frame thiếu giữa các box quan sát nên script đếm **1 edit**. ID gốc **9** được giữ nên đếm **1 accept**. Tỷ lệ **10% / 10% / 80%** ở bảng trên là đầu ra script trên XML đã xuất từ CVAT, không phải tỷ lệ tự ước lượng.
- `check_tracks` trên XML review hiện báo **26 ứng viên**, chưa phải 26 lỗi đã xác nhận. Các chuyển động nhanh và các track ngoài phạm vi review cần được kiểm tiếp trước bản cuối của clip riêng; chưa có kết luận QC2 hoặc Release từ báo cáo này.

## Nguồn và giới hạn

XML gốc do nhóm bàn giao qua Git ở commit `8ba35e5`, gồm **12 track** và có trường `source="manual"`. Nhóm mô tả nguồn YOLOE-26s-seg nhưng chưa cung cấp checkpoint/cấu hình chạy gốc; báo cáo này không xác nhận đã tái chạy model đó. Giữ nguyên XML gốc để đối chiếu.
