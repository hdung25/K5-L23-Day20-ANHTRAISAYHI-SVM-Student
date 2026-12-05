"""Record a member's reported review; do not invent per-label human QC."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[2]
p=R/'submission/assisted_manifest.json';s=json.loads(p.read_text(encoding='utf-8'))
s['team_review_confirmation']={'status':'reported_completed_and_agreed','reported_by':'hieu','date':'2026-12-05','statement':'bọn t tự kiểm chéo và oke với nhau r','human_checked_count':None,'per_label_human_records_provided':False,'evidence':'submission/TEAM_REVIEW_CONFIRMATION.md'}
s['independent_human_qc']=None
s['validity']='AI-assisted exports and 70 AI self-review records; team subsequently reports cross-review and agreement; human sample count unreported; no Coach approval or rubric score claimed'
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=R/'work/hieu/GROUP_COMPLETION_STATUS.md';t=p.read_text(encoding='utf-8')
t=t.replace('- [ ] Kiểm chéo người độc lập: hiện 0. Bản v1/gold do cùng trợ lý hỗ trợ không chứng minh độc lập hoặc gold khách quan.','- [x] Theo Hiếu xác nhận ngày 05/12/2026: nhóm đã tự kiểm chéo và thống nhất. Chưa báo số mẫu/người kiểm cụ thể; không đổi 70 dòng QC-AI thành kiểm người. Nguồn nhãn AI và giới hạn IAA giữ nguyên. Xem submission/TEAM_REVIEW_CONFIRMATION.md.')
t=t.replace('## Chưa thể chứng nhận','## Xác nhận nhóm và các điều kiện còn lại')
p.write_text(t,encoding='utf-8')
notice='''> Cập nhật 05/12/2026: Hiếu báo nhóm đã tự kiểm chéo và thống nhất. Số mẫu/người kiểm chưa được cung cấp; 70 dòng QC-AI vẫn là tự rà AI. Đọc submission/TEAM_REVIEW_CONFIRMATION.md. Các câu “0 kiểm chéo” dưới đây mô tả hồ sơ trước xác nhận, không phải khẳng định nhóm chưa kiểm.\n\n'''
for name in ['submission/ANNOTATION_PROVENANCE.md','work/quan/AI_QC_HANDOFF.md','submission/exit_ticket_retro.md']:
 p=R/name;t=p.read_text(encoding='utf-8')
 if not t.startswith('> Cập nhật 05/12/2026: Hiếu báo'):p.write_text(notice+t,encoding='utf-8')
p=R/'submission/decision.md';t=p.read_text(encoding='utf-8').replace('0 kiểm chéo người độc lập','nhóm báo đã kiểm chéo và thống nhất, chưa báo số mẫu kiểm người').replace('gold AI chưa được người khác phân xử','chưa có biên bản phân xử riêng cho gold AI');p.write_text(t,encoding='utf-8')
print('Recorded member-reported team review; human count unknown; AI QC unchanged')
