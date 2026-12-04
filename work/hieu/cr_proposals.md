# Đề xuất CR của Hiếu để nhóm phân xử

3 bản nháp dựa trên clip riêng và ca của Hiếu. Trạng thái cả 3: **proposed / chưa có xác nhận nhóm**. Không thay thế CR-N99-01..03 do Huy chủ trì; Huy có thể gộp vào phiếu chung. Không ghi Coach đã duyệt.

| Nháp | Rule ID giữ nguyên | Bằng chứng | Đề xuất làm rõ | Điều kiện kiểm |
|---|---|---|---|---|
| CR-H01 | R-TRK-04 | clip_357 f14–24: track road_arrow từ model là đoạn vạch đứt, không có đầu tên | Chỉ tạo road_arrow khi nhận ra đầu tên; đoạn sơn thuộc đường phân làn được gán lane, tránh gán trùng | Đối chiếu tối thiểu 3 frame của cùng đoạn sơn; chưa có số liệu IAA chứng minh tác động |
| CR-H02 | R-TRK-02 | clip_226 f13–34: dải trắng sát bó vỉa cong; 22 cảnh báo hình học trong tập nguồn | Đề xuất chọn chân bó vỉa giáp lòng đường; không coi sơn trên bó vỉa là lane nếu không có vệt sơn riêng trên mặt đường. Đặt keyframe theo biên quan sát, occluded/outside theo bằng chứng | Chốt chân hay mép trên và xem lại lane cạnh bó vỉa. Kiểm f13/20/25/30/34; chưa công bố sai số ≤5 px hoặc 22 cảnh báo đều sai |
| CR-H03 | R-TRK-03 | clip_357 f27–28: 2 biển cảnh báo rời khung nhanh khi xe tiến gần | Cảnh báo jump/lifecycle phải kiểm với video: chuyển động camera thật không tự động đồng nghĩa ID switch; outside đúng frame đầu không còn thấy biển | So liên tiếp f26/27/28, giữ nguyên ngưỡng của script; không đổi ngưỡng để né cảnh báo |

Khi nhóm chốt, người chủ trì cập nhật cùng Rule ID ở phiếu CR, guideline v1, changelog và các ca liên quan. Cột xác nhận phải ghi đúng người/nhóm thực sự phân xử.
