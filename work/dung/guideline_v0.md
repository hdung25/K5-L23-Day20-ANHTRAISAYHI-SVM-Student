# Guideline v0 · Nhóm ANHTRAISAYHI (L2 · [MÃ NHÓM]) · Road v2.0 · Ngày 2026-12-04

> **Phạm vi:** Tối đa 1 trang (xuất thành `submission/guideline_v0.pdf`). Chỉ gán **4–5 lớp phần tử đường** đã chọn xuyên suốt cả vòng 1 (v0) và vòng 2 (v1). **Tuyệt đối không gán xe, người, hay lớp ngoài phạm vi.**

## 1. Lớp cốt lõi (đề xuất 5 lớp từ `clip_metadata.csv` 30 clip, chốt sau khi mở clip)

| Lớp | Hình học CVAT | Thuộc tính bắt buộc (**đổi theo thời gian**) | Lý do chọn (có số liệu từ pool 30 clip & overlap `clip_086`) |
|---|---|---|---|
| `lane` | polyline | `position` (L1/R1/L2/R2/other), `style` (solid/dashed), `color` (white/yellow/other), `kind` (single/double) | Yếu tố chính của **overlap clip `clip_086`** (ban đêm, đô thị); cung cấp `lane.style` & `lane.color` để đo kappa/α và độ lệch polyline (≤ 5 px). |
| `road_curb` | polyline | — | Xuất hiện là yếu tố chính ở **11/30 clip (36,7%)**, phổ biến nhất trên đường đô thị Việt Nam; giúp định biên lòng đường. |
| `traffic_light` | rectangle | **`color` (red/yellow/green/off/unknown)**, `type` (vehicle/pedestrian/beacon) | Xuất hiện ở **10/30 clip (33,3%)** (gồm nhiều clip ban đêm/dusk); có thuộc tính động **`color`** để đo kappa/α và kiểm lỗi flicker (QCV-22). |
| `traffic_sign` | rectangle | `group` (prohibitory/mandatory/warning/information/supplementary/other) | Xuất hiện ở **11/30 clip (36,7%)**; cung cấp `traffic_sign.group` để đo kappa/α và dễ phát sinh bất đồng nhóm biển cần Triage/CR. |
| `road_arrow` *(hoặc `crosswalk`)* | polygon | `direction` *(với `road_arrow`)* | Lớp thứ 5 tùy theo 6 clip riêng sau khi phân clip (`road_arrow` 2/30 clip, `crosswalk` 1/30 clip); bỏ nếu không có trong 7 clip bắt buộc để giữ gọn 4 lớp. |

## 2. Năm quy tắc video cốt lõi (khuôn bắt buộc)

> Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`

1. **ID ổn định:** `[R-TRK-01]` Khi cùng một phần tử đường (`lane`, `road_curb`, `traffic_light`, `traffic_sign`) xuất hiện liên tiếp hoặc khuất tạm ≤ 5 frame rồi hiện lại ở cùng vị trí vật lý, thì track phải giữ nguyên `track_id` (Track mode, bật `outside=1` khi khuất), đạt `0` lần tách track giả (ID switch = 0).
   - *Ví dụ dương:* `[clip_086 f..]` · *Ví dụ âm:* `[clip_086 f..]` · *Nguồn:* Road v2.0 §Track · *Phiên bản:* v0
2. **Khi bị che khuất:** `[R-TRK-02]` Khi phần tử đường bị xe/vật cản che ≥ 70% diện tích hoặc chiều dài và không còn thấy biên rõ, thì nhãn phải bật `occluded=1` (nếu suy ra biên với sai số ≤ 5 px) hoặc đặt `outside=1` (nếu che hoàn toàn), đạt độ lệch polyline ≤ 5 px và IoU box/polygon ≥ 0,5.
   - *Ví dụ dương:* `[clip/f..]` · *Ví dụ âm:* `[clip/f..]` · *Nguồn:* Road v2.0 §Occlusion · *Phiên bản:* v0
3. **Khi nào kết thúc track:** `[R-TRK-03]` Khi đối tượng rời khỏi khung hình, bị mờ lóa ban đêm không nhận diện được, hoặc kích thước nhỏ hơn 10×10 px (box) / ngắn hơn 15 px (polyline) liên tiếp đến hết clip, thì track phải đặt `outside=1` ngay tại frame đầu tiên không thỏa, đạt `0` lỗi vòng đời track (QCV-24 = 0).
   - *Ví dụ dương:* `[clip/f..]` · *Ví dụ âm:* `[clip/f..]` · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
4. **Khi nào bắt đầu track mới:** `[R-TRK-04]` Khi một phần tử đường mới đi vào khung hình đạt ≥ 10×10 px (box) hoặc ≥ 15 px (polyline), hoặc vạch `lane` chuyển kiểu vĩnh viễn (`solid` ↔ `dashed`) không do che khuất, thì phải mở track mới ngay tại frame đầu tiên thỏa điều kiện, đạt không bỏ sót ≥ 2 frame liên tiếp.
   - *Ví dụ dương:* `[clip/f..]` · *Ví dụ âm:* `[clip/f..]` · *Nguồn:* Road v2.0 §Lifecycle · *Phiên bản:* v0
5. **Thuộc tính đổi theo thời gian:** `[R-LIGHT-01]` Khi `traffic_light` đổi màu trong video (đặc biệt clip đêm/chói đèn), thì thuộc tính `color` chỉ được đổi đúng frame đèn sáng màu mới rõ và giữ ổn định ≥ 3 frame (trừ nhấp nháy thật); nếu lóa/mờ không đọc được thì gán `unknown`, đạt `0` lần flicker giả (QCV-22 = 0).
   - *Ví dụ dương:* `[clip/f..]` · *Ví dụ âm:* `[clip/f..]` · *Nguồn:* Road v2.0 §TrafficLight · *Phiên bản:* v0

## 3. Ca chưa rõ (để ngỏ cho Task 5, ghi vào `edge_cases.csv`)

- [Ghi từ kết quả gán thử 3 frame trên `clip_086` của Hiếu ở Task 1: ví dụ vạch làn ban đêm bị phản sáng/mờ, đèn tín hiệu xa bị lóa, vỉa hè bị xe máy đậu che...]
