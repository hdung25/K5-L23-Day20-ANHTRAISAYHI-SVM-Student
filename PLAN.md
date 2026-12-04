# Kế hoạch triển khai Day 20 · Xưởng nhãn video Road/SVM

> **Nhóm:** ANHTRAISAYHI · **Mã nhóm: `N99`** · **Level: L2** · **Phiên: `D20-AI20k` (`session_tag: b89154a4`)**
> **Thành viên:** **Hà Huy Dũng** (`@hdung25`, bí danh `dung`) & **Triệu Hoàng Hiếu** (`@hieuwewe123`, bí danh `hieu`)
> **Lưu ý bảo mật (BẮT BUỘC):** Repo này là **Public**. Không commit MSSV, email cá nhân, video clip (`data/clips/`), ảnh lộ mặt/biển số, file `.env` hay link nội bộ. Nếu lớp yêu cầu MSSV, nộp qua kênh riêng của lớp.

---

## 1. Tóm tắt mục tiêu & Rubric (100 điểm)

Xây dựng quy trình gán nhãn video Road v2.0 hoàn chỉnh (chỉ gán **4–5 lớp phần tử đường** cố định xuyên suốt 2 vòng; **tuyệt đối không gán xe/người**):
`Pre-label → Gán độc lập (v0) → Đo IAA v0 → Triage & CR → Guideline v1 → Gán độc lập (v1) & Team-Gold → QA (≥ 60 nhãn) → Quyết định (✓ Release / ⏸ Hold / ↻ Rework) → Slide & Exit ticket`.

| # | Tiêu chí | Yêu cầu cốt lõi để đạt tối đa | Điểm |
|---|---|---|---:|
| 1 | Guideline v0 → v1 | `guideline_v0.pdf` ≤ 1 trang, giải thích lý do chọn 4–5 lớp. `changelog.md` và `guideline_v1.pdf` chỉ áp dụng CR đã duyệt, có mã CR. | 12 |
| 2 | Đo đồng thuận (IAA) | `iaa_report.md` có đủ F1, độ lệch polyline, kappa, α (CI 95%), ID switch, flicker cho cả v0 và v1 trên cùng overlap clip + mục **Phân tích bất đồng** (tối đa 3 ca có clip/frame). | 13 |
| 3 | Ca khó & Đề xuất (CR) | `edge_cases.csv` ≥ 5 ca (nhóm) có bằng chứng clip/frame & Rule ID; ≥ 3 CR đúng mẫu, trong đó **≥ 1 CR được Coach duyệt**. | 15 |
| 4 | QA & Quyết định | `qc2_sheet.csv` ≥ 60 nhãn hợp lệ khớp XML v1, phủ đủ các clip bắt buộc có nhãn; dòng lỗi có mã QC, mức độ và Rule ID; `decision.md` khớp `gold_report.md`. | 15 |
| 5 | Kết quả nhãn | `gold_report.md` so từng bản độc lập v1 với `team-gold` trên overlap clip (F1: 0,50 → 0đ đến 0,85 → 15đ) + tỷ lệ lỗi chính QC ≤ 5% (10đ). | 25 |
| 6 | Slide trình bày | `submission/present.pdf` đúng khuôn 5 slide, có số liệu thật cụ thể. | 10 |
| 7 | Exit ticket + Retro | 3 câu tự chấm (7đ) + 3 câu retro (3đ) trong `exit_ticket_retro.md` hoặc form lớp. | 10 |

### 3 Quy tắc chống trừ điểm
1. **Không sửa guideline miệng:** Mọi thay đổi từ v0 → v1 phải đi qua form CR và được duyệt (**−5 điểm** nếu vi phạm).
2. **Mọi kết luận phải có số liệu thật:** Không dùng từ "khoảng/tương đối" (**−5 điểm** mỗi kết luận không số, tối đa **−10 điểm**).
3. **Không tạo task CVAT trước giờ G & không bịa số liệu:** `verify --after` kiểm tra mốc thời gian tạo task; mọi chỉ số phải chạy từ script `svmlab`.

---

## 2. Việc cần chuẩn bị & xác nhận trước giờ G

| Mục | Người phụ trách | Trạng thái | Ghi chú |
|---|---|---|---|
| Clone repo & chạy `check_setup.py` + `scripts/selftest.py` | Dũng & Hiếu | Dũng: Xong (`Selftest xanh`) / Hiếu: Cần chạy | Windows dùng `py` |
| Cấp quyền Collaborator (Write) cho Hiếu trên fork repo | Dũng | Cần làm | Settings → Collaborators |
| Điền GitHub username của Hiếu & Mã nhóm (`Nxx`) vào `TEAM.md` | Dũng & Hiếu | Level `L2` đã điền; chờ Mã nhóm & GitHub Hiếu | Chế độ **nhóm** (1 overlap + 6 clip riêng) |
| Tải pool clip vào `data/clips/` và `data/pool.txt` từ Coach | Dũng & Hiếu | Chờ Coach phát | Không commit `data/clips/` |
| Tạo Project CVAT & dán `cvat/labels.json` (Project → Labels → Raw) | Dũng | Chuẩn bị trước, **chưa tạo task clip** | Bật F2 → Workspace → Always show object details |
| Cấu hình Git email `noreply` cho repo | Dũng & Hiếu | Khuyến nghị | Theo `SUBMISSION.md` mục 4 |

---

## 3. Phân chia vai trò & quy ước làm việc (2 thành viên)

Do nhóm có 2 người, cả hai đều là **Annotator** để đảm bảo có đủ 2 bản độc lập trên overlap clip (điều kiện bắt buộc để đo IAA và chấm F1), đồng thời chia đôi 6 clip riêng (mỗi người 3 clip) và chia mảng quản lý tài liệu/QA:

| Thành viên | Bí danh XML | Vai Vòng 1 (Task 1–5) | Vai Vòng 2 (Task 6–7) |
|---|---|---|---|
| **Hà Huy Dũng** (`@hdung25`) | `dung` | **Guideline Owner + Data/Repo Lead + Annotator 1** (`clip_086`, `clip_011`, `clip_052`, `clip_164`) | **Annotator 1** (v1 `clip_086`) → **Reviewer chéo** `clip_224`, `clip_226`, `clip_357` (27 nhãn QC2) + **Chạy script & Tổng hợp nộp bài** |
| **Triệu Hoàng Hiếu** (`@hieuwewe123`) | `hieu` | **Pre-label Lead + Edge-case/QA Lead + Annotator 2** (`clip_086`, `clip_224`, `clip_226`, `clip_357`) | **Annotator 2** (v1 `clip_086`) → **Phân xử `team-gold`** + **Reviewer chéo** `clip_011`, `clip_052`, `clip_164` (36 nhãn QC2) |

### Bảng phân clip chính thức của nhóm `N99` (từ `submission/session.md`)

| Vai trò | Clip | Ánh sáng / Đường | Yếu tố chính (`clip_metadata.csv`) | Người gán chính | Người kiểm chéo (Task 6B) |
|---|---|---|---|---|---|
| **Overlap** | **`clip_086`** | `night` · đô thị | `lane` (1 track gợi ý) | **Cả Dũng & Hiếu** (độc lập v0 & v1) | **Hiếu** phân xử `team-gold` + 9 nhãn QC2 |
| Riêng 1 | `clip_011` | `day` · đô thị | `road_arrow / traffic_light` (2 YOLOE) | **Dũng** (`N99_clip_011_dung.xml`) | **Hiếu** (9 nhãn QC2) |
| Riêng 2 | `clip_052` | `day` · đô thị | `traffic_light` (1 YOLOE) | **Dũng** (`N99_clip_052_dung.xml`) | **Hiếu** (9 nhãn QC2) |
| Riêng 3 | `clip_164` | `day` · đô thị | `traffic_sign` (1 YOLOE) | **Dũng** (`N99_clip_164_dung.xml`) | **Hiếu** (9 nhãn QC2) |
| Riêng 4 | `clip_224` | `day` · đô thị | `road_curb` (1 track gợi ý) | **Hiếu** (`N99_clip_224_hieu.xml`) | **Dũng** (9 nhãn QC2) |
| Riêng 5 | `clip_226` | `day` · đô thị | `road_curb` (1 track gợi ý) | **Hiếu** (`N99_clip_226_hieu.xml`) | **Dũng** (9 nhãn QC2) |
| Riêng 6 | `clip_357` | `day` · cầu/lối lên cầu | `road_arrow / traffic_sign` (2 YOLOE — **gợi ý Task 2 Pre-label**) | **Hiếu** (`N99_clip_357_hieu.xml`) | **Dũng** (9 nhãn QC2) |
| Stretch *(tùy chọn)* | `clip_084`, `clip_158` | `night` · đô thị | `traffic_light / traffic_sign` | Không tính điểm | Không đưa vào mẫu QC2 |

### Quy ước đặt tên file XML (BẮT BUỘC giữ nguyên bí danh ở cả v0 và v1)
- Overlap clip v0: `submission/cvat_export/v0/N99_clip_086_dung.xml` và `N99_clip_086_hieu.xml`
- Overlap clip v1 (độc lập, xuất **trước** khi phân xử): `submission/cvat_export/v1/N99_clip_086_dung.xml` và `N99_clip_086_hieu.xml`
- Overlap clip `team-gold`: `submission/cvat_export/v1/N99_clip_086_team-gold.xml`
- 3 clip riêng của Dũng: `N99_clip_011_dung.xml`, `N99_clip_052_dung.xml`, `N99_clip_164_dung.xml` (trong `v1/`)
- 3 clip riêng của Hiếu: `N99_clip_224_hieu.xml`, `N99_clip_226_hieu.xml`, `N99_clip_357_hieu.xml` (trong `v1/`)
- Luôn export định dạng **CVAT for video 1.1**, tắt **Save images**, đủ **50 frame/clip**.

---

## 3B. Cơ chế làm việc song song & đồng bộ liên tục (0% merge conflict)

Để Dũng và Hiếu **làm cùng lúc và cập nhật liên tục mà không đè file nhau**, mọi file dùng chung đều được tách riêng theo chủ sở hữu trong `work/` và tự gộp sang `submission/` bằng `scripts/team_sync.py`:

| Thư mục / Tệp | Chỉ **Dũng** sửa | Chỉ **Hiếu** sửa | Gộp tự động sang `submission/` |
|---|---|---|---|
| Tiến độ & bàn giao | `work/dung/status.md` | `work/hieu/status.md` | Xem chung bằng `team_sync.py status` |
| Edge cases (≥ 5 ca) | `work/dung/edge_cases_dung.csv` (mã `EC-D01..`) | `work/hieu/edge_cases_hieu.csv` (mã `EC-H01..`) | `submission/edge_cases.csv` |
| Phiếu QC 2 (≥ 60 nhãn) | `work/dung/qc2_dung.csv` (27 nhãn, mã `QC-D01..`) | `work/hieu/qc2_hieu.csv` (36 nhãn, mã `QC-H01..`) | `submission/qc2_sheet.csv` |
| Exit ticket & Retro | `work/dung/exit_dung.md` | `work/hieu/exit_hieu.md` | `submission/exit_ticket_retro.md` |
| Nháp Guideline & Slide | `work/dung/guideline_v0.md`, `slides_1_3.md` | `work/hieu/slides_4_5.md` | Xuất PDF vào `submission/` |
| XML CVAT | `v0/*_dung.xml`, `v1/*_dung.xml` | `prelabel/*.xml`, `v0/*_hieu.xml`, `v1/*_hieu.xml`, `v1/*_team-gold.xml` | Đúng cấu trúc `submission/` |

### Quy trình đồng bộ mỗi 15–20 phút (hoặc sau mỗi Task)

```powershell
# Xem nhanh tiến độ của cả 2 người + clip được phân + tệp còn thiếu:
py scripts/team_sync.py status

# DŨNG đồng bộ lên GitHub (tự pull --rebase, gộp CSV nếu có --merge, chặn file cấm, commit & push):
py scripts/team_sync.py sync --who dung --merge -m "xong Task X ..."

# HIẾU đồng bộ lên GitHub (chỉ stage file thuộc quyền Hiếu → không bao giờ conflict với Dũng):
py scripts/team_sync.py sync --who hieu --merge -m "xong Task X ..."

# Chạy toàn bộ báo cáo từ XML thật (scrub + check_tracks + iaa_video + gold_compare):
py scripts/team_sync.py run-reports --v0-only   # dùng ở Task 4
py scripts/team_sync.py run-reports             # dùng ở Task 6 khi có v1 & team-gold

# Kiểm tra gói nộp cuối buổi:
py scripts/team_sync.py verify --code <MA_PHIEN>
```

---

## 4. Kế hoạch chi tiết theo từng Task (240 phút · 14:00–18:00)

### Bước 0 · Đầu buổi: Nhận mã phiên & Phân clip (~10′)
- **Dũng:** Chạy lệnh `svmlab.session assign` để sinh `submission/session.md`, commit & push lên GitHub để Hiếu kéo về biết chính xác danh sách:
  - 1 **Overlap clip** (cả 2 cùng gán độc lập).
  - 6 **Private clips**: Clip 1–3 giao **Dũng**, Clip 4–6 giao **Hiếu**.
- **Dũng:** Khởi tạo `submission/clip_metadata.csv` từ `templates/clip_metadata.csv` theo thông tin Coach cấp.

### Task 1 · Guideline v0 (20′)
- **Cả 2 cùng chốt (5′):** Xem nhanh overlap clip + clip riêng để chọn **4–5 lớp cốt lõi** xuất hiện rõ nhất (gợi ý phổ biến: `lane`, `road_curb` hoặc `stop_line`, `crosswalk`, `traffic_light`, `traffic_sign` — sẽ chốt theo nội dung clip thực tế).
- **Dũng:** Soạn `guideline_v0` (≤ 1 trang) đúng khuôn `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp|thuộc tính|hình học> phải <hành vi>, đạt <tiêu chí đo được>` cho đủ 5 nhóm quy tắc video (ID ổn định, khi bị che, kết thúc track, bắt đầu track mới, thuộc tính đổi theo thời gian) → xuất `submission/guideline_v0.pdf`.
- **Hiếu:** Gán thử 3 frame trên overlap clip để kiểm chứng guideline v0 và ghi ngay ≥ 3 dòng ca chưa rõ vào `submission/edge_cases.csv`.

### Task 2 · Review Pre-label (20′)
- **Hiếu (chủ trì):**
  1. Chọn 1 clip riêng đã được phân có file pre-label từ Coach, lưu XML gốc vào `submission/prelabel/<TEAM>_<CLIP>_model.xml`.
  2. Upload lên CVAT, review tối đa 10 track đầu theo thứ tự ID (accept / edit / delete) và thêm track `missed` nếu thấy thiếu.
  3. Export bản sửa sang `submission/prelabel/<TEAM>_<CLIP>_review.xml`, ghi lại danh sách `--reviewed-ids` từ XML gốc.
- **Dũng:** Chạy `svmlab.prelabel_acceptance` tạo `submission/prelabel_report.md`, cùng Hiếu chọn tối đa 3 ví dụ `missed` có clip/frame để giải thích vào báo cáo.

### Task 3 · Round 1 — Gán độc lập (35′)
- **Nguyên tắc vàng:** **KHÔNG trao đổi, KHÔNG xem bài nhau** trên overlap clip cho đến khi xuất xong v0.
- **Dũng:**
  1. Gán độc lập overlap clip (Track mode, đủ 50 frame) → export vào `submission/cvat_export/v0/<TEAM>_<OVERLAP>_dung.xml`.
  2. Chạy `svmlab.check_tracks` tự kiểm lỗi QCV-21..24.
  3. Bắt đầu gán 3 clip riêng (Clip 1–3).
- **Hiếu:**
  1. Gán độc lập overlap clip (Track mode, đủ 50 frame) → export vào `submission/cvat_export/v0/<TEAM>_<OVERLAP>_hieu.xml`.
  2. Chạy `svmlab.check_tracks` tự kiểm lỗi QCV-21..24.
  3. Bắt đầu gán 3 clip riêng (Clip 4–6).

### Task 4 · Đo IAA v0 & Tìm bất đồng (20′)
- **Dũng:** Chạy `svmlab.iaa_video` trên 2 file v0 của `dung` và `hieu` để xuất báo cáo IAA v0.
- **Cả 2 cùng soi CVAT:** Dựa vào bảng IAA v0 (lớp có F1 thấp, kappa < 0,6, α < 0,667, ID switch hoặc flicker cao), mở cùng frame trên 2 bản gán, chọn **3 ca bất đồng rõ nhất** (ghi rõ clip, frame, track ID trong XML, khác biệt của 2 người).

### Task 5 · Triage, Gửi CR & Cập nhật Guideline v1 (20′)
- **Hiếu (chủ trì `edge_cases.csv`):** Cùng Dũng phân loại Triage **(A)** một người sai / **(B)** quy tắc mơ hồ / **(C)** khung hình quá khó. Hoàn thiện `submission/edge_cases.csv` đạt **≥ 5 ca** có đầy đủ `clip, frame, description, choices, triage, rule_id, cr_id, status`.
- **Dũng (chủ trì CR & Guideline v1):**
  1. Lọc các ca loại **(B)/(C)**, lập **≥ 3 đề xuất (CR)** gửi sớm nhất có thể qua kênh/form Coach công bố để kịp nhận phản hồi duyệt (**mục tiêu: ≥ 1 CR được duyệt**).
  2. Lưu `submission/cr_form.csv` (hoặc `cr_ids.txt` theo yêu cầu Coach) với trạng thái thực tế (`đã duyệt` / `chờ duyệt` / `từ chối`).
  3. **Chỉ áp dụng CR đã duyệt** vào `submission/changelog.md` và xuất `submission/guideline_v1.pdf` (mỗi dòng changelog phải khớp mã CR và có số liệu từ IAA v0).

### Task 6 · Round 2, Đổi vai QA, Team-Gold & Quyết định (25′)
Chia làm 2 nhịp rõ ràng để không làm sai quy trình chấm điểm:

**Nhịp 6A — Hoàn tất bản độc lập v1 & clip riêng:**
- **Dũng:** Sửa overlap clip theo Guideline v1 (vẫn độc lập, giữ bí danh `dung`) → export `submission/cvat_export/v1/<TEAM>_<OVERLAP>_dung.xml`. Hoàn tất 3 clip riêng (Clip 1–3) → export vào `v1/`.
- **Hiếu:** Sửa overlap clip theo Guideline v1 (vẫn độc lập, giữ bí danh `hieu`) → export `submission/cvat_export/v1/<TEAM>_<OVERLAP>_hieu.xml`. Hoàn tất 3 clip riêng (Clip 4–6) → export vào `v1/`.
- **Dũng:** Chạy `svmlab.iaa_video` hai vòng (v0 + `--v1`) tạo `submission/iaa_report.md` và điền mục **Phân tích bất đồng**.

**Nhịp 6B — Đổi vai kiểm chéo, tạo `team-gold` & chấm QC2 (≥ 60 nhãn):**
- **Hiếu (Reviewer phân xử `team-gold` + kiểm chéo Clip 1–3 của Dũng):**
  1. Tạo **task mới** trên CVAT cho overlap clip, upload 1 bản v1 làm khởi đầu, đối chiếu cả 2 bản `dung` v1 & `hieu` v1 theo Guideline v1 → export `submission/cvat_export/v1/<TEAM>_<OVERLAP>_team-gold.xml`.
  2. Chạy `check_tracks` & lấy mẫu QC2 trên `team-gold` (9 nhãn) + 3 clip riêng của Dũng (9 nhãn/clip × 3 = 27 nhãn) → tổng **36 nhãn**.
- **Dũng (kiểm chéo Clip 4–6 của Hiếu + chạy `gold_compare` + viết `decision.md`):**
  1. Chạy `check_tracks` & lấy mẫu QC2 trên 3 clip riêng của Hiếu (9 nhãn/clip × 3 = 27 nhãn).
  2. Gộp vào `submission/qc2_sheet.csv` → tổng **63 nhãn (≥ 60)**, phủ đủ cả 7 clip bắt buộc (đầu/giữa/cuối clip), đảm bảo mọi dòng lỗi có `qc_code`, `severity`, `rule_id`.
  3. Chạy `svmlab.cvat_video scrub submission` để làm sạch metadata toàn bộ XML nộp bài.
  4. Chạy `svmlab.gold_compare` sinh `submission/gold_report.md`.
  5. Viết `submission/decision.md` (memo 5 dòng, đúng 1 kết luận `✓ Release` / `⏸ Hold` / `↻ Rework` khớp `gold_report.md` kèm đầy đủ số liệu).

### Task 7 · Slide trình bày & Exit ticket + Retro (10′ chuẩn bị + 45′ present)
- **Dũng:** Làm Slide 1 (Clip & Pre-label), Slide 2 (Quy trình & Phân vai 2 người), Slide 3 (IAA v0 → v1 có số liệu) + xuất `submission/present.pdf`.
- **Hiếu:** Làm Slide 4 (2 edge case + CR & kết quả duyệt), Slide 5 (Quyết định + 1 bài học) + rà soát số liệu khớp `gold_report.md`.
- **Cả 2:** Điền `submission/exit_ticket_retro.md` (hoặc form lớp theo hướng dẫn Coach).

### Bước cuối · Kiểm tra tự động & Nộp bài (trước 23:59 ICT)
- **Dũng:** Chạy `svmlab.session verify --submission`, sửa sạch mọi cảnh báo, kiểm tra `git diff --cached --name-only` (chỉ commit `TEAM.md` và `submission/`, không có video/ảnh nhạy cảm/MSSV), push lên `origin main`.
- **Cả 2:** Mở link fork ở tab ẩn danh kiểm tra hiển thị Public, sau đó **mỗi người tự nộp cùng link fork này lên LMS**.

---

## 5. Danh mục tệp nộp (`submission/`) & Người chịu trách nhiệm

| Tệp | Chủ sở hữu chính | Người rà soát |
|---|---|---|
| `TEAM.md` (gốc repo) | Dũng | Hiếu |
| `submission/session.md` | Dũng | Hiếu |
| `submission/guideline_v0.pdf` & `guideline_v1.pdf` | Dũng | Hiếu |
| `submission/changelog.md` | Dũng | Hiếu |
| `submission/prelabel/` & `submission/prelabel_report.md` | Hiếu | Dũng |
| `submission/cvat_export/v0/` (2 XML overlap) | Dũng (`dung`) & Hiếu (`hieu`) | Dũng |
| `submission/cvat_export/v1/` (2 XML overlap + `team-gold` + 6 clip riêng) | Dũng (overlap + 3 clip) & Hiếu (overlap + `team-gold` + 3 clip) | Đổi vai kiểm chéo |
| `submission/iaa_report.md` | Dũng | Hiếu |
| `submission/edge_cases.csv` | Hiếu | Dũng |
| `submission/cr_form.csv` (hoặc `cr_ids.txt`) | Dũng | Hiếu |
| `submission/qc2_sheet.csv` | Hiếu (36 nhãn) & Dũng (27 nhãn) | Cả 2 |
| `submission/gold_report.md` | Dũng | Hiếu |
| `submission/decision.md` | Dũng | Hiếu |
| `submission/clip_metadata.csv` | Dũng | Hiếu |
| `submission/present.pdf` | Dũng (Slide 1–3) & Hiếu (Slide 4–5) | Cả 2 |
| `submission/exit_ticket_retro.md` | Cả 2 (mỗi người tự chấm + chung retro) | Cả 2 |

---

## 6. Bộ lệnh PowerShell dùng nhanh trong buổi lab

*(Thay `N03`, `clip_07` bằng mã nhóm và mã clip thực tế trong `submission/session.md`)*

```powershell
# 1. Phân clip đầu buổi
$sessionCode = Read-Host 'Mã phiên'
py -m svmlab.session assign --team N03 --code $sessionCode --pool data/pool.txt --clips-dir data/clips --out submission/session.md

# 2. Task 2: Đánh giá Pre-label
py -m svmlab.prelabel_acceptance `
  --prelabel submission/prelabel/N03_clip_07_model.xml `
  --corrected submission/prelabel/N03_clip_07_review.xml `
  --model "Nguồn Coach cấp" `
  --reviewed-ids "0,1,2" `
  --out submission/prelabel_report.md

# 3. Task 3 & 6: Kiểm track từng file XML
py -m svmlab.check_tracks submission/cvat_export/v0/N03_clip_07_dung.xml

# 4. Task 4: Đo IAA vòng v0
py -m svmlab.iaa_video `
  submission/cvat_export/v0/N03_clip_07_dung.xml `
  submission/cvat_export/v0/N03_clip_07_hieu.xml `
  --out submission/iaa_v0.md

# 5. Task 6: Làm sạch metadata XML trước khi tổng hợp báo cáo cuối
py -m svmlab.cvat_video scrub submission

# 6. Task 6: Đo IAA hai vòng (v0 -> v1)
py -m svmlab.iaa_video `
  submission/cvat_export/v0/N03_clip_07_dung.xml `
  submission/cvat_export/v0/N03_clip_07_hieu.xml `
  --v1 submission/cvat_export/v1/N03_clip_07_dung.xml `
  submission/cvat_export/v1/N03_clip_07_hieu.xml `
  --out submission/iaa_report.md

# 7. Task 6: So team-gold & tính quyết định QC
py -m svmlab.gold_compare `
  --gold submission/cvat_export/v1/N03_clip_07_team-gold.xml `
  submission/cvat_export/v1/N03_clip_07_dung.xml `
  submission/cvat_export/v1/N03_clip_07_hieu.xml `
  --qc submission/qc2_sheet.csv `
  --qc-exports submission/cvat_export/v1 `
  --team N03 `
  --session-report submission/session.md `
  --out submission/gold_report.md

# 8. Bước cuối: Kiểm tra toàn bộ hồ sơ nộp bài
$sessionCode = Read-Host 'Mã phiên'
py -m svmlab.session verify --team N03 --code $sessionCode --pool data/pool.txt --submission submission
```
