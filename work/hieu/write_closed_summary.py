"""Publish the local-case closure without asserting formal independence."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[2]
s=json.loads((R/'submission/assisted_manifest.json').read_text(encoding='utf-8'))
assert s['phase']=='local_cases_closed' and s['pending']==0 and not s['formal_lab_release']
def write(p,t):(R/p).write_text(t.strip()+'\n',encoding='utf-8')
write('work/hieu/GROUP_COMPLETION_STATUS.md','''# Trạng thái nhóm · 05/12/2026

- [x] 11 XML: 2 v0 và 9 v1, 50 frame/file; 6 clip riêng, 2 overlap v1 và 1 tham chiếu AI.
- [x] Snapshot Task2 giữ nguyên: 1 accept, 1 edit, 8 delete, 4 missed trong 10 ID review.
- [x] Xử lý 23 ca mở bằng ảnh nguồn: 19 bó vỉa và 4 đèn/lane. Xuất lại 4 XML từ CVAT (164/224/226/357); 0 pending nội bộ trong 70 mẫu/7 clip.
- [x] QC-AI55 lấy lại f9/track3 clip_226 thay f18 vì đoạn bị che đã ngắt. Có bản ghi 23 quyết định và hash trước/sau: case_adjudications_23.csv.
- [x] 4 CR nội bộ: 2 áp dụng, 2 làm rõ; guideline v1 = 1 trang v0 + 1 phụ lục. 0 CR có Coach duyệt.
- [x] Báo cáo IAA/Gold từ XML thật; F1 v1 0,8042 chỉ mô tả bộ AI có nguồn chung.
- [x] Memo ✓ Release chỉ cho bộ QC tự rà AI: 70 mẫu, 0 pending; formal_lab_release = false.
- [x] Present 5 trang và exit/retro dựa trên số liệu, chưa thay xác nhận cá nhân.
- [x] Chạy lại ma trận kiểm tra; kết quả chính xác và cảnh báo máy ở RUN_ALL_RESULTS.md. PASS không chứng minh nhãn đúng.

## Chưa thể chứng nhận

- [ ] Kiểm chéo người độc lập: hiện 0. Bản v1/gold do cùng trợ lý hỗ trợ không chứng minh độc lập hoặc gold khách quan.
- [ ] Coach phê duyệt: hiện 0. Quyết định nội bộ do Hiếu ủy quyền, không thay bằng chứng Coach.
- [ ] Video sạch thông tin cá nhân: lượt làm mờ 2 đã chạy 200 frame/4 clip, nhưng rà đầu clip vẫn thấy che nhầm và vùng có thể sót; không chia sẻ như đã sạch. Video/ảnh chỉ local.
- [ ] 4 thành viên xác nhận exit/retro và tự nộp LMS; trợ lý chưa thực hiện thay.

Không tự xác nhận 90% điểm/rubric. Đọc submission/ANNOTATION_PROVENANCE.md cùng các báo cáo.
''')
p=R/'submission/ANNOTATION_PROVENANCE.md';t=p.read_text(encoding='utf-8')
a=t.index('- QC-AI01..70:');b=t.index('\n## Riêng tư',a)
t=t[:a]+'''- QC-AI01..70: 70 lượt tự rà hình/7 clip, 0 kiểm chéo người độc lập. Đã xử lý 23 ca mở theo ảnh nguồn và quyết định nội bộ; 0 pending trong phạm vi lượt tự rà này. Không suy ra tỷ lệ lỗi thực bằng 0.
- 19 ca bó vỉa chọn chân giáp lòng đường theo CR-H02; cắt đoạn trái clip_226 sau f9, sửa mép trái clip_224. Sửa hộp đèn nhìn bên hông và lane vàng clip_164; dựng lại lane giữa clip_357 từ vạch sơn nhìn thấy ở 50 frame. Xuất lại 4 task47/48/51/52 qua CVAT. QC-AI55 đổi f18 thành f9, có ghi tọa độ/hash trước sau trong work/hieu/case_adjudications_23.csv.
- 4 CR có 2 áp dụng và 2 làm rõ, do Hiếu ủy quyền trong chat ngày 05/12/2026; 0 Coach duyệt. Guideline v1 thêm 1 trang phụ lục nội bộ sau trang v0 giữ nguyên; changelog và CR ghi rõ nguồn quyết định. CR-H04 xử lý nhận lại ID biển sau 7 frame che khi có chứng cứ cùng vật thể.
- Quyết định hàm decide: ✓ Release chỉ đối với phiếu tự rà AI có 70 mẫu, 0 pending. formal_lab_release = false: chưa có kiểm chéo người độc lập, phân xử gold khách quan hoặc Coach phê duyệt. Không biến kết quả máy thành xác nhận đạt điều kiện chính thức.
'''+t[b:]
a=t.index('AI local đã chạy');b=t.index('\n## Đọc',a)
t=t[:a]+'''AI local đã chạy 2 lượt làm mờ cho 4 video phục hồi (200 frame/lượt). Lượt 2 tăng phát hiện bằng các ô ảnh gốc chồng nhau; rà contact sheet đầu 10 frame của mỗi clip thấy còn che nhầm (clip_224 có mảng lớn che cảnh) và chưa chứng nhận hết thông tin cá nhân. Không dùng các bản này thay video task cuối hoặc chia sẻ như đã sạch. Ba video Hiếu có bản xử lý local riêng, cũng chưa có kiểm riêng tư độc lập. Mọi video/ảnh chỉ local/ignored, không có trong Git.
'''+t[b:]
t=t.replace('không trình bày machine PASS thành Release.','không trình bày machine PASS hoặc Release nội bộ AI thành chứng nhận lab chính thức.')
p.write_text(t,encoding='utf-8')
write('work/quan/AI_QC_HANDOFF.md','''# Bàn giao QA có AI hỗ trợ

Phiếu chính 70 dòng QC-AI01..70, 10/clip; 23 ca mở đã xử lý nội bộ, còn 0 pending AI. work/hieu/case_adjudications_23.csv ghi từng quyết định, tọa độ trước/sau và hash. QC-AI55 đổi f18 sang f9/track3 clip_226 sau khi ngắt đoạn bị che.

Đây là 70 lượt tự rà AI, không phải Quân đã kiểm chéo. work/quan/qc2_quan.csv là snapshot cũ, không trộn đếm lại. Task: 011=49, 052=50, 086 tham chiếu AI=54, 164=51, 224=52, 226=47, 357=48.

Hàm decide trả Release cho phiếu AI; formal_lab_release=false. Vẫn cần người khác kiểm độc lập và phân xử task54 nếu muốn xác nhận chất lượng độc lập; 0 Coach duyệt. Không gán việc đã làm thay cho Quân.
''')
p=R/'TEAM.md';t=p.read_text(encoding='utf-8').replace('70 lượt AI tự rà, 23 pending, 0 kiểm chéo người độc lập','70 lượt AI tự rà, 23 ca đã xử lý và 0 pending nội bộ, 0 kiểm chéo người độc lập');p.write_text(t,encoding='utf-8')
p=R/'work/hieu/SYNC_2026-12-05.md';t=p.read_text(encoding='utf-8');i=t.index('\n---');t='''# Cập nhật mới nhất: chốt 23 ca nội bộ AI

11 XML, 70 mẫu/7 clip, 23 ca đã xử lý, 0 pending nội bộ, 0 kiểm chéo người độc lập. Xuất lại 4 XML; guideline 2 trang/4 CR nội bộ/0 Coach duyệt. Memo Release chỉ trong phạm vi tự rà AI; formal_lab_release=false. Kết quả kiểm tra tái lập: RUN_ALL_RESULTS.md. Checklist hiện hành: GROUP_COMPLETION_STATUS.md. Nhật ký dưới đây giữ nguyên trạng thái lịch sử.
'''+t[i:];p.write_text(t,encoding='utf-8')
p=R/'submission/exit_ticket_retro.md';t=p.read_text(encoding='utf-8')
t=t.replace('cần xác nhận cách xử lý che dài','đã chốt nội bộ qua CR-H04, 0 Coach duyệt')
t=t.replace('CR-H02 đề xuất; có 19 mẫu bó vỉa còn pending trong QC-AI','CR-H02 chọn chân giáp lòng đường; 19 mẫu bó vỉa đã xử lý nội bộ')
t=t.replace('endpoint lane gần/xuyên vùng xe che, occluded=0','lane giữa đã dựng lại theo vạch sơn nhìn thấy, cắt phần thiếu chứng cứ')
t=t.replace('⏸ Hold: 70 lượt tự rà hình/7 clip, 23 ca mơ hồ, 0 kiểm chéo người độc lập.','✓ Release chỉ cho QC tự rà AI: 70 mẫu/7 clip, đã xử lý 23 ca, 0 pending nội bộ, 0 kiểm chéo người độc lập; formal_lab_release=false.')
t=t.replace('23 ca pending, 0 CR duyệt và 0 kiểm chéo người độc lập','0 pending nội bộ sau xử lý 23 ca, 4 CR nội bộ nhưng 0 Coach duyệt và 0 kiểm chéo người độc lập')
t=t.replace('kiểm 23 ca và phân xử task54','kiểm độc lập 70 mẫu, nhất là 23 ca đã xử lý, và phân xử task54').replace('theo dõi 3 CR','theo dõi 4 CR nội bộ')
p.write_text(t,encoding='utf-8')
write('work/hieu/privacy_refined_status.md','''# Privacy local · lượt 2

Đã xử lý 200 frame/4 clip bằng YuNet + plate detector toàn khung và 3 ô 640×360 chồng nhau, truyền vùng tối đa 2 frame. Manifest local data/recovered_privacy_refined/manifest.json ghi 1206/931/1497/1089 lượt vùng được che theo clip 011/052/164/224 (có trùng vùng, không phải số người/biển số).

Đã rà 4 contact sheet đầu clip (40 frame thumbnail): còn che nhầm lớn ở clip_224, các vùng nhỏ vẫn chưa được kiểm sạch ở native resolution. Không chứng nhận sạch, không thay source CVAT, không đưa video/ảnh lên Git. 0 kiểm riêng tư độc lập. Lượt 2 là ứng viên thử nghiệm, không phải bản bàn giao sạch.
''')
print('Updated closure handoff; independent human QC=0; formal release=false')
