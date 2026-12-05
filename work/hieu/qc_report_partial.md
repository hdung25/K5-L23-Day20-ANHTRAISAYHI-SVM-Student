# QC hiện tại: 20 tọa độ chờ kiểm độc lập sau sửa

Các kết quả 4 lỗi/7 chưa thấy lỗi/9 mơ hồ trước đây thuộc snapshot XML cũ. Sau sửa ID/hình học/lớp, đã rút kết quả cũ và lấy lại 10 tọa độ mỗi clip theo XML mới. Cả 20 dòng đều pending, chưa phải 20 nhãn đã đạt hoặc 20 kiểm chéo hoàn tất. Hàm script đếm 20 dòng hợp lệ về tọa độ, không xác minh người reviewer đã thao tác. Số lỗi ghi nhận hiện bằng 0 chỉ vì chưa có kết quả reviewer mới, không chứng minh không còn lỗi.

# So với team-gold và quyết định

## Phiếu QC 2

Mẫu kiểm: 20 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 0 (0,0%) · lỗi nhẹ: 0 · ca mơ hồ chờ duyệt: 20

**Quyết định: … Kiểm thêm** — lý do: mẫu mới 20 nhãn, cần ≥ 60.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_011 | 10 | 22 | Đã lấy mẫu |
| clip_052 | 10 | 53 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Tệp đầu vào (SHA-256)

- `N99_clip_011_dung.xml` · `ddc043fcc71a56e28bbbdbefd9740bf2fab6bd4b676887ca9766fb4ee4b2cd66`
- `N99_clip_052_dung.xml` · `3056f1b667c04ccb0bf27f058ba48ebbc8c2a5c2e09160195968ad5d7eb79ed4`
- `qc2_sheet.csv` · `a989196ade13ca5ff1449ba0939b6e1240acda452e908db2a23c08d9ecba6879`
