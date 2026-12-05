# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: N99_clip_086_dung.xml, N99_clip_086_hieu.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### dung ↔ hieu

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 0 | 100 | 0 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_light | rectangle | 0 | 0 | 5 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 0 | 41 | 17 | 0,00 | 0,00 | 0,00 | — | — |

F1 gộp (micro): **0,00**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| traffic_sign.group | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 0 track-frame đã khớp → **— / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.color | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| traffic_sign.group | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| dung | 0 | 22 | — |
| hieu | 0 | 141 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N99_clip_086_dung.xml` · `d6f0298f9e970da84d8e521e998cd076d22f00aeffc1ceb680d3d40fe48b9de1`
- `N99_clip_086_hieu.xml` · `92efd2732be0181360ee0c8936c8e1e9895522ba6cded4499ddf4c7cdc38a807`

## IAA v1

- File: N99_clip_086_dung.xml, N99_clip_086_hieu.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### dung ↔ hieu

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 72 | 28 | 28 | 0,72 | 0,72 | 0,72 | 8,0 | 0,26 |
| traffic_sign | rectangle | 43 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,80**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 72 | 1,00 | tốt (≥ 0,8) |
| lane.color | 72 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 43 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 115 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 2 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 72 | 2 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 72 | 2 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 43 | 2 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| dung | 0 | 143 | — |
| hieu | 0 | 143 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `N99_clip_086_dung.xml` · `1b6215b5beb7512e2c516d7cf7abf021dd6ffb078cff09012bdb941bf08384b0`
- `N99_clip_086_hieu.xml` · `7921facbb1ab42012f1f1ed2283b0cc98958709a2c9ba336f36a88cfb052ac57`

## Phân tích bất đồng

**Gioi han bat buoc:** v1 dung la ban AI ho tro, cung tro ly da xem/sua cac ban cua Hieu. Day KHONG phai hai luot v1 doc lap. Cac so duoc tinh that tu XML nhung khong chung minh CR cai thien dong thuan doc lap. Alpha CI rat hep chi mo ta mau/thuoc tinh hien co, khong khac phuc thien lech nay. Khong tu nhan diem rubric tu bang so.

1. clip_086 f0: v0 dung khong co lane, Hieu co 2 lane; 100 track-frame lane khong doi ung. Ban ho tro v1 dung ve lai 2 lane tu video, co bat co che o doan xe may phia truoc.
2. clip_086 f20/f35: cac hop v0 dung bam bang thong tin/cua hang va cum den trang tri. Ban ho tro bo 3 track cu, them bien cam do that group=prohibitory. Khong thay doi v0.
3. clip_086 f19-25: bien cam do bi che hoan toan 7 frame; v1 dung dung outside tai f19 va tro lai f26 cung ID. f49 bien lon nhanh khi xe tien gan; anh crop xac nhan cung bien, 1 canh bao jump khong tu dong thanh loi ID.

Quy uoc v1 hien da duoc chot NOI BO theo yeu cau Hieu, CR-H02/04; 0 CR duoc Coach duyet. Ca che dai hon vi du trong guideline va hinh hoc suy luan con can nguoi khac xac nhan. Ban tham chieu AI tai task54 la tam thoi, dung trace lane trai cua Hieu, guide lane phai va hop bien tu luot ho tro; khong phai team-gold khach quan do Quan phan xu.


Đợt chốt nội bộ: 23 ca QC đã xử lý theo case_adjudications_23.csv, CR-H02/04 áp dụng nội bộ; CR-H01/03 là giải thích quy tắc hiện có. Không sửa các số IAA hoặc ghi tác động nhân quả từ bộ v1 không độc lập.
