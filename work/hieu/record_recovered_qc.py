"""Record actual assisted image review, preserving pending cases and attribution.

Stdlib only, as required by the repository. No fabricated Coach approval or
independent annotation. Does not merge unresolved rows into submission.
"""
from pathlib import Path
import csv,json,hashlib
R=Path(__file__).resolve().parents[2]
RESULTS={
'QC-Q11':('pending','','','R-TRK-04','Biển tên đường chữ trắng nền xanh, group=mandatory cần đổi/đối chiếu information; thiếu bảng mã QC thuộc tính Day11'),
'QC-Q12':('pending','','','R-TRK-04','Cùng biển tên đường như f4; group=mandatory cần rà information, không phải lỗi ID chỉ vì hộp đi nhanh'),
'QC-Q13':('error','QCV-21','chính','R-TRK-01','Track0 từ bảng tối phía trên ở f6 chuyển xuống biển tên đường ở f7; đã xem f4–9'),
'QC-Q14':('error','QCV-21','chính','R-TRK-01','Track1 từ biển tên đường ở f6 chuyển sang biển tròn bên trái ở f7; đã xem f4–9'),
'QC-Q15':('pending','','','R-LIGHT-01','Hộp gần xe buýt tối, chưa chắc off hay unknown/nhầm vật thể; cần xác nhận thêm vùng đèn'),
'QC-Q16':('pending','','','R-LIGHT-01','Hộp tối gần xe buýt, chưa đủ bằng chứng xác nhận off hoặc vòng đời ở frame lân cận'),
'QC-Q17':('pending','','','R-TRK-02','Hộp cạnh xe buýt có che khuất; chưa kết luận khoảng thiếu f26 là lifecycle sai hay mất dấu thật'),
'QC-Q18':('no_obvious_error','','','','Hộp bám cụm đèn tối gần xe buýt, unknown phù hợp mức quan sát trong crop'),
'QC-Q19':('no_obvious_error','','','','Hộp còn theo cùng cụm đèn tối ở frame đã xem, chưa thấy lỗi rõ'),
'QC-Q20':('no_obvious_error','','','','Hộp còn theo cùng cụm đèn tối ở frame đã xem, chưa thấy lỗi rõ'),
'QC-Q21':('no_obvious_error','','','','Hộp bao cụm đèn hướng xe, bóng xanh quan sát được ở f10'),
'QC-Q22':('no_obvious_error','','','','Cụm đèn xanh còn nhìn thấy và hộp bám ở f13'),
'QC-Q23':('error','QCV-24','chính','R-TRK-03','Đèn xanh vẫn quan sát được f14 và f16 nhưng track0 thiếu hai frame này, kẹp quanh f15; đã xem f10–18'),
'QC-Q24':('error','QCV-21','chính','R-TRK-01','Track0 ở f17 chuyển lên bảng phía trên, f18 chuyển lại cụm đèn xanh phía dưới; đã xem f16–18'),
'QC-Q25':('pending','','','R-TRK-04','Hộp traffic_light bám bảng chữ nhật phía trên cụm đèn; cần chốt có phải bộ đèn/countdown được gán không và mã QC lớp Day11'),
'QC-Q26':('pending','','','R-TRK-04','Hộp traffic_sign nằm trên chữ/logo tòa nhà; nghi quảng cáo, cần mã QC lớp Day11 và xác nhận trước khi chấm'),
'QC-Q27':('pending','','','R-TRK-04','Hộp traffic_light bao mặt sau/bảng chữ nhật phía trên, không phải cụm bóng sáng phía dưới; cần quy ước phạm vi'),
'QC-Q28':('pending','','','R-TRK-04','Cùng bảng chữ nhật phía trên như f29; cần quy ước phạm vi traffic_light, chưa tự gán lỗi đã duyệt'),
'QC-Q29':('no_obvious_error','','','','Hộp bám cụm đèn trước, bóng xanh nhìn rõ ở f37'),
'QC-Q30':('no_obvious_error','','','','Cụm đèn phía xa tối/nhỏ, unknown giữ đúng mức quan sát trong crop')}
def main():
 if (R/'data/fix_dung/repair_state.json').exists():raise RuntimeError('XML đã sửa; không áp lại kết quả QC snapshot cũ. Xem requeue_repaired_qc.py')
 for clip,n in [('011',4),('052',6)]:
  import xml.etree.ElementTree as E
  if len(E.parse(R/f'submission/cvat_export/v1/N99_clip_{clip}_dung.xml').getroot().findall('track'))!=n:raise RuntimeError('Không phải snapshot XML đã review; từ chối áp lại QC cũ')
 p=R/'work/quan/qc2_quan.csv';rows=list(csv.DictReader(p.open(encoding='utf-8-sig')));fields=list(rows[0]);backup=R/'data/recovered_qc/qc2_quan_before.csv'
 if not backup.exists():backup.write_bytes(p.read_bytes())
 lines=['# Kiểm 20 mẫu của Quân từ nguồn khôi phục','',
 'Trợ lý hỗ trợ Hiếu nhận việc thay Quân ngày 2026-12-05. Đã xem 20/20 crop trên nguồn metadata, thêm f4–9 clip_011 và f10–18 clip_052. Tải đúng video ID và mốc cắt (2113s / 437s), chuẩn hóa 50 frame, 1280×720. Vị trí vật thể trong 20 crop khớp khu vực hộp XML. Không có hash video gán gốc của Dũng nên không khẳng định nguồn khôi phục giống từng pixel hoặc giống lớp làm mờ của Dũng.', '',
 'Đã nạp nguyên XML vào CVAT local task49/job48 và task50/job49 để tiếp tục review. Video nguồn khôi phục chưa được làm mờ và chỉ giữ private local, không commit/chia sẻ. Chưa sửa 2 XML gốc của Dũng trong đợt này.', '',
 'Kết quả: 4 mẫu có lỗi track xác nhận được, 7 mẫu chưa thấy lỗi rõ, 9 mẫu pending. Không báo tỷ lệ lỗi toàn nhóm từ mẫu chưa đầy đủ. Mọi dòng ghi đúng nguồn AI hỗ trợ, không ghi Quân đã kiểm. Không gộp tự động vào submission vì còn 9 pending và 20 dòng khác thiếu team-gold/clip_164.', '',
 '| Mẫu | Kết luận | Mã | Quan sát |','|---|---|---|---|']
 for row in rows:
  if row['label_id'] not in RESULTS:continue
  state,code,sev,rule,note=RESULTS[row['label_id']]
  row.update(qc_code=code,severity=sev,rule_id=rule,ambiguous_pending='yes' if state=='pending' else 'no',note=f'AI-assisted review by Hieu for Quan; recovered metadata source; {state}; {note}')
  lines.append(f"| {row['label_id']} | {state} | {code or '—'} | {note} |")
 with p.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 for clip in ['011','052']:
  xml=R/f'submission/cvat_export/v1/N99_clip_{clip}_dung.xml';lines.append(f"\nNguồn XML clip_{clip}: `{hashlib.sha256(xml.read_bytes()).hexdigest()}`.")
 (R/'work/hieu/recovered_qc_review.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');print('20 reviewed: 4 confirmed track errors, 7 no obvious error, 9 pending; attribution retained')
if __name__=='__main__':main()
