# Gợi ý Edge Cases & Nháp CR cho Huy (`@MHuy21`) — Soi trực tiếp trên 7 clip thực tế nhóm N99

> **Hướng dẫn dùng:** Huy mở đúng các frame bên dưới trong CVAT để **xác nhận trực tiếp bằng mắt**, chỉnh lại theo kết quả IAA v0 thật (thêm số liệu kappa/F1 thật vào CR!), rồi chép các dòng đã xác nhận vào `work/huy/edge_cases_huy.csv` và gửi 3–4 CR lên form/kênh của Coach duyệt.

## 1. File Pre-label `YOLOE-26s-seg` đã lọc sạch sẵn cho Huy nạp CVAT
- `work/huy/prelabel_clip_164_model.xml` (10 box tracks: `traffic_sign` & `traffic_light` sạch, đã bỏ polyline nhiễu)
- `work/huy/prelabel_clip_224_model.xml` (4 box tracks sạch)
- **Lưu ý:** Trong CVAT, upload XML này lên task để làm nền sửa nhanh, xóa các box nhận nhầm (vd. biển quảng cáo/nóc taxi) rồi tự vẽ thêm `road_curb`/`lane` bằng Track mode!

## 2. 8 Ca biên thực tế quan sát được (cần xác nhận frame chính xác trong CVAT)

| Mã gợi ý | Clip | Frame | Mô tả ca biên thấy trên video thật | Triage dự kiến | Rule ID gợi ý |
|---|---|---|---|---|---|
| `EC-Y01` | `clip_086` | `f16` | Vạch `lane` vàng liền ở giữa đường ban đêm bị đèn xe phản sáng và xe máy lướt che 3–5 frame | B (mơ hồ) | `R-TRK-01` |
| `EC-Y02` | `clip_164` | `f0` | Hai biển tròn quay mặt sau màu xám bên trái đường (không thấy mặt biển để phân nhóm) | B (mơ hồ) | `R-SIGN-01` |
| `EC-Y03` | `clip_164` | `f0` | Cụm `traffic_light` hướng cắt ngang và bị tán cây che một phần ở ngã tư | B (mơ hồ) | `R-LIGHT-01` |
| `EC-Y04` | `clip_224` | `f16` | Mép `road_curb` bên trái bị xe buýt xanh che hoàn toàn > 30 frame liên tiếp (`f16–f49`) | B (mơ hồ) | `R-TRK-02` |
| `EC-Y05` | `clip_226` | `f16` | Biển cấm dừng/đỗ bên phải nằm trong bóng râm cây & 1 biển quay mặt sau bên trái tại góc cua | C / B | `R-SIGN-01` |
| `EC-Y06` | `clip_357` | `f0` | Bảng quảng cáo xanh lớn `NSG Ads` (model YOLOE nhận nhầm là `traffic_sign`) vs biển báo QCVN 41 | B (mơ hồ) | `R-SIGN-01` |
| `EC-Y07` | `clip_052` | `f32` | Đèn tín hiệu ngã tư có bảng/hộp phụ tối màu phía trên (`#2`), ranh giới khung box chỉ ôm thân đèn | B (mơ hồ) | `R-LIGHT-01` |
| `EC-Y08` | `clip_011` | `f16` | Mũi tên sơn mặt đường `road_arrow` mờ và bị bóng đổ + xe che một phần thân mũi tên | C (khó) | `R-TRK-04` |

## 3. Nháp 3 Đề xuất CR chất lượng cao (nhớ bổ sung số liệu IAA v0 thật trước khi gửi Coach!)

1. **`CR-N99-01` (`R-SIGN-01` — thêm mới):**
   - *Vấn đề:* Trên `clip_164 f0`, `clip_226 f16` có biển báo quay mặt sau và `clip_357 f0–f49` có bảng quảng cáo xanh `NSG Ads` dễ gây nhầm với `traffic_sign` (chèn số liệu F1/kappa `traffic_sign` từ IAA v0).
   - *Quy tắc đề xuất:* `[R-SIGN-01] Khi biển báo quay mặt sau (không thấy mặt biểu tượng) hoặc là bảng quảng cáo/biển hiệu cửa hàng không thuộc QCVN 41, thì không gán nhãn traffic_sign; chỉ gán biển thấy rõ mặt trước ≥ 10×10 px, đạt giảm FP biển báo và kappa traffic_sign.group ≥ 0,80.`
2. **`CR-N99-02` (`R-TRK-02` — sửa):**
   - *Vấn đề:* Trên `clip_224 f16–f49` (xe buýt che lề trái > 30 frame) và `clip_086 f16` (xe máy che vạch vàng), quy tắc v0 chưa tách rõ ngưỡng thời lượng giữ `occluded=1` vs chuyển `outside=1` (chèn số liệu F1/polyline px từ IAA v0).
   - *Quy tắc đề xuất:* `[R-TRK-02] Khi phần tử đường bị xe che ≥ 70% trong ≤ 5 frame và vẫn nội suy được biên sai số ≤ 5 px, thì giữ track và bật occluded=1; nếu che kín hoàn toàn > 5 frame liên tiếp (như xe buýt che lề đường), thì đặt outside=1 từ frame che thứ nhất và nối lại cùng track_id nếu hiện lại, đạt QCV-24 = 0 và độ lệch polyline ≤ 5 px.`
3. **`CR-N99-03` (`R-LIGHT-01` — sửa):**
   - *Vấn đề:* Trên `clip_052 f32` (cụm đèn có hộp phụ phía trên) và `clip_164 f0` (đèn hướng cắt ngang bị cây che), dễ lệch box và nhầm thuộc tính `color` (chèn số liệu kappa `traffic_light.color` & flicker từ IAA v0).
   - *Quy tắc đề xuất:* `[R-LIGHT-01] Khi gán traffic_light, thì chỉ ôm sát phần thân hộp đèn hướng lưu thông chính (bỏ bảng phụ/khung cột), đổi màu color đúng tại frame sáng rõ và giữ ổn định ≥ 3 frame (nếu lóa/khuất hoàn toàn gán unknown), đạt 0 lần flicker giả (QCV-22 = 0) và kappa color ≥ 0,80.`
