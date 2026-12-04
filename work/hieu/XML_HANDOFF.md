# XML Hiếu gửi nhóm · N99 · D20-AI20k

Đợt đồng bộ này gửi 3 XML v1 đã xuất thật từ CVAT local (CVAT for video 1.1, không kèm ảnh), đã làm sạch metadata. Bản v0 overlap và Task 2 review đã có từ trước, giữ nguyên. Các câu “chưa commit/push” trong nhật ký local mô tả thời điểm rà trước đợt đồng bộ này.

| File | Frame | Track | Ứng viên check_tracks |
|---|---:|---:|---:|
| submission/cvat_export/v0/N99_clip_086_hieu.xml | 50 | 3 | 1 |
| submission/cvat_export/v1/N99_clip_086_hieu.xml | 50 | 3 | 0 |
| submission/cvat_export/v1/N99_clip_226_hieu.xml | 50 | 6 | 28 |
| submission/cvat_export/v1/N99_clip_357_hieu.xml | 50 | 13 | 35 |

Clip_226 đã sửa bó vỉa ở 34 frame, kiểm lại và export từ task 47. Clip_357 có 2 track beacon bổ sung. Nhật ký: LOCAL_REVIEW5.md, check_tracks_226_local5.md, warning_audit_226_local4.md (lịch sử trước sửa), warning_audit_357_local4.md.

Đây là nhãn có trợ lý AI hỗ trợ và tự rà; các số cảnh báo không phải QC2 độc lập hoặc số lỗi thật. Nhóm có thể dùng XML để chạy phép đo, nhưng cần giữ trạng thái guideline/CR/changelog chưa chốt theo yêu cầu Hiếu. Không ghi Coach duyệt, không ghi đã kiểm chéo riêng tư độc lập hoặc Release. Chưa có IAA/F1/gold mới trong đợt này. Không gửi video/ảnh lên Git.
