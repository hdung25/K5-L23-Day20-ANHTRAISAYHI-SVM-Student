# Kế hoạch triển khai Day 20 · Xưởng nhãn video Road/SVM (Đội hình 4 thành viên)

> **Điều chỉnh 05/12/2026:** bộ overlap chính dùng **dung + hieu (2 annotator)** theo phạm vi 2–3 của README/SUBMISSION, dựa trên 2 v0 đã có. Các phần bên dưới nói 3 annotator là kế hoạch ban đầu; không tạo v0 Huy sau trao đổi. Giữ đủ 6 clip riêng. Lệnh IAA/Gold khi hoàn tất dùng 2 bí danh ở cả v0/v1, chưa coi AI làm thay là đánh giá độc lập. Trạng thái mới nhất: work/hieu/GROUP_COMPLETION_STATUS.md.

> **Nhóm:** ANHTRAISAYHI · **Mã nhóm: `N99`** · **Level: L2** · **Phiên: `D20-AI20k` (`session_tag: b89154a4`)**
> **Thành viên (4 người):**
> 1. **Hà Huy Dũng** (`@hdung25`, bí danh XML: `dung`) — Guideline Owner + Data/Repo Lead + Annotator 1
> 2. **Triệu Hoàng Hiếu** (`@hieuwewe123`, bí danh XML: `hieu`) — Pre-label Lead + Annotator 2
> 3. **Dương Mạnh Huy** (`@MHuy21`, bí danh XML: `huy`) — Edge-case & CR Drafting Lead + Annotator 3
> 4. **Phạm Minh Quân** (`@phamminhquan1101`, bí danh XML: `quan`) — Dedicated Reviewer / QA Lead + Phân xử `team-gold`
>
> **Lưu ý bảo mật (BẮT BUỘC):** Repo này là **Public**. Không commit MSSV, email cá nhân, video clip (`data/clips/`), ảnh lộ mặt/biển số, file `.env` hay link nội bộ.

---

## 1. Lợi thế chất lượng của đội hình 4 người (Mục tiêu 100/100 điểm)

| Hạng mục Rubric | Yêu cầu tối thiểu | Mục tiêu nâng chất lượng của nhóm N99 (4 người) |
|---|---|---|
| **Guideline v0 → v1** (12đ) | v0 ≤ 1 trang, 4–5 lớp, có mã CR | Đã xuất `guideline_v0.pdf` đúng 1 trang (5 lớp phủ 100% 7/7 clip: `lane`, `road_curb`, `traffic_light`, `traffic_sign`, `road_arrow`). Quân test thực tế 3 frame ngay đầu giờ để vá lỗ hổng sớm. |
| **Đo đồng thuận IAA** (13đ) | 2–3 annotator trên overlap clip | **Đủ tối đa 3 annotator độc lập (`dung`, `hieu`, `huy`)** trên `clip_086` → 3 cặp so sánh, CI 95% của Krippendorff α chặt hơn, phát hiện bất đồng sâu hơn. |
| **Ca khó & CR** (15đ) | ≥ 5 ca khó, ≥ 3 CR (≥ 1 duyệt) | Huy chủ trì nâng lên **8–10 ca khó** có bằng chứng clip/frame & Triage A/B/C rõ; gửi **3–4 CR sắc bén có số liệu IAA v0** để đạt tỷ lệ Coach duyệt cao nhất. |
| **QA & Quyết định** (15đ) | ≥ 60 nhãn hợp lệ, đủ clip bắt buộc | Quân chủ trì nâng lên **70 nhãn (10 nhãn/clip × 7 clip, phủ đầu/giữa/cuối)**, **100% kiểm chéo độc lập** (không ai tự chấm clip mình), rà `check_tracks` 2 lượt để diệt sạch QCV-21..24 trước khi chốt. |
| **Kết quả nhãn** (25đ) | F1 ≥ 0,85 (15đ) + lỗi chính ≤ 5% (10đ) | Quân đứng ngoài vòng gán overlap nên phân xử **`team-gold` khách quan 100%** từ 3 bản v1; cả 3 annotator sửa kỹ v1 theo CR đã duyệt → kéo F1 trung bình tiến sát 0,85+ và lỗi chính ≤ 5%. |
| **Slide + Exit/Retro** (20đ) | 5 slide có số liệu + tự chấm & retro | Chia đều mỗi người phụ trách 1–2 slide (`Dũng 1–2`, `Hiếu 3`, `Huy 4`, `Quân 5`), Quân đối soát chéo mọi con số khớp 100% `iaa_report.md` & `gold_report.md` (0 lỗi thiếu số liệu). |

### 3 Quy tắc chống trừ điểm
1. **Không sửa guideline miệng:** Mọi thay đổi v0 → v1 phải qua CR đã được Coach duyệt (**−5 điểm** nếu bỏ qua).
2. **Mọi kết luận phải có số liệu thật:** Không dùng từ "khoảng/tương đối" (**−5 điểm** mỗi kết luận thiếu số, tối đa **−10 điểm**).
3. **Chỉ gán 5 lớp đã chọn (KHÔNG gán xe/người)** và **KHÔNG xem bài nhau trên `clip_086`** trước khi xuất xong v0 (và xuất xong bản độc lập v1 trước khi Quân phân xử `team-gold`).

---

## 2. Bảng phân clip & kiểm chéo chính thức nhóm `N99` (từ `submission/session.md`)

Mỗi annotator chỉ phải gán **1 overlap + 2 clip riêng** (nhẹ tải hơn 33% so với 2 người → thời gian chăm chút độ lệch polyline ≤ 5 px và thuộc tính cực chuẩn!).

| Vai trò | Clip | Ánh sáng / Đường | Yếu tố chính (`clip_metadata.csv`) | Annotator chính | Reviewer kiểm chéo (Task 6B · 10 nhãn/clip) |
|---|---|---|---|---|---|
| **Overlap** | **`clip_086`** | `night` · đô thị | `lane` (1 track gợi ý) | **Cả 3 độc lập:** `dung`, `hieu`, `huy` (v0 & v1) | **Quân** phân xử `N99_clip_086_team-gold.xml` + **10 nhãn QC2** |
| Riêng 1 | `clip_011` | `day` · đô thị | `road_arrow / traffic_light` (2 YOLOE) | **Dũng** (`N99_clip_011_dung.xml`) | **Quân** (10 nhãn QC2) |
| Riêng 2 | `clip_052` | `day` · đô thị | `traffic_light` (1 YOLOE) | **Dũng** (`N99_clip_052_dung.xml`) | **Quân** (10 nhãn QC2) |
| Riêng 3 | `clip_164` | `day` · đô thị | `traffic_sign` (1 YOLOE) | **Huy** (`N99_clip_164_huy.xml`) | **Quân** (10 nhãn QC2) |
| Riêng 4 | `clip_224` | `day` · đô thị | `road_curb` (1 track gợi ý) | **Huy** (`N99_clip_224_huy.xml`) | **Hiếu** (10 nhãn QC2) |
| Riêng 5 | `clip_226` | `day` · đô thị | `road_curb` (1 track gợi ý) | **Hiếu** (`N99_clip_226_hieu.xml`) | **Dũng** (10 nhãn QC2) |
| Riêng 6 | `clip_357` | `day` · cầu/lối lên cầu | `road_arrow / traffic_sign` (2 YOLOE — **Task 2 Pre-label**) | **Hiếu** (`N99_clip_357_hieu.xml`) | **Huy** (10 nhãn QC2) |
| Stretch *(tùy chọn)* | `clip_084`, `clip_158` | `night` · đô thị | `traffic_light / traffic_sign` | **Quân** soi thêm ca biên ban đêm (nếu dư thời gian) | Không đưa vào mẫu QC2 chấm điểm |

### Quy ước đặt tên file XML (BẮT BUỘC giữ nguyên bí danh v0 và v1)
- Pre-label (Task 2 · Hiếu): `submission/prelabel/N99_clip_357_model.xml` và `N99_clip_357_review.xml`
- Overlap v0 (3 file độc lập): `submission/cvat_export/v0/N99_clip_086_dung.xml`, `N99_clip_086_hieu.xml`, `N99_clip_086_huy.xml`
- Overlap v1 (3 file độc lập + 1 gold): `submission/cvat_export/v1/N99_clip_086_dung.xml`, `N99_clip_086_hieu.xml`, `N99_clip_086_huy.xml`, `N99_clip_086_team-gold.xml`
- 6 clip riêng trong `v1/`: `N99_clip_011_dung.xml`, `N99_clip_052_dung.xml`, `N99_clip_164_huy.xml`, `N99_clip_224_huy.xml`, `N99_clip_226_hieu.xml`, `N99_clip_357_hieu.xml`
- Luôn export định dạng **CVAT for video 1.1**, tắt **Save images**, đủ **50 frame/clip**, **Track mode**.

---

## 3. Cơ chế làm việc song song & đồng bộ liên tục (4 người · 0% merge conflict)

Mỗi thành viên **chỉ chỉnh trong thư mục `work/<ten>/` của riêng mình** và lưu XML mang đúng bí danh của mình. Lệnh `scripts/team_sync.py` tự động gộp vào `submission/` và đồng bộ Git không xung đột:

| Tệp / Thư mục | Dũng (`dung`) | Hiếu (`hieu`) | Huy (`huy`) | Quân (`quan`) | Gộp vào `submission/` |
|---|---|---|---|---|---|
| Tiến độ & bàn giao | `work/dung/status.md` | `work/hieu/status.md` | `work/huy/status.md` | `work/quan/status.md` | `team_sync.py status` |
| Edge cases (mục tiêu 8–10) | `work/dung/edge_cases_dung.csv` (`EC-D..`) | `work/hieu/edge_cases_hieu.csv` (`EC-H..`) | `work/huy/edge_cases_huy.csv` (`EC-Y..`, chủ trì) | `work/quan/edge_cases_quan.csv` (`EC-Q..`) | `submission/edge_cases.csv` |
| Phiếu QC 2 (mục tiêu 70) | `work/dung/qc2_dung.csv` (10 nhãn `clip_226`, `QC-D..`) | `work/hieu/qc2_hieu.csv` (10 nhãn `clip_224`, `QC-H..`) | `work/huy/qc2_huy.csv` (10 nhãn `clip_357`, `QC-Y..`) | `work/quan/qc2_quan.csv` (40 nhãn `team-gold` + 3 clip, `QC-Q..`) | `submission/qc2_sheet.csv` |
| Exit ticket & Retro | `work/dung/exit_dung.md` | `work/hieu/exit_hieu.md` | `work/huy/exit_huy.md` | `work/quan/exit_quan.md` (+ Retro nhóm) | `submission/exit_ticket_retro.md` |
| Nháp Slide (5 slide) | `work/dung/slides_1_2.md` | `work/hieu/slide_3.md` | `work/huy/slide_4.md` | `work/quan/slide_5.md` | `submission/present.pdf` |
| XML CVAT | `*_dung.xml` | `prelabel/*.xml`, `*_hieu.xml` | `*_huy.xml` | `*_team-gold.xml` | `submission/cvat_export/` |

### Lệnh đồng bộ 1 dòng cho cả 4 thành viên (chạy mỗi 15–20 phút hoặc sau mỗi Task)

```powershell
# 0. Kiểm tra môi trường (lần đầu mới clone):
py check_setup.py
py scripts/selftest.py

# 1. Xem bảng tiến độ chung của cả 4 người & tệp còn thiếu:
py scripts/team_sync.py status

# 2. Đồng bộ bài của mình lên GitHub (thay <who> bằng dung | hieu | huy | quan):
py scripts/team_sync.py sync --who <who> --merge -m "xong Task X ..."

# 3. Dũng/Quân chạy báo cáo tự động từ XML thật (tự nhận đủ 3 annotator dung + hieu + huy):
py scripts/team_sync.py run-reports --v0-only   # Task 4: check_tracks v0 + iaa_v0.md
py scripts/team_sync.py run-reports             # Task 6: scrub + check_tracks + iaa_report.md + gold_report.md

# 3B. Trợ lý kiểm XML nhanh & gợi ý tọa độ lấy mẫu phân tầng QC 2 (đầu/giữa/cuối clip):
py scripts/qa_helper.py check-xml submission/cvat_export
py scripts/qa_helper.py sample-qc --xml submission/cvat_export/v1/N99_clip_011_dung.xml --n 10 --prefix QC-Q --append-to work/quan/qc2_quan.csv

# 3C. Dựng submission/present.pdf (5 slide 16:9 tự kiểm tra đủ 5 trang & không còn placeholder):
py scripts/render_docs.py present

# 4. Kiểm tra toàn bộ hồ sơ trước khi nộp:
py scripts/team_sync.py verify --code D20-AI20k
```

---

## 4. Kế hoạch thực chiến song song theo từng Task (14:00–18:00)

### Task 1 · Guideline v0 & Gán thử (Đã xong v0.pdf — Đang kiểm thử)
- **Dũng:** Đã chốt 5 lớp và xuất `submission/guideline_v0.pdf` (1 trang).
- **Quân (làm ngay):** Mở `clip_086` gán thử 3 frame kiểm chứng `guideline_v0.pdf`, ghi ≥ 3 ca biên ban đầu vào `work/quan/edge_cases_quan.csv` (`EC-Q01..03`), đồng thời kiểm tra cột `weather` và chất lượng che mờ khuôn mặt/biển số cho 7 clip trong `submission/clip_metadata.csv`.
- **Hiếu & Huy:** Đọc kỹ `submission/guideline_v0.pdf`, dán `cvat/labels.json` vào CVAT Project (bật F2 → Always show object details).

### Task 2 · Review Pre-label (20′) — Song song với chuẩn bị Task 3
- **Hiếu (chủ trì):** Review tối đa 10 track trên `clip_357` (2 track YOLOE-26s-seg, hoặc clip riêng có XML pre-label Coach cấp). Lưu bản gốc & bản sửa vào `submission/prelabel/N99_clip_357_model.xml` và `N99_clip_357_review.xml`, ghi `--reviewed-ids` và 1–3 ví dụ `missed` vào `work/hieu/status.md` rồi `sync --who hieu`.
- **Dũng:** Ngay khi Hiếu push 2 XML pre-label, chạy `svmlab.prelabel_acceptance` xuất `submission/prelabel_report.md` và bổ sung giải thích 3 ví dụ `missed`.
- **Huy & Quân (song song):** Huy mở xem trước đặc điểm `clip_164` & `clip_224` ghi nhận ca khó tiềm năng; Quân kiểm tra `check_tracks` thử trên XML mẫu để sẵn sàng soát lỗi.

### Task 3 · Round 1 — Gán độc lập (35′)
- **NGUYÊN TẮC VÀNG:** `dung`, `hieu`, `huy` **KHÔNG trao đổi, KHÔNG xem bài nhau** trên `clip_086` cho đến khi cả 3 xuất xong `v0/`!
- **Dũng:** Gán độc lập `clip_086` → `v0/N99_clip_086_dung.xml` → `sync --who dung` → bắt đầu gán `clip_011`, `clip_052`.
- **Hiếu:** Gán độc lập `clip_086` → `v0/N99_clip_086_hieu.xml` → `sync --who hieu` → bắt đầu gán `clip_226`, `clip_357`.
- **Huy:** Gán độc lập `clip_086` → `v0/N99_clip_086_huy.xml` → `sync --who huy` → bắt đầu gán `clip_164`, `clip_224`.
- **Quân (tăng chất lượng song song):** Ngay khi từng bạn đẩy bản `v0` lên, chạy `check_tracks` báo các lỗi kỹ thuật (QCV-21..24) trên clip riêng; kiểm tra thêm `clip_084`/`clip_158` (stretch) để gom thêm ca biên ban đêm nếu rảnh.

### Task 4 · Đo IAA v0 (3 annotator) & Tìm bất đồng (20′)
- **Dũng:** Chạy `py scripts/team_sync.py run-reports --v0-only` (tự động đo 3 cặp `dung↔hieu`, `dung↔huy`, `hieu↔huy` trên `clip_086`) → đẩy `work/iaa_v0.md`.
- **Cả 4 người cùng họp nhanh (10′):** Mở cùng frame trên 3 bản v0 trong CVAT tại các lớp có F1 thấp / kappa < 0,6 / α < 0,667 / ID switch hoặc flicker cao → chọn **3 ca bất đồng tiêu biểu nhất** (có clip, frame, track ID trong từng XML).

### Task 5 · Triage, Gửi ≥ 3–4 CR & Cập nhật Guideline v1 (20′)
- **Huy (chủ trì):** Phân loại Triage **(A)** một người sai / **(B)** quy tắc mơ hồ / **(C)** khung hình quá khó; gộp toàn nhóm đạt **8–10 ca** chuẩn trong `submission/edge_cases.csv`. Soạn thảo câu chữ sắc bén (có số liệu IAA v0) cho **3–4 CR** thuộc nhóm (B)/(C).
- **Dũng (chủ trì gửi & chốt v1):** Gửi ngay 3–4 CR lên form/kênh Coach duyệt sớm nhất có thể → cập nhật trạng thái thực tế vào `submission/cr_form.csv`. **Chỉ áp dụng CR đã duyệt** vào `submission/changelog.md` và xuất `submission/guideline_v1.pdf`.
- **Hiếu & Quân:** Rà lại quy tắc v1 để chuẩn bị gán vòng 2 và tiêu chuẩn phân xử `team-gold`.

### Task 6 · Round 2, Team-Gold, QA 70 nhãn & Quyết định (25′)
- **Nhịp 6A (Gán v1 độc lập & hoàn tất 6 clip riêng):**
  - `dung`, `hieu`, `huy` sửa `clip_086` theo Guideline v1 (**vẫn độc lập**, giữ nguyên bí danh) → xuất `v1/N99_clip_086_{dung,hieu,huy}.xml` + hoàn tất 2 clip riêng mỗi người → `sync`.
  - **Dũng** chạy `iaa_video` 2 vòng → `submission/iaa_report.md` và điền **Phân tích bất đồng** (tối đa 3 ca có clip/frame & cách xử lý).
- **Nhịp 6B (Phân xử `team-gold` & Kiểm chéo 70 nhãn QC2):**
  - **Quân:** Tạo task CVAT mới cho `clip_086`, đối chiếu cả **3 bản v1** theo Guideline v1 → xuất `v1/N99_clip_086_team-gold.xml`. Thực hiện QC2 **40 nhãn** (`team-gold`, `clip_011`, `clip_052`, `clip_164` — mỗi clip 10 nhãn trải đều đầu/giữa/cuối) vào `work/quan/qc2_quan.csv`.
  - **Song song đổi vai kiểm chéo 3 clip còn lại (mỗi người 10 nhãn):**
    - Dũng QC `clip_226` → `work/dung/qc2_dung.csv`
    - Hiếu QC `clip_224` → `work/hieu/qc2_hieu.csv`
    - Huy QC `clip_357` → `work/huy/qc2_huy.csv`
  - **Dũng:** Chạy `py scripts/team_sync.py merge` (đủ **70 nhãn ≥ 60**, 7/7 clip) → `py scripts/team_sync.py run-reports` (`scrub` + `check_tracks` + `iaa_report.md` + `gold_report.md`) → viết `submission/decision.md` khớp `gold_report.md` kèm số liệu thật.
  - *Mẹo tăng điểm (Rubric mục 5 — 25đ):* Nếu `gold_report.md` báo lỗi chính > 5% hoặc F1 thấp do lỗi kỹ thuật rõ (quên `outside=1`, nhầm nhóm biển), kịp sửa & chạy lại `run-reports` trước khi chốt nộp!

### Task 7 · Slide 5 trang & Exit ticket + Retro (10′ + 45′ present)
- **Chia song song 4 người viết nháp slide:**
  - Dũng: Slide 1 (Clip & Pre-label) + Slide 2 (Quy trình & Phân vai 4 người) → `work/dung/slides_1_2.md`, sau đó tổng hợp xuất `submission/present.pdf`.
  - Hiếu: Slide 3 (Đồng thuận v0 → v1 của 3 annotator) → `work/hieu/slide_3.md`.
  - Huy: Slide 4 (2 Edge cases + CR & kết quả duyệt) → `work/huy/slide_4.md`.
  - Quân: Slide 5 (Kết quả QA 70 nhãn, Quyết định & 1 bài học) → `work/quan/slide_5.md` + **đối soát chéo 100% số liệu trên cả 5 slide**.
- **Cả 4 người** điền phần tự chấm vào `work/<who>/exit_<who>.md` (Quân điền thêm Retro nhóm) → `team_sync.py merge` tạo `submission/exit_ticket_retro.md`.

### Bước cuối · Verify & Nộp bài (trước 23:59 ICT)
- **Dũng:** Chạy `py scripts/team_sync.py verify --code D20-AI20k` → xử lý mọi lỗi đến khi xanh 100% → push `main`.
- **Cả 4 thành viên (`@hdung25`, `@hieuwewe123`, `@MHuy21`, `@phamminhquan1101`):** Mở link fork Public ở tab ẩn danh kiểm tra → **mỗi người tự đăng nhập LMS và nộp cùng link fork của nhóm**.
