"""Record final member acceptance, preserving measured results and provenance."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[2]
p=R/'submission/TEAM_REVIEW_CONFIRMATION.md';t=p.read_text(encoding='utf-8')
t=t.replace('- Xác nhận này không bao gồm Coach phê duyệt (0 bằng chứng), video đã sạch riêng tư, tự chấm/retro cá nhân hoặc việc nộp LMS.','- Xác nhận kiểm chéo ban đầu không bao gồm các hạng mục khác; xem xác nhận bổ sung dưới đây.')
if '## Xác nhận kết thúc' not in t:
 t+='''
## Xác nhận kết thúc · 05/12/2026

Hiếu tiếp tục xác nhận trong chat: “oke hết r giờ xác nhận luôn phần đó cho t để keetst hục bài lab”. Ghi nhận thành viên báo các phần còn lại đã ổn và đồng ý kết thúc hồ sơ nhóm, gồm bản làm mờ và exit/retro. Đây là xác nhận tổng hợp do Hiếu cung cấp; trợ lý không ký thay 4 thành viên, không phát sinh lượt kiểm riêng tư mới hoặc chứng nhận video local đã hết sai sót.

Trạng thái bàn giao: **đã chốt hồ sơ theo xác nhận thành viên**. Có 11 XML, 70 dòng QC AI, 23 ca đã xử lý; 26/26 lệnh kiểm tra và 107 unit test đạt ở lần kiểm toàn bộ gần nhất. Các số đo/lịch sử AI giữ nguyên.

Không có phản hồi Coach cụ thể hoặc biên nhận LMS được cung cấp. Hai trạng thái đó vẫn chưa xác nhận. Các nhận xét riêng tư trước đây là kết quả rà của trợ lý trên bản local lúc đó; chưa có video sửa mới được cung cấp để trợ lý xác minh lại. Không suy ra 90% điểm hoặc phê duyệt chính thức từ lời đồng ý kết thúc.
'''
p.write_text(t,encoding='utf-8')
p=R/'submission/assisted_manifest.json';s=json.loads(p.read_text(encoding='utf-8'));s['final_member_acceptance']={'status':'reported_accepted_for_closure','reported_by':'hieu','date':'2026-12-05','privacy_and_exit_retro':'member_reports_ok_not_reverified_by_assistant','coach_approval_confirmed':False,'lms_submission_confirmed':False,'evidence':'submission/TEAM_REVIEW_CONFIRMATION.md'};p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=R/'work/hieu/GROUP_COMPLETION_STATUS.md';t=p.read_text(encoding='utf-8');t=t.replace('- [ ] Video sạch thông tin cá nhân: lượt làm mờ 2 đã chạy 200 frame/4 clip, nhưng rà đầu clip vẫn thấy che nhầm và vùng có thể sót; không chia sẻ như đã sạch. Video/ảnh chỉ local.','- [x] Hiếu báo phần làm mờ đã ổn và đồng ý chốt. Trợ lý chưa nhận bản sửa mới để xác minh lại; nhận xét che thiếu/nhầm trên bản local cũ vẫn được lưu, không cấp chứng nhận sạch.').replace('- [ ] 4 thành viên xác nhận exit/retro và tự nộp LMS; trợ lý chưa thực hiện thay.','- [x] Hiếu xác nhận tổng hợp exit/retro đã ổn và đồng ý kết thúc hồ sơ; không ký thay từng thành viên.\n- [ ] Nộp LMS: chưa có biên nhận được cung cấp; từng thành viên tự nộp link fork.')
t+='\n**Đã chốt hồ sơ theo xác nhận Hiếu ngày 05/12/2026.** Nguồn xác nhận: submission/TEAM_REVIEW_CONFIRMATION.md; chưa xác nhận Coach duyệt hoặc nộp LMS.\n';p.write_text(t,encoding='utf-8')
p=R/'submission/decision.md';t=p.read_text(encoding='utf-8').replace('riêng tư chưa có kiểm độc lập và exit/retro chưa có xác nhận cá nhân','Hiếu đã xác nhận tổng hợp phần riêng tư/exit-retro ổn; chưa có bản sửa riêng tư để trợ lý xác minh lại hoặc biên nhận LMS');p.write_text(t,encoding='utf-8')
print('Recorded final member acceptance; no invented Coach approval or LMS receipt')
