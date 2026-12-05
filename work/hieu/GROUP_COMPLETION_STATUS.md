# Trạng thái nhóm - 05/12/2026

## Đã có trong gói kỹ thuật

Kiểm cuối: **26/26 lệnh PASS**, selftest và **107 unit test** đạt; session verify --submission báo đủ tệp/export. PASS này không kiểm chứng tính độc lập hoặc phê duyệt chất lượng.

- [x] 11 XML bắt buộc theo bộ 2 annotator: 2 v0, 9 v1 (6 clip riêng + 2 overlap + 1 tham chiếu AI); mỗi file 50 frame.
- [x] Model/review và prelabel_report: 1 accept, 1 edit, 8 delete, 4 missed; snapshot frozen giữ nguyên.
- [x] Báo cáo IAA hai vòng và Gold từ script; v1 F1 kỹ thuật 0,8042, không phải phép đo độc lập.
- [x] 70 tọa độ/7 clip đã tự rà hình bằng AI, có hash; 23 pending, 0 kiểm chéo người độc lập.
- [x] Memo ⏸ Hold, 10 ca biên, 3 CR đề xuất, guideline v1 fallback giữ nguyên v0.
- [x] Bộ present.pdf 5 trang và câu trả lời exit/retro dựa trên số liệu, ghi rõ cần thành viên xác nhận.
- [x] AI privacy first-pass cho 4 clip phục hồi; video/ảnh ở local, không đưa vào Git.

## Điều kiện chất lượng chưa hoàn tất

- [ ] Người khác xác nhận/sửa 23 mẫu pending và rà lại 70 mẫu nếu cần kiểm chéo độc lập.
- [ ] Dũng/Hiếu xác nhận quy trình v1 độc lập; Quân/người thay thế phân xử tham chiếu task54. Bản AI hiện tại không đáp ứng tính độc lập dù checker định dạng có thể PASS.
- [ ] Phản hồi thực tế của CR: hiện 0 được duyệt; chưa áp dụng rule mới.
- [ ] Kiểm riêng tư native frame, sửa các vùng che thiếu/che nhầm trước khi dùng/chia sẻ video đã xử lý.
- [ ] Thành viên xác nhận phần tự chấm/retro; chưa giả mạo trải nghiệm hay chữ ký.

Không xác nhận đạt 90% điểm hoặc 90% yêu cầu chất lượng. Đây là bộ kỹ thuật có nguồn hỗ trợ minh bạch; xem submission/ANNOTATION_PROVENANCE.md trước khi đọc điểm/số của script. Kết quả kiểm tra tái lập: RUN_ALL_RESULTS.md.
