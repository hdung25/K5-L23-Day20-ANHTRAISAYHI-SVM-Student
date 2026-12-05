# Chạy toàn bộ kiểm tra có thể áp dụng

Nguồn: repo tại HEAD khi chạy, không sửa XML/QC/guideline hoặc ghi đè báo cáo trong submission. Log đầy đủ và chỉ số tái sinh ở data/run_all (ignored). PASS là lệnh chạy thành công, không có nghĩa nhãn đạt chất lượng hoặc bài đã hoàn tất.

Tổng 26 lệnh: 26 PASS, 0 BLOCKED, 0 FAIL ngoài các chặn đã biết.

| Kiểm tra | Trạng thái | Exit | Đầu vào còn thiếu |
|---|---|---:|---|
| selftest | PASS | 0 | — |
| unit_tests | PASS | 0 | — |
| taxonomy | PASS | 0 | — |
| format_N99_clip_011_dung | PASS | 0 | — |
| tracks_N99_clip_011_dung | PASS | 0 | — |
| format_N99_clip_052_dung | PASS | 0 | — |
| tracks_N99_clip_052_dung | PASS | 0 | — |
| format_N99_clip_086_dung | PASS | 0 | — |
| tracks_N99_clip_086_dung | PASS | 0 | — |
| format_N99_clip_086_hieu | PASS | 0 | — |
| tracks_N99_clip_086_hieu | PASS | 0 | — |
| format_N99_clip_086_team-gold | PASS | 0 | — |
| tracks_N99_clip_086_team-gold | PASS | 0 | — |
| format_N99_clip_164_huy | PASS | 0 | — |
| tracks_N99_clip_164_huy | PASS | 0 | — |
| format_N99_clip_224_huy | PASS | 0 | — |
| tracks_N99_clip_224_huy | PASS | 0 | — |
| format_N99_clip_226_hieu | PASS | 0 | — |
| tracks_N99_clip_226_hieu | PASS | 0 | — |
| format_N99_clip_357_hieu | PASS | 0 | — |
| tracks_N99_clip_357_hieu | PASS | 0 | — |
| prelabel_acceptance | PASS | 0 | — |
| iaa_v0_partial_2way | PASS | 0 | — |
| iaa_full_2way_v0_v1 | PASS | 0 | — |
| gold_full | PASS | 0 | — |
| submission_verify | PASS | 0 | — |

## XML và cảnh báo

| XML v1 | Frame | Track | Ứng viên |
|---|---:|---:|---:|
| N99_clip_011_dung.xml | 50 | 2 | 17 |
| N99_clip_052_dung.xml | 50 | 3 | 6 |
| N99_clip_086_dung.xml | 50 | 3 | 1 |
| N99_clip_086_hieu.xml | 50 | 3 | 0 |
| N99_clip_086_team-gold.xml | 50 | 3 | 1 |
| N99_clip_164_huy.xml | 50 | 10 | 47 |
| N99_clip_224_huy.xml | 50 | 2 | 0 |
| N99_clip_226_hieu.xml | 50 | 6 | 28 |
| N99_clip_357_hieu.xml | 50 | 13 | 40 |

## Pre-label

Đã tái chạy acceptance trên snapshot model/review, ID 0–9. Hai file frozen và overlap v0 Hiếu giữ nguyên SHA-256. Kết quả chi tiết ở data/run_all/prelabel.md; không dùng XML v1 đã sửa về sau thay snapshot Task2.

## IAA

Bộ chính dung+hieu có đủ 2 vòng. V1 dung là bản AI hỗ trợ, cùng trợ lý đã xem/sửa Hieu; không coi kết quả số là IAA độc lập. Gold cũng là tham chiếu AI có nguồn chung, chưa được người khác phân xử.

## QC hiện tại

read_qc đối chiếu được 70 tọa độ/7 clip, 0 dòng sai cấu trúc, 0 pending. Hàm decide trả: Release — 0 lỗi nặng, lỗi chính 0,0% ≤ 5%, không còn ca mơ hồ chờ. Đó là lượt tự rà hình AI, 0 kiểm chéo người độc lập; 0 lỗi đang ghi không chứng minh chất lượng đạt.

## Hồ sơ còn chặn

Đủ tệp và bản xuất theo cấu trúc yêu cầu.

PASS chỉ xác nhận tính chạy được/đối chiếu định dạng. Bản làm thay và tham chiếu đều ghi AI-assisted/not-independent; không phải xác nhận người được nêu tên đã làm, Coach duyệt hoặc bài đạt 90% rubric. Đọc submission/ANNOTATION_PROVENANCE.md.
