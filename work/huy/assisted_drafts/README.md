> SNAPSHOT CŨ: bản nháp 9/2 track trước lần sửa tiếp. Bản hiện tại ở submission/cvat_export/v1 có 10/2 track; xem ANNOTATION_PROVENANCE.md và QC-AI. Không dùng snapshot này làm nguồn QC hiện tại.

# Bản nhãn hỗ trợ — chưa phải bản cuối

Hai XML được dựng từ video phục hồi đúng URL/mốc thời gian của metadata, nhập vào CVAT local rồi xuất CVAT for video 1.1, không kèm ảnh. Bí danh huy trong tên file chỉ phần việc bàn giao; người tạo bản nháp là trợ lý AI theo yêu cầu của Hiếu, không phải Huy gán độc lập.

| Clip | Task / job local | Frame | Track | check_tracks |
|---|---|---:|---:|---:|
| clip_164 | 51 / 50 | 50 | 9 | 43 ứng viên |
| clip_224 | 52 / 51 | 50 | 2 | 0 ứng viên |

Cả 2 XML qua kiểm định dạng. Có 0 cảnh báo không đồng nghĩa chất lượng đạt; ứng viên không tự động là lỗi QC. Đã xem ảnh tổng quan 50/50 frame mỗi clip và một số frame nguyên kích thước; chưa kiểm chéo độc lập hoặc xác nhận không còn nhãn sót.

## Thay đổi so với nhãn mồi

- clip_164: loại hộp cửa hàng, dựng lại đèn xanh ngang/dọc và biển thông tin; thêm 2 mặt sau biển, biển cấm đỗ, 2 bó vỉa và vạch vàng. Sửa 2 hộp mặt sau từng bám sai cây; sửa hộp cấm đỗ từng nhảy sang bảng cửa hàng. Còn cần kiểm hình học nội suy.
- clip_224: bỏ cả 4 hộp nhãn mồi vì bám đồ trang trí/các bảng trên xe; dựng 2 bó vỉa. Đã sửa bó vỉa phải từ mặt vỉa hè xuống chân giáp lòng đường.

## Ca còn phải kiểm

1. clip_164: biển thông tin vẫn còn một phần ở f13 nhưng track 2 đang outside tại f13; cần sửa vòng đời trước khi dùng làm bản cuối.
2. clip_164: f13 có cụm đèn nhìn bên hông với điểm đỏ; chưa có track riêng. Kiểm ngưỡng kích thước và các frame trước để thêm đúng vòng đời.
3. clip_164: kiểm các biển nhỏ ở giao lộ và đoạn rẽ, biên bó vỉa f29–41 và vạch vàng f40–49; không coi nội suy là bằng chứng chính xác ≤5 px.
4. clip_224: kiểm bó vỉa trái lúc xe buýt che ở f14–17; kiểm đoạn bó vỉa phải bị xe máy che f18–28.
5. Cả 2 video phục hồi chưa có xác nhận làm mờ riêng tư toàn bộ. Video/ảnh chỉ lưu local, không đính kèm Git.

Giữ các file này ở work/huy/assisted_drafts, chưa chuyển vào submission/cvat_export/v1 và chưa dùng tính QC cuối. Không sao chép thành các bản overlap của nhiều người để đo đồng thuận độc lập.
