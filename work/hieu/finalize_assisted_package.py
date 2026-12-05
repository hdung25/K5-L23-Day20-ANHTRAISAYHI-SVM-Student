"""Record the assistant's real image review and generate measured reports.

Never attributes this self-review to an independent human. All formal
independence/approval limitations stay explicit in provenance and the memo.
"""
from pathlib import Path
import csv,json,sys,hashlib,shutil,subprocess
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R));O=R/'data/group_completion'
from svmlab.gold_compare import qc_reference_exports,qc_clips_from_session,build_report
def run(args):subprocess.run([sys.executable,*map(str,args)],cwd=R,check=True)
def main():
 if json.loads((R/'submission/assisted_manifest.json').read_text(encoding='utf-8')).get('phase')=='local_cases_closed':
  raise SystemExit('Historical builder disabled: would reset 23 resolved cases.')
 refs=qc_reference_exports(R/'submission/cvat_export/v1','N99',qc_clips_from_session((R/'submission/session.md').read_text(encoding='utf-8-sig')))
 with (O/'qc_review70.csv').open(encoding='utf-8-sig',newline='') as f:d=csv.DictReader(f);cols=list(d.fieldnames);rows=list(d)
 assert len(rows)==70
 for row in rows:
  n=int(row['label_id'].replace('QC-AI',''));pending=row['label']=='road_curb' or n in [31,40,67,70]
  row['ambiguous_pending']='yes' if pending else 'no'
  row['rule_id']='R-TRK-02' if row['label']=='road_curb' or n==40 else 'R-TRK-04' if n==31 else 'R-TRK-01' if n in [67,70] else ''
  result='Chua thay loi ro trong mau hien thi; khong khang dinh sai so <=5px'
  if row['label']=='road_curb':result='Da xem mau; con mo ho chon mep tren/chan va doan che; CR-H02 chua duyet'
  elif n==31:result='Da xem mau; cum den nhin ben hong toi, chua chac bien hop/dat nguong; can doi chieu frame lan can'
  elif n==40:result='Da xem mau; vach vang bi xe che/mat son mo, can chot hinh hoc va co occluded'
  elif n in [67,70]:result='Da xem mau; diem cuoi lane gan/xuyen vung xe che, co occluded=0 can doi chieu'
  row['note']='AI IMAGE SELF-REVIEW, NOT INDEPENDENT HUMAN QC; '+result+'; raw XML SHA256='+hashlib.sha256(refs[row['clip']].read_bytes()).hexdigest()
 old=R/'submission/qc2_sheet.csv';backup=O/'official_qc20_before_ai_review.csv'
 if not backup.exists():shutil.copy2(old,backup)
 with old.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
 v0=[R/f'submission/cvat_export/v0/N99_clip_086_{w}.xml' for w in ['dung','hieu']];v1=[R/f'submission/cvat_export/v1/N99_clip_086_{w}.xml' for w in ['dung','hieu']]
 fresh=O/'iaa_current.md';run(['-m','svmlab.iaa_video',*v0,'--v1',*v1,'--out',fresh,'--json',O/'iaa_current.json'])
 text=fresh.read_text(encoding='utf-8');analysis='''
**Gioi han bat buoc:** v1 dung la ban AI ho tro, cung tro ly da xem/sua cac ban cua Hieu. Day KHONG phai hai luot v1 doc lap. Cac so duoc tinh that tu XML nhung khong chung minh CR cai thien dong thuan doc lap. Alpha CI rat hep chi mo ta mau/thuoc tinh hien co, khong khac phuc thien lech nay. Khong tu nhan diem rubric tu bang so.

1. clip_086 f0: v0 dung khong co lane, Hieu co 2 lane; 100 track-frame lane khong doi ung. Ban ho tro v1 dung ve lai 2 lane tu video, co bat co che o doan xe may phia truoc.
2. clip_086 f20/f35: cac hop v0 dung bam bang thong tin/cua hang va cum den trang tri. Ban ho tro bo 3 track cu, them bien cam do that group=prohibitory. Khong thay doi v0.
3. clip_086 f19-25: bien cam do bi che hoan toan 7 frame; v1 dung dung outside tai f19 va tro lai f26 cung ID. f49 bien lon nhanh khi xe tien gan; anh crop xac nhan cung bien, 1 canh bao jump khong tu dong thanh loi ID.

Quy uoc chinh thuc hien van la v0 (0 CR duyet). Ca che dai hon vi du trong guideline va hinh hoc suy luan con can nguoi khac xac nhan. Ban tham chieu AI tai task54 la tam thoi, dung trace lane trai cua Hieu, guide lane phai va hop bien tu luot ho tro; khong phai team-gold khach quan do Quan phan xu.
'''
 (R/'submission/iaa_report.md').write_text(text.rstrip()+'\n'+analysis,encoding='utf-8')
 gold=R/'submission/cvat_export/v1/N99_clip_086_team-gold.xml'
 md,sc,qc,d=build_report(str(gold),list(map(str,v1)),str(old),refs)
 (R/'submission/gold_report.md').write_text(md,encoding='utf-8')
 iaa=json.loads((O/'iaa_current.json').read_text());f0=iaa['v0']['pairs'][0]['micro_f1'];f1=iaa['v1']['pairs'][0]['micro_f1']
 memo=[
 'Nhóm: N99 (L2) · Guideline v1 giữ nguyên v0, 0 CR duyệt · Ngày: 2026-12-05',
 f'Mẫu: {qc.n_checked} nhãn/7 clip do AI tự rà hình; {qc.ambiguous_pending} ca mơ hồ, 0 kiểm chéo người độc lập; lỗi chính đã xác nhận {qc.major}, lỗi nặng {qc.severe}; không coi là tỷ lệ lỗi độc lập.',
 f'Đồng thuận kỹ thuật: F1 v0 {f0:.4f} → v1 {f1:.4f}; v1 dùng chung trợ lý nên không phải bằng chứng cải thiện độc lập; tham chiếu gold cũng có nguồn chung.',
 f'Quyết định: {d.label} — {d.reason}; chưa phê duyệt Release hoặc xác nhận đạt 90% rubric.',
 'Rủi ro: 1 bản v1 overlap làm thay, gold AI chưa được QA phân xử độc lập, 0 CR duyệt và riêng tư video phục hồi chưa có xác nhận độc lập.'
 ];(R/'submission/decision.md').write_text('\n'.join(memo)+'\n',encoding='utf-8')
 state={'n_checked_ai':qc.n_checked,'pending':qc.ambiguous_pending,'independent_human_qc':0,'decision':d.verdict,'v0_micro_f1':f0,'v1_micro_f1_descriptive_only':f1,'gold_scores_descriptive_only':sc}
 (O/'assisted_state.json').write_text(json.dumps(state,indent=2,ensure_ascii=False),encoding='utf-8');print(json.dumps({k:v for k,v in state.items() if k!='gold_scores_descriptive_only'},ensure_ascii=False))
if __name__=='__main__':main()
