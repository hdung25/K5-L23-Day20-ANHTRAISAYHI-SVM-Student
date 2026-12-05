# Nháp Slide 3 (Phụ trách: Triệu Hoàng Hiếu · `@hieuwewe123`)

## Slide 3 · Đồng thuận v0 → v1 (3 annotator độc lập trên `clip_086`)

Trạng thái Git 8fc94b0: có 2/3 bản overlap v0 (Dũng, Hiếu), 1/3 bản overlap v1 (Hiếu). Quân đã tạo báo cáo IAA v0 hai người; chưa đủ bộ so sánh v0 → v1 cho 3 người. Không điền số của nhóm khác hoặc dùng số track/cảnh báo tự động thay IAA. Các XML v1 của Hiếu đã bàn giao, nhưng guideline/CR/changelog chính thức đang tạm dừng.

- Bảng số liệu thật từ `submission/iaa_report.md` (so sánh 3 cặp `dung↔hieu`, `dung↔huy`, `hieu↔huy`):
  - F1 theo lớp: v0 → v1
  - Độ lệch polyline trung bình (px, mục tiêu ≤ 5 px): v0 → v1
  - Cohen's kappa & Krippendorff α (CI 95%): v0 → v1
  - ID switch / 100 track-frame & Flicker: v0 → v1
- Nhận xét ngắn gắn liền con số cụ thể (chỉ số nào cải thiện mạnh nhất sau khi áp dụng CR v1)

## Ghi chú người trình bày — dữ liệu sẵn có, chưa phải IAA

| Bản Hiếu đã bàn giao | Frame | Track | Ứng viên máy còn lại |
|---|---:|---:|---:|
| Overlap 086 v0 | 50 | 3 | 1 |
| Overlap 086 v1 | 50 | 3 | 0 |
| Clip riêng 226 v1 | 50 | 6 | 28 |
| Clip riêng 357 v1 | 50 | 13 | 35 |

Đã sửa bó vỉa ở 34 frame clip_226; bổ sung 2 beacon clip_357. Không diễn giải chênh lệch cảnh báo thành cải thiện đồng thuận hoặc tỷ lệ lỗi. Khi đủ 3 bản độc lập mỗi vòng, chạy lại script IAA và thay bảng chỉ số đang chờ; QC2 không phải điều kiện kỹ thuật để chạy IAA, nhưng quyết định chất lượng cuối phải đợi team-gold/QC2 thật. Nhóm cần chốt nội dung guideline áp dụng và rà lại v1 trước khi gọi đó là kết quả vòng cuối.
