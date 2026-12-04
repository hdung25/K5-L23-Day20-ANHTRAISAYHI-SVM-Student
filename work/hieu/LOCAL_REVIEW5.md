# Sửa bó vỉa clip_226

Đã sửa 34 frame nhìn thấy của road_curb #4 (f0–33), theo ranh giới phía trong dải trắng tiếp giáp chân bó vỉa. Đã xem lại 34/34 crop có đường mới; bỏ cách fit tự động gây lượn sai ở vùng cong và đặt lại các điểm từ ảnh. Giữ outside từ f34. Đây là tọa độ tự rà, chưa có gold chứng minh sai số ≤5 px.

Đã nạp vào CVAT task 47/job 46, xuất lại submission/cvat_export/v1/N99_clip_226_hieu.xml và scrub metadata. File đủ 50 frame, 6 track, 114 track-frame. Đối chiếu XML sau export với bản nhập: hình học/thuộc tính khớp; 5 track còn lại không đổi. Bản trước có backup trong data/local5. SHA-256 bản mới: `9ba991d13817678951669616657c1fe4fc381066802d5452dde4dee9a8400344`.

## Kiểm tra lại cảnh báo clip_226

Máy còn 28 ứng viên: 7 QCV-21 ở biển báo #0; 3 QCV-23 ở lane #2; 18 QCV-23 ở bó vỉa #4. So với bản 31 ứng viên, 6 khóa cảnh báo mất (curb f14/16/17/19/20/23), 3 khóa mới (curb f4/15/18). Không phải 3 lỗi đã chữa theo phép trừ; ngưỡng máy không đổi.

7 biển báo và 3 lane đã tự rà ở vòng trước, 2 track không đổi. Toàn bộ 34 frame bó vỉa mới, gồm các cặp của 18 cảnh báo mới, đã được xem với overlay. Bó vỉa dịch theo cảnh nền khi camera tiến và quay; đoạn còn thấy rút ngắn ở mép phải f30–33. Không xác nhận nhảy ID hoặc giật vô cớ trong các cặp này. Hình học vẫn là bản tự kiểm tra, chưa được người khác xác nhận hoặc đo với gold. Không sửa ngưỡng để ép 28 về 0.

| Track | Frame được máy chỉ ra | Số ứng viên | Tự kiểm tra |
|---|---|---:|---|
| #0 traffic_sign | 41,42,43,44,45,46,47 | 7 | Cùng biển, chuyển động camera; track không đổi |
| #2 lane | 1,2,3 | 3 | Chuyển động cùng cảnh nền; track không đổi |
| #4 road_curb | 1,2,3,4,15,18,21,22,24,25,26,27,28,29,30,31,32,33 | 18 | Đã xem bản mới ở các frame trước–sau; chuyển động/quay và rút ngắn khi ra khỏi ảnh |

Nhật ký 21 dòng cần sửa ở warning_audit_226_local4.md vẫn giữ làm lịch sử của bản cũ. Phần sửa tọa độ tương ứng đã thực hiện trong bản mới; không biến nhật ký cũ thành QC2 đạt.

# Rà 35 cảnh báo clip_357

Đã rà 35/35 cặp: 29 chuyển động/phối cảnh (11 ID + 18 polygon), 2 trạng thái đèn có nguyên nhân (sáng thật hoặc che khuất), 4 kết thúc track khi ra khỏi toàn khung. Không xác nhận lỗi theo 35 nội dung cảnh báo tại các cặp đã xem. Không sửa XML clip_357; máy vẫn báo 35 ứng viên. Xem warning_audit_357_local4.md cho từng dòng và giới hạn.

# Checklist hiện tại

- [x] Sửa bó vỉa ở 34 frame, bao gồm các đoạn liên quan 21 cảnh báo cũ.
- [x] Nạp CVAT, xuất lại, kiểm đủ 50 frame/6 track và 5 track không đổi.
- [x] Kiểm lại 28 ứng viên của clip_226 sau sửa.
- [x] Rà 35/35 ứng viên clip_357, ghi nhật ký từng dòng.
- [ ] Kiểm chéo độc lập nhãn và mặt/biển số.
- [ ] Guideline/CR/changelog: tạm dừng theo yêu cầu.
- [ ] Team-gold/IAA/QC2 toàn nhóm: chưa xác nhận hoàn tất.

Không git add/commit/push. Bản overlap v0 và Task 2 review giữ nguyên. Các kết luận ở đây là tự kiểm tra, không phải đồng thuận nhóm, Coach duyệt hoặc quyết định Release.
