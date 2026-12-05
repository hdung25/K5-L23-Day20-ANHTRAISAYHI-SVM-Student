# Trạng thái làm việc · Phạm Minh Quân (`quan` · `@phamminhquan1101`)

> **Vai trò (nhóm 4 người `N99` · `D20-AI20k`):** Dedicated Reviewer / QA Lead + Phân xử `team-gold` + Đối soát chất lượng
> **Điểm mạnh vai trò:** Không tham gia gán `clip_086` vòng 1 để đảm bảo phân xử **`team-gold` khách quan 100%** và nắm toàn bộ chuẩn QA (40/100 điểm của rubric!).

- [X] Accept invite Collaborator, clone/pull repo & chạy `py check_setup.py` + `py scripts/selftest.py`
- [X] Task 1 (Làm ngay): Đọc `submission/guideline_v0.pdf`, gán thử 3 frame trên `clip_086` để test độ rõ của quy tắc → ghi ≥ 3 ca biên đầu tiên vào `work/quan/edge_cases_quan.csv` (`EC-Q01..03`)
- [X] Task 2–3 (Tăng chất lượng song song):
  - Kiểm tra `submission/clip_metadata.csv` cho 7 clip bắt buộc (bổ sung cột `weather` thực tế khi xem video, xác nhận che mờ khuôn mặt/biển số)
  - Chạy `check_tracks` hỗ trợ soát lỗi QCV-21..24 cho 3 bạn khi họ đẩy bản nháp/v0
  - *(Tùy chọn nếu dư thời gian)* Soi 2 clip stretch đêm (`clip_084`, `clip_158`) để gom thêm ca biên ban đêm giúp CR sắc bén hơn (KHÔNG đưa vào mẫu QC2)
- [X] Task 4–5: Tham gia họp soi 3 ca bất đồng `clip_086`, góp ý tiêu chí đo được cho 3–4 CR của Huy/Dũng
- [ ] Task 6B (Trọng tâm — Phân xử `team-gold` & Chủ trì QC2):
  - Tạo **task CVAT mới** cho `clip_086`, đối chiếu cả **3 bản v1** (`dung`, `hieu`, `huy`) theo Guideline v1 → xuất `submission/cvat_export/v1/N99_clip_086_team-gold.xml`
  - Lấy mẫu QC2 **40 nhãn** vào `work/quan/qc2_quan.csv` (`QC-Q01..40`): `team-gold` `clip_086` (10 nhãn) + `clip_011` (10) + `clip_052` (10) + `clip_164` (10) — trải đều đầu/giữa/cuối clip
  - Cùng Dũng kiểm tra tổng 70 nhãn hợp lệ, tỷ lệ lỗi chính ≤ 5% và quyết định trong `gold_report.md`
- [ ] Task 7: Nháp Slide 5 (`work/quan/slide_5.md` — Quyết định + bài học) + đối soát chéo 100% số liệu trên cả 5 slide + điền `work/quan/exit_quan.md` (gồm Retro nhóm)
- [ ] Nộp bài: Kiểm tra fork Public → tự nộp link fork trên LMS

Ghi chú bàn giao mới nhất:

- Sau lần sửa cuối 011/052: XML mới đủ 50 frame, 2/3 track tương ứng. Đã rút kết quả QC cũ và lấy lại 20 tọa độ mới, đều chờ reviewer độc lập; không ghi Quân đã xác nhận và không giữ 4 lỗi cũ trên nhãn mới. Xem work/hieu/REPAIR_STATUS_LATEST.md.

- Cập nhật local 2026-12-05 theo yêu cầu Hiếu nhờ trợ lý nhận việc: 20 mẫu 011/052 đã được xem từ video nguồn khôi phục và ghi đúng tên nguồn hỗ trợ; 4 lỗi track, 7 chưa thấy lỗi rõ, 9 pending. Không ghi Quân đã trực tiếp kiểm. 20 mẫu còn lại chờ team-gold/clip_164.
- QC từng phần chạy bằng hàm thật của gold_compare trả “Kiểm thêm”, n=20<60; chưa có gold F1. Chi tiết work/hieu/recovered_qc_review.md và qc_report_partial.md. Raw nguồn khôi phục chỉ private local.
- Slide5 và dữ kiện exit/retro đã có nháp hỗ trợ, Quân cần xác nhận phần trải nghiệm cá nhân. Team-gold và quyết định cuối chưa xong. Chưa commit/push đợt hỗ trợ này.

- (Mỗi khi xong 1 bước, chạy `py scripts/team_sync.py sync --who quan --merge -m "xong ..."` để tự động đồng bộ không conflict)
