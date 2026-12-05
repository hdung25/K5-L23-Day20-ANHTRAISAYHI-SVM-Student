# So với team-gold và quyết định

Team-gold: `N99_clip_086_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| N99_clip_086_dung | 1,00 | 15,0 | 0 | 0,00 |
| N99_clip_086_hieu | 0,80 | 13,0 | 0 | 0,00 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| N99_clip_086_dung | lane | 100 | 0 | 0 | 1,00 |
| N99_clip_086_dung | traffic_sign | 43 | 0 | 0 | 1,00 |
| N99_clip_086_hieu | lane | 72 | 28 | 28 | 0,72 |
| N99_clip_086_hieu | traffic_sign | 43 | 0 | 0 | 1,00 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| N99_clip_086_dung | lane.style | 100 | 1,00 |
| N99_clip_086_dung | lane.color | 100 | 1,00 |
| N99_clip_086_dung | traffic_sign.group | 43 | — |
| N99_clip_086_hieu | lane.style | 72 | 1,00 |
| N99_clip_086_hieu | lane.color | 72 | 1,00 |
| N99_clip_086_hieu | traffic_sign.group | 43 | — |

## Phiếu QC 2

Mẫu kiểm: 70 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 0 (0,0%) · lỗi nhẹ: 0 · ca mơ hồ chờ duyệt: 0

**Quyết định: ✓ Release** — lý do: 0 lỗi nặng, lỗi chính 0,0% ≤ 5%, không còn ca mơ hồ chờ.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_086 | 10 | 143 | Đã lấy mẫu |
| clip_011 | 10 | 22 | Đã lấy mẫu |
| clip_052 | 10 | 53 | Đã lấy mẫu |
| clip_164 | 10 | 131 | Đã lấy mẫu |
| clip_224 | 10 | 66 | Đã lấy mẫu |
| clip_226 | 10 | 105 | Đã lấy mẫu |
| clip_357 | 10 | 234 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Tệp đầu vào (SHA-256)

- `N99_clip_011_dung.xml` · `ddc043fcc71a56e28bbbdbefd9740bf2fab6bd4b676887ca9766fb4ee4b2cd66`
- `N99_clip_052_dung.xml` · `3056f1b667c04ccb0bf27f058ba48ebbc8c2a5c2e09160195968ad5d7eb79ed4`
- `N99_clip_086_dung.xml` · `1b6215b5beb7512e2c516d7cf7abf021dd6ffb078cff09012bdb941bf08384b0`
- `N99_clip_086_hieu.xml` · `7921facbb1ab42012f1f1ed2283b0cc98958709a2c9ba336f36a88cfb052ac57`
- `N99_clip_086_team-gold.xml` · `15333a756afd2b33042e3ecccc243771ed91f5adecea75b10bf6d85986945857`
- `N99_clip_164_huy.xml` · `636617a5a25a1e02bfe0bfb2bf0edb46ac33c34d3123e889d160d83738e5ba82`
- `N99_clip_224_huy.xml` · `4438f1087969bcd9a0afdac46eb1d3414abdbdf237ca825daaa8a7e1e7b156b0`
- `N99_clip_226_hieu.xml` · `a2612bf0e7a165ffda226a26a1abb1cbc727c1ec9895f6535e1afd095abb47bb`
- `N99_clip_357_hieu.xml` · `3662ebec76a451a2107b09a32da5f5df805fda7d1bf0c9b6a6a6eed64cb28341`
- `qc2_sheet.csv` · `108c15af42be5e7a539e27ef1ed88ec0ec2b286ed91bf9587ebeb9fe83a3dacc`
