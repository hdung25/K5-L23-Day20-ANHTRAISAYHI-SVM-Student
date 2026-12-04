# Sàng lọc riêng tư vòng 2 · 2026-12-04

Đã xem 150/150 frame qua 15 trang contact sheet của bản video làm mờ trước khi thêm vùng bù vòng 2: 50 frame/clip, vùng y300–719 thu về 768×252 px mỗi tile. Đây là sàng lọc ảnh thu nhỏ; không phải chứng nhận không còn dữ liệu nhận diện ở mọi pixel. Không dùng số vùng detector như số mặt/biển số thật.

Đã mở crop ở độ phân giải gốc cho 18 mốc: clip_086 f29/33/35/40/45/49; clip_226 f40/42/44/46/48/49; clip_357 f20/30/35/40/45/49.

Các quan sát dẫn đến 6 vùng bù theo chuyển động:

| Clip | Vùng bù | Frame áp dụng | Bằng chứng cần đối chiếu |
|---|---|---|---|
| clip_086 | Biển số xe máy áo đen | 29–49 | f33/35 vẫn còn phần biển ngoài vùng mờ cũ |
| clip_086 | Biển số xe tay ga phía phải | 31–49 | f33/35 còn biển sáng ở đuôi xe |
| clip_226 | Đầu người áo trắng đang sang đường | 38–48 | f42 còn phần mặt nhìn ngang |
| clip_357 | Biển số xe phía phải, áo khoác sáng | 10–46 | f35/45 vùng mờ cũ không bám hết biển |
| clip_357 | Biển số xe áo đen/trắng phía giữa phải | 30–49 | f35/49 biển nhỏ còn sáng |
| clip_357 | Biển số xe áo đen phía trái | 27–49 | f30/35 ngoài đường bù cũ |

Đã thêm các vùng này trong privacy_precise.py rồi chạy lại từ video gốc. Vùng bù chỉ phục vụ làm mờ, không thêm lớp xe/người vào CVAT. Khung biển báo đã xác nhận được giữ lại để tránh làm mờ nhầm chữ/số trên biển.

Sau chạy lại, đã mở ảnh lớn clip_086 f33/35, clip_226 f42/44 và clip_357 f45 để kiểm vùng đã sửa. Cả 3 video được chuẩn hóa lại và nạp Task 40/41/42; mỗi task đủ 50 frame. Chưa khẳng định đã soi lại toàn bộ 150 ảnh lớn sau sửa.

Chưa có kiểm chéo độc lập: các mặt/biển nhỏ ở nền, xe đậu dày tại clip_226 và frame nội suy giữa các mốc vẫn cần người khác soi ở kích thước gốc. Trạng thái chia sẻ dữ liệu vẫn **⏸ Hold** đến khi kiểm chéo; không commit video, ảnh hoặc số nhận diện.
