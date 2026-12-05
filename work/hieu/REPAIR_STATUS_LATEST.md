# Trạng thái mới nhất sau sửa 011/052 · 2026-12-05

Thay thế trạng thái “4 lỗi chưa sửa / 9 ca mơ hồ” trong các snapshot trước. Nhãn được trợ lý AI sửa theo yêu cầu Hiếu, không ghi Dũng tự thao tác hoặc nguồn độc lập. Hai XML vẫn giữ bí danh/file chủ sở hữu để bàn giao, provenance sửa ghi ở đây.

## Sửa clip_011 — CVAT task49/job48

- Track0 theo biển tên đường xuyên f0–9, group=information; bỏ đoạn bám bảng tối phía trên. outside f10.
- Track1 theo đúng biển tròn f0–11, group=prohibitory; outside f12. Đã soi f0–12, không hoán đổi sang biển tên đường tại f7.
- Track2/3 cũ bị xóa: soi bối cảnh rộng f17/21/25/27/43/44/48 cho thấy vật thể gắn ở đầu xe buýt và cùng chuyển động với xe, là gương chiếu hậu. Các crop hẹp trước đó khiến chúng bị nhầm là tín hiệu giao thông. Không gán lớp xe hoặc gương mới.
- Xuất CVAT video1.1, scrub metadata, 50 frame/2 track/22 track-frame. 17 ứng viên QCV-21 là dịch chuyển hộp hai biển theo camera ở f1–11; đã xem cùng vật thể trên các frame đó. Chưa là xác nhận QC2 độc lập hoặc sai số so với gold.

## Sửa clip_052 — CVAT task50/job49

- Nối lại đèn chính liên tục f10–43, green, outside f44. Đã thêm f11/12/14/16 và các khoảng rơi nhãn về sau, sửa f17 không bám bảng phía trên. Gộp đoạn đèn chính trước đây bị tách/trùng giữa ID0 và ID2. f43 vẫn thấy một phần đèn ở mép phải, f44 đã ra khỏi ảnh; đã xem crop gốc hai frame này.
- Bỏ track bảng chữ nhật phía trên và chữ/logo cửa hàng bị nhận nhầm thành phần tử giao thông. Không tự tạo mã QC Day11 chưa có trong repo.
- Track1 mới là đèn nhỏ lặp phía dưới, f34–42, green, outside f43. Điểm đặt từ pixel đèn xanh và vỏ đèn trong ảnh gốc, không lấy vị trí trên cột vàng từ model.
- Track2 mới là cụm đèn bên trái: f36–45, unknown tới f44 khi chưa đọc màu, red ở f45 khi bóng đỏ đã nhìn thấy; outside f46. Đã soi cả f36–46, bổ sung f38 bị rơi nhãn và kéo tới đúng lúc rời ảnh.
- 50 frame/3 track/53 track-frame. Có 6 ứng viên: 5 hộp nhảy nhanh khi tiến/quay camera và 1 thay đổi unknown sang red lúc có bằng chứng mới. Đã xem các frame này; không làm phẳng màu hoặc thay ngưỡng để xóa cảnh báo. Không khẳng định toàn clip hết lỗi/thiếu nhãn.

## QC và báo cáo

- Đã giữ snapshot XML và kết quả QC cũ trong data/fix_dung (ignored). recovered_qc_review.md là nhật ký trước sửa, không phải kết quả cho XML mới.
- Các ID/lớp/hình học đã thay đổi nên lấy lại 10 mẫu mỗi clip bằng qa_helper từ XML mới. Cả 20 dòng trong work/quan/qc2_quan.csv và submission/qc2_sheet.csv ghi pending kiểm độc lập, không ghi lỗi cũ thành lỗi hiện tại hoặc tự điền đạt.
- work/hieu/qc_report_partial.md được dựng lại bằng hàm thật của repo: tọa độ hợp lệ 20 dòng, 0 dòng sai cấu trúc, 20 pending, kết luận “Kiểm thêm”. Số lỗi bằng 0 ở đây là chưa có kết quả reviewer mới, không chứng minh không có lỗi.
- record_recovered_qc.py và finalize_partial_package.py đã chặn áp lại kết quả trước sửa khi repair_state tồn tại. Dùng requeue_repaired_qc.py để lấy mẫu đúng phiên bản.
- present_draft.pdf được cập nhật số liệu snapshot, vẫn là nháp 5 trang. Chưa điền IAA/F1/gold cuối hoặc xác nhận cá nhân thành viên khác.

## Vẫn thiếu dữ liệu độc lập

Git origin/main vẫn 8fc94b0, chưa có XML mới: thiếu v0 Huy; v1 overlap Dũng/Huy; v1 clip_164/224; team-gold. Không sao nhãn Hiếu sang các bí danh đó. Do vậy chưa chạy được bộ IAA/gold đầy đủ hoặc kiểm đủ mẫu trên 7 clip. Kiểm riêng tư độc lập và CR được duyệt vẫn chưa có.

Trạng thái lúc soạn trước đợt đồng bộ: chưa commit/push. Xem SYNC_2026-12-05.md và Git để xác nhận bàn giao sau đó. Ảnh/video giữ trong data ignored, không đưa vào gói Git. Các báo cáo trước đây giữ làm lịch sử; dùng file này cùng qc_report_partial.md cho trạng thái hiện tại.
