# Nhóm Day 20 · ANHTRAISAYHI

- Level học: L2
- Hình thức: nhóm (4 thành viên)
- Mã nhóm hoặc mã cá nhân Coach cấp: `N99`
- Làm cá nhân: không áp dụng

## Điều chỉnh bộ overlap để hoàn thiện hồ sơ (05/12/2026)

README và SUBMISSION cho phép 2–3 annotator. Bộ đối chiếu chính từ đây dùng **2 bí danh dung và hieu** ở cả v0/v1, dựa trên 2 export v0 đã có; không dựng thêm lịch sử v0 của Huy sau trao đổi. Huy tiếp tục 2 clip riêng và ca biên/CR. Bảng dưới giữ kế hoạch phân công ban đầu, không phải xác nhận mọi thao tác đã hoàn tất. Hiện đã có v1 dung và tham chiếu task54 do AI hỗ trợ, chưa đáp ứng tính độc lập/QA phân xử của người khác. Phiếu có 70 lượt AI tự rà, 23 ca đã xử lý và 0 pending nội bộ, 0 kiểm chéo người độc lập. Đọc submission/ANNOTATION_PROVENANCE.md trước khi dùng các số IAA/Gold.

| Tài khoản GitHub | Vai vòng 1 → vòng 2 | Phần việc hoặc tệp phụ trách |
|---|---|---|
| `hdung25` (Hà Huy Dũng, bí danh XML: `dung`) | Guideline Owner + Data/Repo Lead + Annotator 1 → Annotator 1 (v1 `clip_086`) + Reviewer chéo `clip_226` + Tổng hợp nộp bài | `session.md`, `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`, gửi `cr_form.csv`, overlap `clip_086` (`dung`), 2 clip riêng (`clip_011`, `clip_052`), `iaa_report.md`, `gold_report.md`, `decision.md`, 10 nhãn QC2 (`clip_226`), Slide 1–2 & xuất `present.pdf` |
| `hieuwewe123` (Triệu Hoàng Hiếu, bí danh XML: `hieu`) | Pre-label Lead + Annotator 2 → Annotator 2 (v1 `clip_086`) + Reviewer chéo `clip_224` | `prelabel/` (2 XML trên `clip_357`) & `prelabel_report.md` (giải thích 3 ví dụ missed), overlap `clip_086` (`hieu`), 2 clip riêng (`clip_226`, `clip_357`), 10 nhãn QC2 (`clip_224`), Slide 3 (IAA v0 → v1) |
| `MHuy21` (Dương Mạnh Huy, bí danh XML: `huy`) | Edge-case & CR Drafting Lead + Annotator 3 → Annotator 3 (v1 `clip_086`) + Reviewer chéo `clip_357` | Chủ trì `edge_cases.csv` (mục tiêu 8–10 ca có clip/frame & Triage A/B/C), soạn câu chữ ≥ 3–4 CR có số liệu IAA v0, overlap `clip_086` (`huy`), 2 clip riêng (`clip_164`, `clip_224`), 10 nhãn QC2 (`clip_357`), Slide 4 (2 edge cases + CR) |
| `phamminhquan1101` (Phạm Minh Quân, bí danh XML: `quan`) | Dedicated Reviewer / QA Lead + Metadata/Stretch Check → Phân xử `team-gold` (`clip_086`) + Chủ trì Phiếu QC 2 (40/70 nhãn) | Gán thử 3 frame `clip_086` kiểm Guideline v0, rà `check_tracks` & `clip_metadata.csv`, tạo `N99_clip_086_team-gold.xml` độc lập từ 3 bản v1, chủ trì `qc2_sheet.csv` (40 nhãn: `team-gold` + `clip_011`, `clip_052`, `clip_164`), Slide 5 (Quyết định + bài học) & rà soát chéo toàn bộ số liệu |

Nếu lớp yêu cầu đối chiếu MSSV, nhóm gửi qua kênh riêng của lớp (không ghi vào repo public).
