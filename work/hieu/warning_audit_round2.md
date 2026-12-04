# Nhật ký tự review 66 cảnh báo ban đầu

Nguồn cố định: commit `e52fb77`, 44 ứng viên clip_226 + 22 ứng viên clip_357. Đây là tự review có AI hỗ trợ, không phải QC2 độc lập hay số lỗi đã xác nhận của nhóm.

Ảnh đối chiếu local ở `data/qa_round2/`: 7 contact sheet gốc và các crop chi tiết. Không commit ảnh/video. Mọi kết luận áp dụng cho cặp clip/track/frame của bản nguồn; CVAT có thể đánh lại ID khi xuất.

| Kết quả tự review | Số dòng |
|---|---:|
| motion_observed | 16 |
| revised_draft | 28 |
| pending_convention | 22 |

**Không cộng các dòng revised_draft vào số nhãn QC đạt.** 22 dòng pending_convention giữ mở; bản sửa mới phải chạy check_tracks lại và các cảnh báo mới không nằm trong tập 66 cũ.

| STT | Clip | Mã | Track nguồn | Frame | Trạng thái | Rule ID | Bằng chứng / xử lý |
|---:|---|---|---:|---:|---|---|---|
| 1 | clip_226 | QCV-21 | 0 | 41 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 2 | clip_226 | QCV-21 | 0 | 42 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 3 | clip_226 | QCV-21 | 0 | 43 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 4 | clip_226 | QCV-21 | 0 | 44 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 5 | clip_226 | QCV-21 | 0 | 45 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 6 | clip_226 | QCV-21 | 0 | 46 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 7 | clip_226 | QCV-21 | 0 | 47 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 8 | clip_226 | QCV-23 | 2 | 1 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 9 | clip_226 | QCV-23 | 2 | 2 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 10 | clip_226 | QCV-23 | 2 | 3 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 11 | clip_226 | QCV-23 | 2 | 4 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 12 | clip_226 | QCV-23 | 2 | 5 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 13 | clip_226 | QCV-23 | 2 | 6 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 14 | clip_226 | QCV-23 | 2 | 7 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 15 | clip_226 | QCV-23 | 2 | 8 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 16 | clip_226 | QCV-23 | 2 | 9 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 17 | clip_226 | QCV-23 | 2 | 10 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 18 | clip_226 | QCV-23 | 2 | 21 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 19 | clip_226 | QCV-23 | 2 | 22 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 20 | clip_226 | QCV-23 | 2 | 23 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 21 | clip_226 | QCV-23 | 2 | 24 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 22 | clip_226 | QCV-23 | 2 | 25 | revised_draft | R-TRK-03 | Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR. |
| 23 | clip_226 | QCV-23 | 4 | 1 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 24 | clip_226 | QCV-23 | 4 | 2 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 25 | clip_226 | QCV-23 | 4 | 3 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 26 | clip_226 | QCV-23 | 4 | 4 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 27 | clip_226 | QCV-23 | 4 | 5 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 28 | clip_226 | QCV-23 | 4 | 6 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 29 | clip_226 | QCV-23 | 4 | 7 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 30 | clip_226 | QCV-23 | 4 | 8 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 31 | clip_226 | QCV-23 | 4 | 21 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 32 | clip_226 | QCV-23 | 4 | 22 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 33 | clip_226 | QCV-23 | 4 | 23 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 34 | clip_226 | QCV-23 | 4 | 24 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 35 | clip_226 | QCV-23 | 4 | 25 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 36 | clip_226 | QCV-23 | 4 | 26 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 37 | clip_226 | QCV-23 | 4 | 27 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 38 | clip_226 | QCV-23 | 4 | 28 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 39 | clip_226 | QCV-23 | 4 | 29 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 40 | clip_226 | QCV-23 | 4 | 30 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 41 | clip_226 | QCV-23 | 4 | 31 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 42 | clip_226 | QCV-23 | 4 | 32 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 43 | clip_226 | QCV-23 | 4 | 33 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 44 | clip_226 | QCV-23 | 4 | 34 | pending_convention | R-TRK-02 | Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt. |
| 45 | clip_357 | QCV-21 | 3 | 14 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 46 | clip_357 | QCV-21 | 7 | 24 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 47 | clip_357 | QCV-21 | 7 | 26 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 48 | clip_357 | QCV-21 | 7 | 27 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 49 | clip_357 | QCV-21 | 8 | 26 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 50 | clip_357 | QCV-21 | 8 | 27 | motion_observed | R-TRK-01 | Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng. |
| 51 | clip_357 | QCV-23 | 0 | 42 | revised_draft | R-TRK-02 | Sửa biên trái f30–49 theo vạch trắng quan sát được; còn cần soi đoạn nối f29–30 của bản mới. |
| 52 | clip_357 | QCV-23 | 4 | 1 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 53 | clip_357 | QCV-23 | 4 | 2 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 54 | clip_357 | QCV-23 | 4 | 3 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 55 | clip_357 | QCV-23 | 4 | 4 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 56 | clip_357 | QCV-23 | 4 | 5 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 57 | clip_357 | QCV-23 | 4 | 6 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 58 | clip_357 | QCV-23 | 4 | 7 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 59 | clip_357 | QCV-23 | 9 | 37 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 60 | clip_357 | QCV-23 | 9 | 38 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 61 | clip_357 | QCV-23 | 9 | 39 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 62 | clip_357 | QCV-23 | 9 | 40 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |
| 63 | clip_357 | QCV-23 | 10 | 40 | motion_observed | R-TRK-03 | Mũi tên thật phóng to/trôi nhanh giữa f39–40; đồng thời mở rộng vòng đời ở bản sửa. |
| 64 | clip_357 | QCV-24 | 7 | 27 | motion_observed | R-TRK-03 | Soi f26/27/28/29: hai biển còn ở f27 và thực sự ra khỏi ảnh ở f28. |
| 65 | clip_357 | QCV-24 | 8 | 27 | motion_observed | R-TRK-03 | Soi f26/27/28/29: hai biển còn ở f27 và thực sự ra khỏi ảnh ở f28. |
| 66 | clip_357 | QCV-24 | 10 | 39 | revised_draft | R-TRK-03 | Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt. |

## Dấu vết nguồn

- clip_226: SHA-256 `675a529f2a586fdd5b06e1d0455e8b6816fa2a80b8b8d6fbae998b11f2edd2ea`.
- clip_357: SHA-256 `e50fe8422e6bee54e00ebacdbbaa32d8c104014b1108b89b31f62f17d6c0b8cc`.
