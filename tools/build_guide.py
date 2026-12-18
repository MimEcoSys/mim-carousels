from pathlib import Path
import re,html
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Image,Table,TableStyle,KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT
P=Path(__file__).resolve().parents[1]
for n in ['book','medium','bold','heavy']:
    pdfmetrics.registerFont(TTFont('M-'+n,str(P/'Ресурсы/Шрифты'/('Manrope-'+n+'.ttf'))))
pdfmetrics.registerFontFamily('M-book',normal='M-book',bold='M-bold',italic='M-book',boldItalic='M-bold')
INK=HexColor('#25455D');GREEN=HexColor('#14352E');MUT=HexColor('#536B7C')
styles={
 'body':ParagraphStyle('body',fontName='M-book',fontSize=10.4,leading=15.3,textColor=INK,spaceAfter=7),
 'h1':ParagraphStyle('h1',fontName='M-bold',fontSize=23,leading=30,textColor=INK,spaceAfter=16,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='M-bold',fontSize=14.5,leading=20,textColor=GREEN,spaceBefore=14,spaceAfter=8,keepWithNext=True),
 'small':ParagraphStyle('small',fontName='M-book',fontSize=9.3,leading=13.5,textColor=MUT,spaceAfter=7),
 'cover':ParagraphStyle('cover',fontName='M-medium',fontSize=35,leading=43,textColor=INK,spaceAfter=16),
 'label':ParagraphStyle('label',fontName='M-medium',fontSize=11,leading=16,textColor=MUT,spaceAfter=10),
 'bullet':ParagraphStyle('bullet',fontName='M-book',fontSize=10.4,leading=15.3,textColor=INK,spaceAfter=6,leftIndent=12,firstLineIndent=-10)
}
def rich(s):
    s=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s)
    s=html.escape(s).replace('&lt;br/&gt;','<br/>')
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`([^`]+)`',r'<font name="M-medium">\1</font>',s)
    return s
def para(s,style='body'):return Paragraph(rich(s),styles[style])
def pic(rel,w):
    from PIL import Image as PI
    path=P/rel;iw,ih=PI.open(path).size
    return Image(str(path),width=w,height=w*ih/iw)
def footer(c,doc):
    c.setFillColor(MUT);c.setFont('M-book',8)
    c.drawString(42,23,'System School · Пак 3D · 1.0')
    c.drawRightString(553,23,str(doc.page))

flow=[para('МИМ · СТАНДАРТ ОФОРМЛЕНИЯ','label'),Spacer(1,14),para('3D-карусели<br/>и персонажи','cover'),para('Правила, три действующих паспорта и готовые образцы для рабочего репозитория.'),Spacer(1,14)]
t=Table([[pic('Примеры/Дельта/Карточки/01.png',215),pic('Примеры/Бит/Карточки/01.png',215)]],colWidths=[250,250])
t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0)]));flow += [t,Spacer(1,18)]
swatches=Table([[para('Дельта · синий','small'),para('Бит · зелёный','small'),para('Пик · серо-синий','small')],['','','']],colWidths=[167,167,167],rowHeights=[24,8])
for i,col in enumerate(['#25455D','#14352E','#445F70']):swatches.setStyle(TableStyle([('BACKGROUND',(i,1),(i,1),HexColor(col))]))
flow += [swatches,Spacer(1,20),para('Бит 1.3 · Дельта 2.3 · Пик 1.0','label'),para('Версия пака 1.0. Полный текст требований — Карусели/3D-правила.md. PDF служит визуальным справочником. Паспорта, шрифты, исходный знак и шаблоны находятся внутри передаваемой папки.','small'),PageBreak()]
md=(P/'Карусели/3D-правила.md').read_text()
for block in re.split(r'\n\s*\n',md.strip()):
    block=block.strip()
    if block.startswith('## '):flow.append(para(block[3:],'h2'))
    elif block.startswith('# '):flow.append(para(block[2:],'h1'))
    elif re.match(r'^(?:- |\d+\. )',block):
        for line in block.splitlines():flow.append(para(re.sub(r'^(?:- |\d+\. )','• ',line),'bullet'))
    else:flow.append(para(block.replace('\n',' ')))
flow += [PageBreak(),para('Ритм и предметный план','h1'),para('Чередование свободного постера, рабочего действия и крупного шаблона. Цвет одежды и пластика героев сохраняются, плотность карточек меняется.')]
t=Table([[pic('Примеры/Дельта/Карточки/03.png',238),pic('Примеры/Бит/Карточки/05.png',238)]],colWidths=[255,255]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0)]));flow += [t,Spacer(1,18),para('Текст набран отдельно. Строки, поля и значения являются частью рабочего продукта. В 3D сохраняется тактильный материал и нейтральный фон.','small'),PageBreak()]
flow += [para('Вопрос → диалог','h1'),para('«Почему так?» ведёт к выяснению причины. Герои крупнее, реплики в лёгких пузырях с понятными указателями.'),pic('Примеры/Бит/Диалог-03-04.png',500),Spacer(1,12),para('Доработка → применение','h2'),pic('Примеры/Бит/Стык-05-06.png',500),para('Один объёмный предмет продолжается на соседней карточке. Номер, текст и лицо остаются внутри своего слайда.','small'),PageBreak()]
flow += [para('Пик: форма и айдентика','h1'),para('3D-страница действующего паспорта. Единственный объектив, каска, короткий корпус и малый рост. В новой истории не меняется внешность.'),pic('Маскоты/Референсы-3D/Пик-04.png',500),Spacer(1,16)]
t=Table([[pic('Маскоты/Айдентика/Пик-знак.png',90),para('Точный знак с прозрачностью. Цвет #445F70. Накладывается отдельно на живот с учётом перспективы. Надпись «МИМ» на каске также набирается отдельно. AI-подобие узора не заменяет исходник.')]],colWidths=[120,380]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP')]));flow += [t,Spacer(1,20),para('Передача в репозиторий','h2'),para('Перенесите папку целиком, выполните python tools/check_pack.py и добавьте ссылку в проектный README. Полный порядок — ПЕРЕНОС.md. Источники оформления и персонажей должны указывать на одну текущую версию.','small')]
doc=SimpleDocTemplate(str(P/'3D-стиль.pdf'),pagesize=(595.276,841.89),leftMargin=42,rightMargin=42,topMargin=42,bottomMargin=42,title='МИМ · Правила 3D-каруселей и персонажей · 1.0',author='System School')
doc.build(flow,onFirstPage=footer,onLaterPages=footer)
print(P/'3D-стиль.pdf')
