# Chạy toàn bộ kiểm tra có thể áp dụng

Nguồn: repo tại HEAD khi chạy, không sửa XML/QC/guideline hoặc ghi đè báo cáo trong submission. Log đầy đủ và chỉ số tái sinh ở data/run_all (ignored). PASS là lệnh chạy thành công, không có nghĩa nhãn đạt chất lượng hoặc bài đã hoàn tất.

Tổng 18 lệnh: 15 PASS, 3 BLOCKED, 0 FAIL ngoài các chặn đã biết.

| Kiểm tra | Trạng thái | Exit | Đầu vào còn thiếu |
|---|---|---:|---|
| selftest | PASS | 0 | — |
| unit_tests | PASS | 0 | — |
| taxonomy | PASS | 0 | — |
| format_N99_clip_011_dung | PASS | 0 | — |
| tracks_N99_clip_011_dung | PASS | 0 | — |
| format_N99_clip_052_dung | PASS | 0 | — |
| tracks_N99_clip_052_dung | PASS | 0 | — |
| format_N99_clip_086_hieu | PASS | 0 | — |
| tracks_N99_clip_086_hieu | PASS | 0 | — |
| format_N99_clip_226_hieu | PASS | 0 | — |
| tracks_N99_clip_226_hieu | PASS | 0 | — |
| format_N99_clip_357_hieu | PASS | 0 | — |
| tracks_N99_clip_357_hieu | PASS | 0 | — |
| prelabel_acceptance | PASS | 0 | — |
| iaa_v0_partial_2way | PASS | 0 | — |
| iaa_full_3way_v0_v1 | BLOCKED | 2 | submission\cvat_export\v0\N99_clip_086_huy.xml, submission\cvat_export\v1\N99_clip_086_dung.xml, submission\cvat_export\v1\N99_clip_086_huy.xml |
| gold_full | BLOCKED | 2 | submission\cvat_export\v1\N99_clip_086_team-gold.xml, submission\cvat_export\v1\N99_clip_086_dung.xml, submission\cvat_export\v1\N99_clip_086_huy.xml, submission\cvat_export\v1\N99_clip_164_huy.xml, submission\cvat_export\v1\N99_clip_224_huy.xml |
| submission_verify | BLOCKED | 1 | — |

## XML và cảnh báo

| XML v1 | Frame | Track | Ứng viên |
|---|---:|---:|---:|
| N99_clip_011_dung.xml | 50 | 2 | 17 |
| N99_clip_052_dung.xml | 50 | 3 | 6 |
| N99_clip_086_hieu.xml | 50 | 3 | 0 |
| N99_clip_226_hieu.xml | 50 | 6 | 28 |
| N99_clip_357_hieu.xml | 50 | 13 | 35 |

## Pre-label

Đã tái chạy acceptance trên snapshot model/review, ID 0–9. Hai file frozen và overlap v0 Hiếu giữ nguyên SHA-256. Kết quả chi tiết ở data/run_all/prelabel.md; không dùng XML v1 đã sửa về sau thay snapshot Task2.

## IAA

Đã chạy IAA v0 hai người trên 2 export có thật, chỉ là kết quả từng phần. Lệnh đủ 3 người/v0–v1 bị chặn bởi XML còn thiếu; không chép số hai người vào báo cáo cuối ba người.

## QC hiện tại

read_qc đối chiếu được 20 tọa độ, 0 dòng sai cấu trúc, 20 pending. Hàm decide trả: Kiểm thêm — mẫu mới 20 nhãn, cần ≥ 60. Cả 20 chờ người khác kiểm bản sau sửa; 0 lỗi đang ghi không chứng minh chất lượng đạt.

## Hồ sơ còn chặn

- thiếu hoặc rỗng: iaa_report.md
- thiếu hoặc rỗng: gold_report.md
- thiếu hoặc rỗng: present.pdf
- v1/ cần 2–3 bản độc lập của overlap clip (clip_086)
- dùng cùng bí danh annotator cho overlap clip ở v0 và v1
- v1/ cần đúng một team-gold của overlap clip (clip_086)
- v1/ còn thiếu clip riêng: clip_164, clip_224

Không tự tạo bản overlap dưới tên Dũng/Huy, team-gold giả hoặc xác nhận reviewer/Coach. Kết quả độc lập và các clip/export còn thiếu phải được bổ sung thật rồi chạy lại cùng script.
