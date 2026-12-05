# Kiểm 20 mẫu của Quân từ nguồn khôi phục

> Snapshot TRƯỚC SỬA 011/052. Các kết quả 4 lỗi/7 chưa thấy lỗi/9 pending dưới đây không áp vào XML sau sửa. Hiện trạng mới nhất: REPAIR_STATUS_LATEST.md; phiếu hiện tại đã lấy lại 20 tọa độ và chờ reviewer độc lập.

Trợ lý hỗ trợ Hiếu nhận việc thay Quân ngày 2026-12-05. Đã xem 20/20 crop trên nguồn metadata, thêm f4–9 clip_011 và f10–18 clip_052. Tải đúng video ID và mốc cắt (2113s / 437s), chuẩn hóa 50 frame, 1280×720. Vị trí vật thể trong 20 crop khớp khu vực hộp XML. Không có hash video gán gốc của Dũng nên không khẳng định nguồn khôi phục giống từng pixel hoặc giống lớp làm mờ của Dũng.

Đã nạp nguyên XML vào CVAT local task49/job48 và task50/job49 để tiếp tục review. Video nguồn khôi phục chưa được làm mờ và chỉ giữ private local, không commit/chia sẻ. Chưa sửa 2 XML gốc của Dũng trong đợt này.

Kết quả: 4 mẫu có lỗi track xác nhận được, 7 mẫu chưa thấy lỗi rõ, 9 mẫu pending. Không báo tỷ lệ lỗi toàn nhóm từ mẫu chưa đầy đủ. Mọi dòng ghi đúng nguồn AI hỗ trợ, không ghi Quân đã kiểm. Không gộp tự động vào submission vì còn 9 pending và 20 dòng khác thiếu team-gold/clip_164.

| Mẫu | Kết luận | Mã | Quan sát |
|---|---|---|---|
| QC-Q11 | pending | — | Biển tên đường chữ trắng nền xanh, group=mandatory cần đổi/đối chiếu information; thiếu bảng mã QC thuộc tính Day11 |
| QC-Q12 | pending | — | Cùng biển tên đường như f4; group=mandatory cần rà information, không phải lỗi ID chỉ vì hộp đi nhanh |
| QC-Q13 | error | QCV-21 | Track0 từ bảng tối phía trên ở f6 chuyển xuống biển tên đường ở f7; đã xem f4–9 |
| QC-Q14 | error | QCV-21 | Track1 từ biển tên đường ở f6 chuyển sang biển tròn bên trái ở f7; đã xem f4–9 |
| QC-Q15 | pending | — | Hộp gần xe buýt tối, chưa chắc off hay unknown/nhầm vật thể; cần xác nhận thêm vùng đèn |
| QC-Q16 | pending | — | Hộp tối gần xe buýt, chưa đủ bằng chứng xác nhận off hoặc vòng đời ở frame lân cận |
| QC-Q17 | pending | — | Hộp cạnh xe buýt có che khuất; chưa kết luận khoảng thiếu f26 là lifecycle sai hay mất dấu thật |
| QC-Q18 | no_obvious_error | — | Hộp bám cụm đèn tối gần xe buýt, unknown phù hợp mức quan sát trong crop |
| QC-Q19 | no_obvious_error | — | Hộp còn theo cùng cụm đèn tối ở frame đã xem, chưa thấy lỗi rõ |
| QC-Q20 | no_obvious_error | — | Hộp còn theo cùng cụm đèn tối ở frame đã xem, chưa thấy lỗi rõ |
| QC-Q21 | no_obvious_error | — | Hộp bao cụm đèn hướng xe, bóng xanh quan sát được ở f10 |
| QC-Q22 | no_obvious_error | — | Cụm đèn xanh còn nhìn thấy và hộp bám ở f13 |
| QC-Q23 | error | QCV-24 | Đèn xanh vẫn quan sát được f14 và f16 nhưng track0 thiếu hai frame này, kẹp quanh f15; đã xem f10–18 |
| QC-Q24 | error | QCV-21 | Track0 ở f17 chuyển lên bảng phía trên, f18 chuyển lại cụm đèn xanh phía dưới; đã xem f16–18 |
| QC-Q25 | pending | — | Hộp traffic_light bám bảng chữ nhật phía trên cụm đèn; cần chốt có phải bộ đèn/countdown được gán không và mã QC lớp Day11 |
| QC-Q26 | pending | — | Hộp traffic_sign nằm trên chữ/logo tòa nhà; nghi quảng cáo, cần mã QC lớp Day11 và xác nhận trước khi chấm |
| QC-Q27 | pending | — | Hộp traffic_light bao mặt sau/bảng chữ nhật phía trên, không phải cụm bóng sáng phía dưới; cần quy ước phạm vi |
| QC-Q28 | pending | — | Cùng bảng chữ nhật phía trên như f29; cần quy ước phạm vi traffic_light, chưa tự gán lỗi đã duyệt |
| QC-Q29 | no_obvious_error | — | Hộp bám cụm đèn trước, bóng xanh nhìn rõ ở f37 |
| QC-Q30 | no_obvious_error | — | Cụm đèn phía xa tối/nhỏ, unknown giữ đúng mức quan sát trong crop |

Nguồn XML clip_011: `a91aa1dbaeb7c8667a399279bd5065d922c9e27d6cb3a110419e0bd926336b2f`.

Nguồn XML clip_052: `93f4c8adbaa0e8ba9f92815b712da2bef388eb6c553734db9527d730c15ff923`.
