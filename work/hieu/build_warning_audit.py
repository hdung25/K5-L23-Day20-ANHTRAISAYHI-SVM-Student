"""Record per-candidate self-review of the frozen e52fb77 own XMLs.

Decisions below are observations from local evidence sheets, not QC2/IAA data.
Only standard library + the repo's own check_tracks are used.
"""
from collections import Counter
from dataclasses import asdict
from pathlib import Path
import hashlib
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from svmlab.cvat_video import load
from svmlab.check_tracks import run_checks

def decision(clip,f):
    if f.code=='QCV-21':
        return 'motion_observed','R-TRK-01','Hộp vẫn theo cùng biển qua chuỗi liên tiếp; chuyển động camera, không tách ID để né ngưỡng.'
    if clip=='226' and f.track==4:
        return 'pending_convention','R-TRK-02','Đã xem f0–34; polyline gần mép sơn/bó vỉa, cần chốt mép chân hay mép trên. Giữ Hold, chưa xác nhận độ lệch đạt.'
    if clip=='226' and f.track==2:
        return 'revised_draft','R-TRK-03','Sửa theo vệt trắng ở f0–12; outside từ f13 để tránh kéo lane qua mặt bó vỉa. Phân loại dải trắng vẫn cần chốt CR.'
    if f.code=='QCV-24' and f.track in (7,8):
        return 'motion_observed','R-TRK-03','Soi f26/27/28/29: hai biển còn ở f27 và thực sự ra khỏi ảnh ở f28.'
    if f.track==0:
        return 'revised_draft','R-TRK-02','Sửa biên trái f30–49 theo vạch trắng quan sát được; còn cần soi đoạn nối f29–30 của bản mới.'
    if f.track==10 and f.code=='QCV-23':
        return 'motion_observed','R-TRK-03','Mũi tên thật phóng to/trôi nhanh giữa f39–40; đồng thời mở rộng vòng đời ở bản sửa.'
    if f.track in (4,9,10):
        return 'revised_draft','R-TRK-03','Dựng lại polygon từ vùng sơn: bỏ bám nhầm mép cầu, bổ sung frame còn thấy đầu tên; chưa tự tính là QC2 đạt.'
    raise RuntimeError(f'Unreviewed candidate: {clip} {f}')

def main():
    lines=['# Nhật ký tự review 66 cảnh báo ban đầu','',
           'Nguồn cố định: commit `e52fb77`, 44 ứng viên clip_226 + 22 ứng viên clip_357. Đây là tự review có AI hỗ trợ, không phải QC2 độc lập hay số lỗi đã xác nhận của nhóm.','',
           'Ảnh đối chiếu local ở `data/qa_round2/`: 7 contact sheet gốc và các crop chi tiết. Không commit ảnh/video. Mọi kết luận áp dụng cho cặp clip/track/frame của bản nguồn; CVAT có thể đánh lại ID khi xuất.','']
    rows=[];hashes=[]
    for clip in ['226','357']:
        data=subprocess.run(['git','show',f'e52fb77:work/hieu/exports_review/N99_clip_{clip}_hieu.xml'],cwd=ROOT,capture_output=True,check=True).stdout
        p=ROOT/f'data/qa_round2/baseline_{clip}.xml';p.parent.mkdir(exist_ok=True);p.write_bytes(data)
        hashes.append((clip,hashlib.sha256(data).hexdigest()))
        for f in run_checks(load(p)):
            state,rule,note=decision(clip,f)
            rows.append((clip,f,state,rule,note))
    assert len(rows)==66
    counts=Counter(r[2] for r in rows)
    lines += ['| Kết quả tự review | Số dòng |','|---|---:|']+[f'| {k} | {v} |' for k,v in counts.items()]
    lines += ['', '**Không cộng các dòng revised_draft vào số nhãn QC đạt.** 22 dòng pending_convention giữ mở; bản sửa mới phải chạy check_tracks lại và các cảnh báo mới không nằm trong tập 66 cũ.','',
              '| STT | Clip | Mã | Track nguồn | Frame | Trạng thái | Rule ID | Bằng chứng / xử lý |',
              '|---:|---|---|---:|---:|---|---|---|']
    for i,(clip,f,state,rule,note) in enumerate(rows,1):lines.append(f'| {i} | clip_{clip} | {f.code} | {f.track} | {f.frame} | {state} | {rule} | {note} |')
    lines+=['','## Dấu vết nguồn','']+[f'- clip_{c}: SHA-256 `{h}`.' for c,h in hashes]
    (ROOT/'work/hieu/warning_audit_round2.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(dict(counts))

if __name__=='__main__':main()
