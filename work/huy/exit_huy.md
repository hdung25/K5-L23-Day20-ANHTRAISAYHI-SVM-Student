### @MHuy21 (Dương Mạnh Huy)

> Nháp do trợ lý soạn từ số liệu trong `submission/`, Huy duyệt lại.

1. Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.
   - F1 gộp trên `clip_086` (cặp dung↔hieu): **0,00 (v0) → 0,80 (v1)**. Ở v1: `lane` F1 0,72, lệch trung bình 8,0 px, chỉ 26% trong ngưỡng ≤ 5 px; `traffic_sign` F1 1,00.
   - Giới hạn: hai bản v1 được cùng một trợ lý AI hỗ trợ nên mức tăng này không chứng minh đồng thuận độc lập hay tác dụng của CR. Cặp so sánh không gồm bản của huy.
2. Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.
   - **R-TRK-02 / CR-H02, `clip_226` f20** (ca EC-H06): mép sơn trắng và chân bó vỉa tạo hai biên khác nhau. Nhóm chốt nội bộ vẽ `road_curb` theo chân giáp lòng đường; CR này chưa được Coach duyệt.
3. Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.
   - **✓ Release**: 70 nhãn trên 7 clip, 0 lỗi nặng, lỗi chính 0/70 (0,0% ≤ 5%), 0 ca mơ hồ chờ duyệt.
   - Giới hạn: 70 nhãn là AI tự rà, nhóm báo đã kiểm chéo nhưng không ghi số mẫu người kiểm, và 0 CR được Coach duyệt. Release này không phải chứng nhận đạt điều kiện kiểm độc lập của lab.
