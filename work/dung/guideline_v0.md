# Guideline v0 · Nhóm N99 (ANHTRAISAYHI · L2) · Road v2.0 · Ngày 2026-12-04

> **Phạm vi:** Tối đa 1 trang (`submission/guideline_v0.pdf`). Áp dụng thống nhất **5 lớp phần tử đường** bên dưới cho cả vòng 1 (v0) và vòng 2 (v1) trên 7 clip bắt buộc (`clip_086`, `clip_011`, `clip_052`, `clip_164`, `clip_224`, `clip_226`, `clip_357`). **Tuyệt đối không gán xe, người, hay lớp ngoài 5 lớp đã chọn.**

## 1. Năm lớp cốt lõi và lý do chọn (theo 7 clip bắt buộc của nhóm N99)

| Lớp | Hình học CVAT | Thuộc tính bắt buộc (**đổi theo thời gian**) | Vì sao chọn (số liệu từ `session.md` & `clip_metadata.csv`) |
|---|---|---|---|
| `lane` | polyline | `position` (L1/R1/L2/R2/other), `style` (solid/dashed), `color` (white/yellow/other), `kind` (single/double) | Yếu tố chính trên **overlap clip `clip_086`** (ban đêm, đường đô thị); cung cấp `lane.style`, `lane.color` để đo kappa/α và sai số polyline ≤ 5 px. |
| `road_curb` | polyline | — | Yếu tố chính ở **2/7 clip (28,6%)** (`clip_224`, `clip_226`) và 11/30 clip toàn pool; xác định mép vỉa hè/giới hạn lòng đường. |
| `traffic_light` | rectangle | **`color` (red/yellow/green/off/unknown)**, `type` (vehicle/pedestrian/beacon) | Yếu tố chính ở **2/7 clip (28,6%)** (`clip_011`, `clip_052`) với gợi ý YOLOE-26s-seg; có thuộc tính động **`color`** để đo kappa/α và kiểm flicker (QCV-22). |
| `traffic_sign` | rectangle | `group` (prohibitory/mandatory/warning/information/supplementary/other) | Yếu tố chính ở **2/7 clip (28,6%)** (`clip_164`, `clip_357`) với gợi ý YOLOE-26s-seg; cung cấp `traffic_sign.group` để đo kappa/α. |
| `road_arrow` | polygon | `direction` | Yếu tố chính ở **2/7 clip (28,6%)** (`clip_011`, `clip_357` — lối lên cầu/nút giao); hoàn thiện **100% (7/7 clip)** các yếu tố chính được phân. |

## 2. Năm quy tắc video cốt lõi (khuôn bắt buộc)

> Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **ID ổn định:** `[R-TRK-01]` Khi cùng một phần tử đường thuộc 5 lớp trên xuất hiện liên tiếp hoặc bị che tạm ≤ 5 frame rồi hiện lại ở cùng vị trí vật lý, thì track phải giữ nguyên `track_id` (Track mode, đặt `outside=1` lúc khuất hoàn toàn), đạt `0` lần tách/tráo ID giả (`ID switch = 0`, `QCV-21 = 0`).
   - *Ví dụ dương:* `clip_086` (vạch làn giữ 1 `track_id` xuyên suốt khi xe máy lướt qua ≤ 5 frame) · *Ví dụ âm:* tách thành 2 `track_id` mới sau khi bị che · *Nguồn:* Road v2.0 §Track · *Phiên bản:* v0
2. **Khi bị che khuất:** `[R-TRK-02]` Khi phần tử đường bị xe/vật cản che ≥ 70% chiều dài hoặc diện tích và mất biên rõ, thì nhãn phải bật `occluded=1` nếu vẫn suy ra vị trí chính xác, hoặc đặt `outside=1` nếu che hoàn toàn, đạt độ lệch polyline ≤ 5 px và IoU box/polygon ≥ 0,5.
   - *Ví dụ dương:* `clip_224`/`clip_226` (mép `road_curb` bị xe đậu che một đoạn → bật `occluded=1`) · *Ví dụ âm:* vẽ polyline xuyên bừa qua dãy xe làm lệch > 10 px (`QCV-23`) · *Nguồn:* Road v2.0 §Occlusion · *Phiên bản:* v0
3. **Khi nào kết thúc track:** `[R-TRK-03]` Khi đối tượng rời khỏi khung hình, bị mờ/lóa ban đêm không còn nhận diện được, hoặc nhỏ hơn 10×10 px (box) / ngắn hơn 15 px (polyline) cho đến hết clip, thì track phải đặt `outside=1` ngay tại frame đầu tiên không thỏa điều kiện, đạt `0` frame nhãn "ma" (`QCV-24 = 0`).
   - *Ví dụ dương:* `clip_052` (`traffic_light` đi qua đỉnh khung hình → `outside=1` đúng frame biến mất) · *Ví dụ âm:* để khung hộp trôi thừa ≥ 2 frame sau khi đèn khuất · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
4. **Khi nào bắt đầu track mới:** `[R-TRK-04]` Khi một phần tử đường mới xuất hiện đạt kích thước tối thiểu ≥ 10×10 px (`traffic_light`/`traffic_sign`), ≥ 15 px (`lane`/`road_curb`) hoặc thấy rõ đầu mũi tên (`road_arrow`), hay vạch `lane` đổi kiểu vĩnh viễn (`solid` ↔ `dashed`), thì phải tạo track mới ngay tại frame đầu tiên thỏa điều kiện, đạt không bỏ sót ≥ 2 frame liên tiếp.
   - *Ví dụ dương:* `clip_164`/`clip_357` (mở track `traffic_sign` ngay khi khung biển ≥ 10×10 px và đọc được nhóm) · *Ví dụ âm:* bỏ qua 5 frame đầu khi biển đã rõ · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
5. **Thuộc tính đổi theo thời gian:** `[R-LIGHT-01]` Khi `traffic_light` đổi màu trong clip, thì thuộc tính `color` chỉ được đổi đúng tại frame đèn sáng màu mới rõ ràng và giữ ổn định tối thiểu 3 frame liên tiếp (trừ đèn nhấp nháy thật); nếu lóa sáng hoặc quá xa không đọc được thì gán `unknown`, đạt `0` lần flicker giả (`QCV-22 = 0`).
   - *Ví dụ dương:* `clip_011`/`clip_052` (giữ `red` liên tục rồi chuyển `green` đúng frame đổi màu, không nhảy `unknown` 1 frame giữa chừng) · *Ví dụ âm:* chuỗi `R,R,G,R,G,G` tạo 2 lần đổi giả · *Nguồn:* Road v2.0 §TrafficLight · *Phiên bản:* v0

## 3. Ca chưa rõ (để ngỏ cho Task 5, ghi vào `edge_cases.csv`)

- **Ban đêm / phản sáng (`clip_086`):** Vạch `lane` mờ hoặc bị đèn xe chiếu lóa — ranh giới phân biệt `white` vs `yellow` và ngưỡng dừng vẽ ở khoảng cách xa.
- **Mép `road_curb` bị che kéo dài (`clip_224`, `clip_226`):** Khi xe máy đậu che liên tục > 5 frame, nên giữ `occluded=1` hay ngắt `outside=1`.
- **Biển ghép / mũi tên bị mòn (`clip_164`, `clip_357`, `clip_011`):** Cách gán `traffic_sign.group` khi biển mờ/nhỏ hoặc `road_arrow.direction` với mũi tên rẽ ghép (đi thẳng + rẽ trái/phải).
