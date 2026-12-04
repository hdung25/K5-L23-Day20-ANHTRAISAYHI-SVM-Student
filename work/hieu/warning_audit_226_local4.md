# Xác nhận 31 ứng viên clip_226 — local4

Đã xem 31/31 cặp frame trước–sau (62 ô ảnh có lặp frame) với overlay từ XML xuất CVAT task 47/job 46. Ảnh lấy từ video đã làm mờ data/clips_blurred_local3, lưu riêng trong data/audit226/page_0..6.jpg. Đây là tự kiểm tra bằng ảnh của trợ lý, không phải người kiểm chéo độc lập hoặc 31 nhãn QC2 đạt.

XML SHA-256: `03f16f0b89a5bea6c4c5f221b57c8212f70685070612baeebaffd7f50244d859`.

## Kết luận

- 7 cảnh báo QCV-21 ở biển báo #0 f41–47: cùng một biển tròn; hộp đi theo biển khi camera tiến gần. Không xác nhận lỗi gộp ID tại 7 cặp này.
- 3 cảnh báo QCV-23 ở lane #2 f1–3: vạch và cảnh nền dịch chuyển đồng thời; đường vẫn bám dải sơn trong các cặp đã xem. Không xác nhận nhảy hình học bất thường tại 3 cặp này.
- 21 cảnh báo QCV-23 ở road_curb #4: chuyển động camera có thật, nhưng đường hiện bám rìa phía mặt đường của dải trắng/gutter thay vì tiếp giáp chân mặt đứng bó vỉa. Đầu mút ở vùng cong, đặc biệt f16–17, còn lệch sang phía mặt trên/đường. Ghi cần sửa hình học cho 21 cặp này theo phương án chân bó vỉa đã chọn; không quy toàn bộ khoảng nhảy thành lỗi camera và không tự xác nhận sai số ≤5 px.
- Tổng: 10 ứng viên không xác nhận lỗi theo nội dung cảnh báo; 21 ứng viên cần xử lý hình học. 0 ứng viên chưa có quyết định ở vòng rà này. 21 dòng có thể cùng phản ánh một lỗi chọn mép có hệ thống; không có nghĩa 21 vật thể lỗi độc lập.
- Quyết định riêng phần bó vỉa: ↻ Rework. Chưa thay XML trong lần xác nhận này. Số máy vẫn là 31; không thay ngưỡng để giảm cảnh báo. Không suy ra quyết định Release toàn nhóm.

## Nhật ký từng ứng viên

| STT | Mã | Track | Cặp frame | Kết luận tự kiểm tra | Bằng chứng |
|---:|---|---:|---|---|---|
| 01 | QCV-21 | #0 | f40 → f41 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 0 |
| 02 | QCV-21 | #0 | f41 → f42 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 0 |
| 03 | QCV-21 | #0 | f42 → f43 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 0 |
| 04 | QCV-21 | #0 | f43 → f44 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 0 |
| 05 | QCV-21 | #0 | f44 → f45 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 0 |
| 06 | QCV-21 | #0 | f45 → f46 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 1 |
| 07 | QCV-21 | #0 | f46 → f47 | Không xác nhận lỗi ID | Cùng biển tròn, hộp theo biển và nền cùng dịch chuyển; sheet 1 |
| 08 | QCV-23 | #2 | f0 → f1 | Không xác nhận nhảy bất thường | Đường còn bám dải sơn; dịch chuyển cùng cảnh nền; sheet 1 |
| 09 | QCV-23 | #2 | f1 → f2 | Không xác nhận nhảy bất thường | Đường còn bám dải sơn; dịch chuyển cùng cảnh nền; sheet 1 |
| 10 | QCV-23 | #2 | f2 → f3 | Không xác nhận nhảy bất thường | Đường còn bám dải sơn; dịch chuyển cùng cảnh nền; sheet 1 |
| 11 | QCV-23 | #4 | f0 → f1 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 2 |
| 12 | QCV-23 | #4 | f1 → f2 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 2 |
| 13 | QCV-23 | #4 | f2 → f3 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 2 |
| 14 | QCV-23 | #4 | f13 → f14 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 2 |
| 15 | QCV-23 | #4 | f15 → f16 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; đầu mút vùng cong lệch; sheet 2 |
| 16 | QCV-23 | #4 | f16 → f17 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; đầu mút vùng cong lệch; sheet 3 |
| 17 | QCV-23 | #4 | f18 → f19 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 3 |
| 18 | QCV-23 | #4 | f19 → f20 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 3 |
| 19 | QCV-23 | #4 | f20 → f21 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 3 |
| 20 | QCV-23 | #4 | f21 → f22 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 3 |
| 21 | QCV-23 | #4 | f22 → f23 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 4 |
| 22 | QCV-23 | #4 | f23 → f24 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 4 |
| 23 | QCV-23 | #4 | f24 → f25 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 4 |
| 24 | QCV-23 | #4 | f25 → f26 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 4 |
| 25 | QCV-23 | #4 | f26 → f27 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 4 |
| 26 | QCV-23 | #4 | f27 → f28 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 5 |
| 27 | QCV-23 | #4 | f28 → f29 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 5 |
| 28 | QCV-23 | #4 | f29 → f30 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 5 |
| 29 | QCV-23 | #4 | f30 → f31 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 5 |
| 30 | QCV-23 | #4 | f31 → f32 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 5 |
| 31 | QCV-23 | #4 | f32 → f33 | ↻ Rework hình học | Rà lại chân bó vỉa; đường đang bám rìa ngoài dải trắng; sheet 6 |

Giới hạn: rà đúng 31 cặp được máy chỉ ra, chưa chứng minh toàn bộ clip không còn lỗi hoặc thiếu nhãn. Guideline/CR/changelog chưa sửa; chưa git add/commit/push.
