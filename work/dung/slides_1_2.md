# Nháp Slide 1–2 (Phụ trách: Hà Huy Dũng · `@hdung25`)

## Slide 1 · Clip được phân & Đánh giá Pre-label
- Nhóm `N99` (ANHTRAISAYHI · L2 · 4 thành viên) · Phiên `b89154a4` (pool 30 clip): 1 overlap (`clip_086`, đêm) + 6 clip riêng (`clip_011`, `clip_052`, `clip_164`, `clip_224`, `clip_226`, `clip_357`)
- 5 lớp cốt lõi Road v2.0 (phủ 7/7 clip): `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`
- Kết quả `prelabel_report.md` trên clip_357: review ID 0–9 trong 12 track model. Accept 1/10 (10%), edit 1/10 (10%), delete 8/10 (80%), missed 4 track trong bản review.
- Ví dụ missed: 3 lane ở f0–49 và biển hạn chế 10 tấn ở f0–5 (track #7 trong XML review). Ba lane là các đường dựng lại sau khi bỏ track model sai, nên 4 missed không đồng nghĩa 4 vật thể mới hoàn toàn.
- Hiếu review có trợ lý AI hỗ trợ. XML model do nhóm bàn giao, mô tả YOLOE-26s-seg nhưng chưa có checkpoint/cấu hình chạy gốc để tái lập.

## Slide 2 · Quy trình & Phân vai 4 thành viên (đổi vai kiểm chéo Task 6)
- Vòng 1: 3 Annotator độc lập trên `clip_086` + chia đều 2 clip riêng/người (`Dũng`: Guideline/Repo + `clip_011/052`; `Hiếu`: Pre-label + `clip_226/357`; `Huy`: Edge-case/CR + `clip_164/224`) + `Quân` (Reviewer/QA độc lập, test guideline & rà `check_tracks`)
- Kế hoạch vòng 2: đủ 3 bản độc lập v1 clip_086 rồi reviewer phân xử team-gold. Mục tiêu QC2 là 70 nhãn (10 nhãn/clip × 7 clip), gồm 40 nhãn Quân và 10 nhãn mỗi người còn lại. Đây là kế hoạch, chưa phải kết quả kiểm xong.
- Hiện trạng Git 8fc94b0: overlap v0 có 2/3 bản, overlap v1 có 1/3 bản, chưa có team-gold. Khung QC của Quân có 40 dòng, 20 dòng đã có tọa độ nhưng còn chờ xác nhận video.
- Mỗi người lưu kết quả trong work theo bí danh. Khi nhờ trợ lý làm thay, ghi đúng nguồn hỗ trợ và không tính bản sao/nhãn cùng nguồn thành annotator độc lập.

## Nguồn và lưu ý khi tổng hợp

Các tỷ lệ ở Slide 1 dùng 10 track đã review làm mẫu số, không dùng 12 track model hoặc 8 track của export review. Nguồn: submission/prelabel_report.md, submission/session.md, PLAN.md và tên XML thực có trên Git. Nháp này do trợ lý cập nhật theo yêu cầu Hiếu, chưa phải phát biểu trải nghiệm cá nhân của Dũng. Chưa xuất present.pdf vì các slide IAA/QA thiếu số liệu cuối.
