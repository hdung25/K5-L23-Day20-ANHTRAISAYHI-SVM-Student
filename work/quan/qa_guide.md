# Hướng dẫn nhanh cho Quân (`@phamminhquan1101` · QA Lead & Team-Gold)

## 1. Đã hỗ trợ sẵn cho Quân
- Đã quan sát trực tiếp đủ 7 clip bắt buộc và điền sẵn cột `weather` trong `submission/clip_metadata.csv`. Quân mở kiểm tra lại nếu thấy cần bổ sung chi tiết ở `difficulty_notes`.
- Xem thêm gợi ý 8 ca biên thực tế trong `work/huy/edge_cases_and_cr_guide.md` để test 3 frame đầu trên `clip_086` và xác nhận ≥ 3 ca vào `work/quan/edge_cases_quan.csv` (`EC-Q01..03`).

## 2. Lệnh lấy mẫu QC 2 siêu nhanh (tự sinh đúng tọa độ `(clip, frame, track_id)` từ XML v1 thật)
Khi đã có `v1/N99_clip_086_team-gold.xml` và 3 XML v1 của Dũng/Huy (`clip_011`, `clip_052`, `clip_164`), Quân chạy 4 lệnh này để sinh sẵn đúng **40 tọa độ phân tầng đầu/giữa/cuối** vào `work/quan/qc2_quan.csv`, sau đó **mở từng frame trong CVAT kiểm tra thật** rồi điền kết quả (`qc_code`, `severity`, `rule_id`, `note`):

```powershell
py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_086_team-gold.xml --clip clip_086 --n 10 --prefix QC-Q --start-index 1  --append-to work/quan/qc2_quan.csv
py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_011_dung.xml      --clip clip_011 --n 10 --prefix QC-Q --start-index 11 --append-to work/quan/qc2_quan.csv
py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_052_dung.xml      --clip clip_052 --n 10 --prefix QC-Q --start-index 21 --append-to work/quan/qc2_quan.csv
py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_164_huy.xml       --clip clip_164 --n 10 --prefix QC-Q --start-index 31 --append-to work/quan/qc2_quan.csv
```

> **Lưu ý quan trọng:** Nhãn ĐẠT để trống cả `qc_code` và `severity` (xóa chữ `CHỜ REVIEWER MỞ CVAT XÁC NHẬN` thành `ok`). Nhãn CÓ LỖI bắt buộc điền đủ `qc_code`, `severity` (`chính` cho QCV-21/22/24, `nhẹ` cho QCV-23) và `rule_id` (`R-TRK-01..04`, `R-LIGHT-01`, `R-SIGN-01`...).
