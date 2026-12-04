# Guideline v0 · Nhóm ANHTRAISAYHI (L2 · [MÃ NHÓM]) · Road v2.0 · Ngày [YYYY-MM-DD]

> **Phạm vi:** Tối đa 1 trang (xuất thành `submission/guideline_v0.pdf`). Chỉ gán 4–5 lớp phần tử đường đã chọn cho cả vòng 1 (v0) và vòng 2 (v1). **Không gán xe, người, hay lớp ngoài phạm vi.**

## 1. Lớp cốt lõi (chốt 4–5 lớp sau khi xem clip được phân ở Bước 0)

| Lớp | Hình học CVAT | Thuộc tính bắt buộc (**đổi theo thời gian**) | Vì sao chọn (dựa trên clip thực tế của nhóm) |
|---|---|---|---|
| `lane` | polyline | `position` (L1/R1/L2/R2/other), `style` (solid/dashed), `color` (white/yellow/other), `kind` (single/double) | [Cập nhật sau khi xem 7 clip được phân] |
| `traffic_light` | rectangle | **`color` (red/yellow/green/off/unknown)**, `type` (vehicle/pedestrian/beacon) | [Cập nhật sau khi xem 7 clip được phân] |
| `traffic_sign` | rectangle | `group` (prohibitory/mandatory/warning/information/supplementary/other) | [Cập nhật sau khi xem 7 clip được phân] |
| `crosswalk` | polygon | — | [Cập nhật hoặc đổi sang `road_curb`/`stop_line`/`drivable` tùy clip] |
| `stop_line` *(hoặc lớp thứ 5 phù hợp)* | polyline | — | [Cập nhật sau khi xem 7 clip được phân] |

## 2. Năm quy tắc video cốt lõi (khuôn bắt buộc)

> Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **ID ổn định:** `[R-TRK-01]` Khi cùng một phần tử đường xuất hiện liên tiếp hoặc khuất tạm ≤ 5 frame rồi hiện lại ở cùng vị trí vật lý, thì track phải giữ nguyên `track_id` (dùng Track mode, bật `outside=1` khi khuất), đạt `0` lần tách track không cần thiết (ID switch = 0).
   - *Ví dụ dương:* [clip/frame] · *Ví dụ âm:* [clip/frame] · *Nguồn:* Road v2.0 §Track · *Phiên bản:* v0
2. **Khi bị che khuất:** `[R-TRK-02]` Khi phần tử đường bị xe hoặc vật cản che mất ≥ 70% diện tích/chiều dài và không còn thấy biên rõ ràng, thì nhãn phải đánh dấu `occluded=1` (nếu còn suy ra được vị trí với sai số ≤ 5 px) hoặc chuyển `outside=1` (nếu che hoàn toàn), đạt độ lệch hình học ≤ 5 px (polyline) / IoU ≥ 0,5 (box/polygon).
   - *Ví dụ dương:* [clip/frame] · *Ví dụ âm:* [clip/frame] · *Nguồn:* Road v2.0 §Occlusion · *Phiên bản:* v0
3. **Khi nào kết thúc track:** `[R-TRK-03]` Khi phần tử đường rời khỏi khung hình hoặc bị che hoàn toàn cho đến hết clip (hoặc box nhỏ hơn 10×10 px / polyline ngắn hơn 15 px không còn nhận diện được), thì track phải đặt `outside=1` ngay tại frame đầu tiên không còn nhìn thấy, đạt `0` frame nhãn "ma" ngoài đối tượng (QCV-24 = 0).
   - *Ví dụ dương:* [clip/frame] · *Ví dụ âm:* [clip/frame] · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
4. **Khi nào bắt đầu track mới:** `[R-TRK-04]` Khi một phần tử đường mới đi vào khung hình và đủ lớn để phân biệt lớp (box ≥ 10×10 px hoặc đoạn vạch dài ≥ 15 px), hoặc vạch làn đổi kiểu vĩnh viễn (`solid` ↔ `dashed`) không phải đứt quãng do che, thì phải tạo track mới ngay tại frame đầu tiên thỏa điều kiện, đạt không bỏ sót ≥ 2 frame liên tiếp.
   - *Ví dụ dương:* [clip/frame] · *Ví dụ âm:* [clip/frame] · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
5. **Thuộc tính đổi theo thời gian:** `[R-LIGHT-01]` Khi `traffic_light` đổi trạng thái màu trong video, thì thuộc tính `color` chỉ được đổi đúng tại frame đèn sáng màu mới rõ ràng và giữ ổn định tối thiểu 3 frame liên tiếp (trừ lúc nhấp nháy thật), nếu đèn mờ/lóa không đọc được thì gán `unknown`, đạt `0` lần flicker giả (QCV-22 = 0).
   - *Ví dụ dương:* [clip/frame] · *Ví dụ âm:* [clip/frame] · *Nguồn:* Road v2.0 §TrafficLight · *Phiên bản:* v0

## 3. Ca chưa rõ (để ngỏ cho Task 5, ghi vào `edge_cases.csv`)

- [Ghi từ kết quả gán thử 3 frame của Hiếu ở Task 1, kèm mã `EC-H01`, `EC-H02`, `EC-H03`...]
