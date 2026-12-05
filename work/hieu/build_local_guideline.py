"""Append an explicitly unapproved local CR addendum; never change v0."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader,PdfWriter
R=Path(__file__).resolve().parents[2];O=R/'data/close_cases';O.mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
c=canvas.Canvas(str(O/'guideline_addendum.pdf'),pagesize=(595,842));y=789
items=[('N99 · Guideline v1 · phụ lục nội bộ',18),
('05/12/2026 · 4 CR: 2 áp dụng nội bộ, 2 làm rõ; 0 Coach duyệt.',11),
('Nguồn ủy quyền: Hiếu yêu cầu trong chat “tự chốt nốt luôn đi”. Trợ lý AI thực hiện; không thay xác nhận Coach hoặc kiểm chéo độc lập. Trang 1 giữ nguyên guideline v0. Phụ lục này chưa phải guideline được Coach phê duyệt.',11),
('CR-H01 · R-TRK-04 · Làm rõ lane / road_arrow',13),
('Vạch phân làn đứt không có đầu tên dùng lane; chỉ dùng road_arrow khi thấy đầu mũi tên. Không gán trùng 2 lớp cho cùng vạch. Bằng chứng: clip_357 f14–24.',11),
('CR-H02 · R-TRK-02 · Bó vỉa: chọn phương án A',13),
('Theo chân bó vỉa giáp lòng đường, phân biệt mép sơn lane và mép trên vỉa hè. Chỉ vẽ đoạn có chứng cứ nhìn thấy hoặc suy ra chắc chắn. Nếu không còn đoạn đủ chắc/dài ≥15 px thì outside; không kéo xuyên xe. Bằng chứng: clip_226 f13/20/25/30 và đoạn trái kết thúc f9, outside f10.',11),
('CR-H03 · R-TRK-03 · Rà cảnh báo lifecycle / jump',13),
('Xem frame trước, đúng frame, frame sau và toàn khung trước khi xác nhận lỗi. Camera chuyển động hoặc vật thể ra ảnh không tự động là ID switch. Không đổi ngưỡng script. Bằng chứng: clip_357 f27–28.',11),
('CR-H04 · R-TRK-01 · Nhận lại ID sau che dài',13),
('Giữ quy tắc ≤5 frame của v0. Với che >5 frame, chỉ nối lại ID khi chứng cứ hai đầu và khung cảnh xác định cùng vật thể, không có đối tượng cạnh tranh. Không chắc thì không nối. Clip_086: cùng biển cấm đỗ trước/sau, outside f19–25 (7 frame), trở lại f26 cùng ID.',11),
('Các giới hạn giữ nguyên',13),
('5 lớp đang gán: lane, road_curb, traffic_light, traffic_sign, road_arrow. IoU match ≥0,5; polyline match ≤20 px, good ≤5 px. Không thêm lớp xe/người, không thay ngưỡng thống kê. Báo cáo IAA/Gold hiện có nguồn AI chung, không chứng minh đồng thuận độc lập hay hiệu quả nhân quả của CR.',11)]
for text,size in items:
 p=Paragraph(text,ParagraphStyle('p',fontName='ArialBold' if size>=13 else 'Arial',fontSize=size,leading=size*1.35));_,h=p.wrap(495,800);p.drawOn(c,50,y-h);y-=h+13
assert y>40,y
c.save();w=PdfWriter();w.append(PdfReader(R/'submission/guideline_v0.pdf'));w.append(PdfReader(O/'guideline_addendum.pdf'));w.write(R/'submission/guideline_v1.pdf')
print('Guideline: 1 frozen v0 page + 1 local addendum; 0 Coach approval')
