"""Close the 23 image-reviewed AI cases under the user's explicit authority.

This records LOCAL decisions, never Coach approval or independent human QC.
Requires the local before/after review artifacts; not an automatic QA judge.
"""
from pathlib import Path
import csv,json,hashlib,shutil,sys,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R));O=R/'data/close_cases'
from svmlab.gold_compare import qc_reference_exports,qc_clips_from_session,build_report
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:d=csv.DictReader(f);return list(d.fieldnames),list(d)
def write(p,fields,rows):
 with p.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def main():
 if json.loads((R/'submission/assisted_manifest.json').read_text(encoding='utf-8')).get('phase')=='local_cases_closed':
  raise SystemExit('Already recorded. Do not replay judgments or append duplicate analysis; inspect the case ledger.')
 assert (O/'paint_components.json').exists(),'Local visual review artifacts required'
 backup=O/'qc70_before_closure.csv'
 if not backup.exists():shutil.copy2(R/'submission/qc2_sheet.csv',backup)
 fields,rows=read(backup);assert len(rows)==70 and sum(r['ambiguous_pending']=='yes' for r in rows)==23
 refs=qc_reference_exports(R/'submission/cvat_export/v1','N99',qc_clips_from_session((R/'submission/session.md').read_text(encoding='utf-8-sig')))
 ledger=[]
 for row in rows:
  n=int(row['label_id'].replace('QC-AI',''));oldframe=row['frame'];pending=row['ambiguous_pending']=='yes'
  source=refs[row['clip']];sha=hashlib.sha256(source.read_bytes()).hexdigest();oldsha=row['note'].split('SHA256=')[-1]
  action='Retained after image self-review'
  if pending:
   if row['label']=='road_curb':action='Local CR-H02: foot convention A, visible geometry; no unsupported trace behind vehicles'
   if n in [41,43]:action='Corrected left curb clip_224 from native frame guides; local CR-H02 foot convention'
   elif n==55:row['frame']='9';action='Removed untraceable curb f10-18 (outside f10); resampled visible label f9, same track'
   elif n==31:action='Corrected side-light box at f0-13; two-head pedestrian layout, color unknown until visible red f13; AI interpretation'
   elif n==40:action='Corrected yellow lane to visible paint patch around (211,621) at f42; occluded=1, not shoe/wheel highlight'
   elif n in [67,70]:action='Rebuilt center lane on visible white-paint components over all 50 frames; trimmed unsupported extent instead of line through bike'
   ledger.append({'case_id':row['label_id'],'clip':row['clip'],'old_frame':oldframe,'new_frame':row['frame'],'track_id':row['track_id'],'rule_id':row['rule_id'],'cr_id':'CR-H02' if row['label']=='road_curb' else '', 'decision':'resolved_local_AI_user_authorized','action':action,'old_source_sha256':oldsha,'new_source_sha256':sha,'coach_approved':'no','independent_human_qc':'no'})
  row['ambiguous_pending']='no';row['note']='AI IMAGE SELF-REVIEW, NOT INDEPENDENT HUMAN QC; '+action+'; no independent <=5px accuracy measurement; raw XML SHA256='+sha
 write(R/'submission/qc2_sheet.csv',fields,rows)
 write(R/'work/hieu/case_adjudications_23.csv',list(ledger[0]),ledger)
 crp=R/'submission/cr_form.csv';crfields,crs=read(crp)
 for row in crs:
  row['status']='applied_local_user_authorized' if row['cr_id']=='CR-H02' else 'clarified_local_user_authorized'
  row['coach_note']='Hiếu yêu cầu trong chat: tự chốt nốt luôn đi (2026-12-05); trợ lý thực hiện quyết định nội bộ. KHÔNG phải Coach đã duyệt; 0 bằng chứng gửi/duyệt Coach.'
  row['impact']='Đã chốt nội bộ theo ảnh và xuất lại; không suy ra tác động IAA độc lập từ v1 dùng chung trợ lý'
 if not any(r['cr_id']=='CR-H04' for r in crs):
  crs.append(dict(zip(crfields,['CR-H04','N99','hieu (user-authorized AI assistance)','clip_086 f18/19-25/26; cùng biển cấm đỗ trước/sau che 7 frame','R-TRK-01','Bắt buộc giữ ID khi khuất tạm ≤5 frame','Chưa nêu quyết định với che 7 frame và cùng vật thể được xác định lại','Với che >5 frame chỉ nối lại ID khi chứng cứ hai đầu/khung cảnh xác định cùng vật thể, không có đối tượng cạnh tranh; không chắc thì không nối ID','Áp dụng nội bộ cho clip_086, không coi là đồng thuận độc lập','applied_local_user_authorized','Hiếu yêu cầu tự chốt trong chat 2026-12-05; AI thực hiện. KHÔNG có xác nhận Coach.'])))
 write(crp,crfields,crs)
 ep=R/'submission/edge_cases.csv';ef,ers=read(ep)
 for row in ers:
  row['status']='resolved_local_AI_not_coach_approved'
  if row['ec_id']=='EC-H04':row['cr_id']='CR-H04';row['choices']='Nối lại cùng ID theo chứng cứ trước/sau f18/f26; outside f19-25; CR-H04 áp dụng nội bộ'
  elif row['ec_id']=='EC-H06':row['choices']='Chọn phương án A: chân giáp lòng đường; chỉ giữ đoạn nhìn thấy hoặc suy ra đủ chắc; CR-H02 áp dụng nội bộ'
  elif row['ec_id']=='EC-Q02':row['choices']='Chốt yellow/single theo một nét sơn vàng quan sát trên video; không suy ra double từ phản sáng'
  elif row['ec_id']=='EC-Q03':row['choices']='Biển tại f49 thấy nền xanh/viền đỏ và vạch chéo: prohibitory, không phải mandatory; giữ box theo ảnh'
  elif row['ec_id']=='EC-Q01':row['choices']='Chỉ kéo đến vùng có chứng cứ sơn/biên; dùng occluded khi có che và suy ra chắc, không kéo theo phản quang tùy ý'
 write(ep,ef,ers)
 gold=R/'submission/cvat_export/v1/N99_clip_086_team-gold.xml';v1=[str(R/f'submission/cvat_export/v1/N99_clip_086_{w}.xml') for w in ['dung','hieu']]
 md,sc,qc,d=build_report(str(gold),v1,str(R/'submission/qc2_sheet.csv'),refs);assert not qc.unknown_severity and qc.n_checked==70 and qc.ambiguous_pending==0
 (R/'submission/gold_report.md').write_text(md,encoding='utf-8')
 memo=[
 'Nhóm: N99 (L2) · Guideline v1 chốt nội bộ theo CR, 0 CR có xác nhận Coach · Ngày: 2026-12-05',
 f'Mẫu: 70 nhãn/7 clip tự rà bằng AI; 23 ca đã xử lý, {qc.ambiguous_pending} mơ hồ trong phạm vi quyết định nội bộ; 0 kiểm chéo người độc lập; không coi 0 lỗi có mã là chứng nhận không còn lỗi.',
 'Đồng thuận kỹ thuật: F1 v0 0.0000 → v1 0.8042; v1/gold dùng nguồn trợ lý chung, không phải bằng chứng đồng thuận hoặc điểm rubric độc lập.',
 f'Quyết định: {d.label} — CHỈ là kết quả bộ QC tự rà AI ({d.reason}); KHÔNG phải chứng nhận đạt điều kiện độc lập/điểm của lab.',
 'Rủi ro còn lại: gold AI chưa được người khác phân xử, 0 CR được Coach duyệt, riêng tư chưa có kiểm độc lập và exit/retro chưa có xác nhận cá nhân.'
 ];(R/'submission/decision.md').write_text('\n'.join(memo)+'\n',encoding='utf-8')
 p=R/'submission/iaa_report.md';t=p.read_text(encoding='utf-8');t=t.replace('Quy uoc chinh thuc hien van la v0 (0 CR duyet).','Quy uoc v1 hien da duoc chot NOI BO theo yeu cau Hieu, CR-H02/04; 0 CR duoc Coach duyet.');t+='\n\nĐợt chốt nội bộ: 23 ca QC đã xử lý theo case_adjudications_23.csv, CR-H02/04 áp dụng nội bộ; CR-H01/03 là giải thích quy tắc hiện có. Không sửa các số IAA hoặc ghi tác động nhân quả từ bộ v1 không độc lập.\n';p.write_text(t,encoding='utf-8')
 changelog='''# Changelog guideline v0 → v1 (chốt nội bộ)

Ngày 2026-12-05, Hiếu yêu cầu trong chat “tự chốt nốt luôn đi”; trợ lý thực hiện các quyết định dưới đây. Đây là nguồn ủy quyền nội bộ, KHÔNG phải phản hồi/duyệt của Coach hoặc xác nhận của các thành viên khác. Có 0 CR được Coach duyệt.

| CR | Rule ID giữ nguyên | Quyết định nội bộ | Trạng thái |
|---|---|---|---|
| CR-H01 | R-TRK-04 | Vạch phân làn đứt không có đầu tên là lane; không road_arrow trùng | Làm rõ quy tắc/lớp có sẵn |
| CR-H02 | R-TRK-02 | Chọn phương án A: chân bó vỉa giáp lòng đường. Chỉ giữ đoạn có chứng cứ; nếu không còn đoạn đủ chắc/dài ≥15 px thì outside, không kéo xuyên xe | Áp dụng nội bộ, chưa Coach duyệt |
| CR-H03 | R-TRK-03 | Kiểm frame trước/đúng/sau và toàn khung trước khi xác nhận jump/lifecycle; không đổi ngưỡng script | Làm rõ quy trình có sẵn |
| CR-H04 | R-TRK-01 | Che >5 frame chỉ nối ID khi chứng cứ hai đầu và khung cảnh xác định cùng vật thể, không có đối tượng cạnh tranh. Clip_086: outside f19-25, trở lại f26 cùng ID | Áp dụng nội bộ, chưa Coach duyệt |

Không thay taxonomy, ngưỡng IoU 0,5, lệch match 20 px/good 5 px hoặc quy tắc thống kê. Guideline v0 giữ nguyên; v1 gồm trang v0 và phụ lục quyết định nội bộ có CR/Rule ID. Các số IAA/Gold chỉ mô tả bộ AI có nguồn chung, không chứng minh CR cải thiện đồng thuận độc lập.
''';(R/'submission/changelog.md').write_text(changelog,encoding='utf-8')
 state={'phase':'local_cases_closed','n_checked_ai':70,'pending':0,'closed_local_cases':23,'independent_human_qc':0,'coach_approved_cr':0,'formal_lab_release':False,'decision':d.verdict,'v0_micro_f1':0.,'v1_micro_f1_descriptive_only':.8041958041958042,'validity':'AI self-review only; no independent or Coach approval; no rubric score claimed','exports':[]}
 for xp in sorted((R/'submission/cvat_export').rglob('*.xml')):
  root=E.parse(xp).getroot();state['exports'].append({'path':xp.relative_to(R).as_posix(),'sha256_raw':hashlib.sha256(xp.read_bytes()).hexdigest(),'frames':int(root.findtext('meta/task/size')),'task_id':root.findtext('meta/task/id'),'tracks':len(root.findall('track'))})
 (R/'submission/assisted_manifest.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');(O/'closed_state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'closed':23,'qc':70,'pending':0,'technical_decision':d.verdict,'formal_lab_release':False}))
if __name__=='__main__':main()
