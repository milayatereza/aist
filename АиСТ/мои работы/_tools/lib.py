from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH as A, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
FIO="Ильяшенко О. И."; GR="251-951"; PROV="Тимакин О. А."
def new_doc():
    d=Document(); s=d.sections[0]
    s.page_width=Cm(21); s.page_height=Cm(29.7)
    s.left_margin=Cm(3); s.right_margin=Cm(1.5); s.top_margin=Cm(2); s.bottom_margin=Cm(2)
    st=d.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(14)
    st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
    pf=st.paragraph_format; pf.line_spacing=1.5; pf.space_after=Pt(0)
    # page number
    f=s.footer.paragraphs[0]; f.alignment=A.CENTER
    r=f.add_run()
    for t,txt in (('begin',None),('instr',' PAGE '),('end',None)):
        if t=='instr':
            e=OxmlElement('w:instrText'); e.set(qn('xml:space'),'preserve'); e.text=txt
        else:
            e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),t)
        r._r.append(e)
    s.different_first_page_header_footer=True
    return d
def _run(p,t,b=False,i=False,sz=None):
    r=p.add_run(t); r.bold=b; r.italic=i; r.font.name='Times New Roman'
    if sz: r.font.size=Pt(sz)
    return r
def center(d,t,b=False,sz=None,after=0):
    p=d.add_paragraph(); p.alignment=A.CENTER; _run(p,t,b,sz=sz); p.paragraph_format.line_spacing=1.15
    p.paragraph_format.space_after=Pt(after); return p
def title(d,kind,num,theme,subject="Анализ и спецификация требований"):
    center(d,"Министерство образования и науки Российской Федерации")
    center(d,"Федеральное государственное автономное образовательное учреждение высшего образования")
    center(d,"«МОСКОВСКИЙ ПОЛИТЕХНИЧЕСКИЙ УНИВЕРСИТЕТ»")
    center(d,"(МОСКОВСКИЙ ПОЛИТЕХ)")
    for _ in range(7): center(d,"")
    center(d,f"{kind} №{num}",True,16)
    center(d,"по теме:"); center(d,theme,True)
    center(d,f"по дисциплине «{subject}»")
    for _ in range(5): center(d,"")
    p=d.add_paragraph(); p.paragraph_format.left_indent=Cm(8.5); p.paragraph_format.line_spacing=1.15
    _run(p,f"Выполнила: {FIO}\nГруппа: {GR}\nПроверил: {PROV}")
    for _ in range(5): center(d,"")
    center(d,"Москва 2026")
    d.add_page_break()
def h1(d,t,newpage=False):
    p=d.add_paragraph(); p.alignment=A.CENTER; _run(p,t.upper(),True)
    p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(6)
    p.paragraph_format.page_break_before=newpage; return p
def h2(d,t):
    p=d.add_paragraph(); p.alignment=A.LEFT; p.paragraph_format.first_line_indent=Cm(1.25)
    _run(p,t,True); p.paragraph_format.keep_with_next=True; return p
def h3(d,t):
    p=d.add_paragraph(); p.paragraph_format.first_line_indent=Cm(1.25)
    _run(p,t,True,True); p.paragraph_format.keep_with_next=True; return p
def para(d,t,indent=True):
    p=d.add_paragraph(); p.alignment=A.JUSTIFY
    if indent: p.paragraph_format.first_line_indent=Cm(1.25)
    # **bold** inline
    parts=t.split('**')
    for k,x in enumerate(parts): 
        if x: _run(p,x,b=(k%2==1))
    return p
def bullets(d,items,marker="–"):
    for it in items:
        p=d.add_paragraph(); p.alignment=A.JUSTIFY
        p.paragraph_format.first_line_indent=Cm(1.25)
        _run(p,marker+" ")
        for k,x in enumerate(it.split('**')):
            if x: _run(p,x,b=(k%2==1))
def numbered(d,items):
    for k,it in enumerate(items,1):
        p=d.add_paragraph(); p.alignment=A.JUSTIFY; p.paragraph_format.first_line_indent=Cm(1.25)
        _run(p,f"{k}) {it}")
def _borders(tbl):
    tblPr=tbl._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement(f'w:{e}'); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'000000'); b.append(x)
    tblPr.append(b)
def table(d,caption,header,rows,widths=None,sz=12):
    p=d.add_paragraph(); p.alignment=A.LEFT; _run(p,caption); p.paragraph_format.keep_with_next=True
    t=d.add_table(rows=1,cols=len(header)); _borders(t); t.autofit=False
    for i,h in enumerate(header):
        c=t.rows[0].cells[i]; c.text=""; pp=c.paragraphs[0]; pp.alignment=A.CENTER; pp.paragraph_format.line_spacing=1.0
        _run(pp,h,True,sz=sz)
    # repeat header
    trPr=t.rows[0]._tr.get_or_add_trPr(); th=OxmlElement('w:tblHeader'); th.set(qn('w:val'),'true'); trPr.append(th)
    for r in rows:
        cs=t.add_row().cells
        for i,v in enumerate(r):
            cs[i].text=""; pp=cs[i].paragraphs[0]; pp.paragraph_format.line_spacing=1.0
            pp.alignment=A.LEFT; _run(pp,str(v),sz=sz)
    if widths:
        grid=t._tbl.tblGrid
        for i,gc in enumerate(grid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(int(widths[i]*567)))
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Cm(w)
    d.add_paragraph().paragraph_format.line_spacing=1.0
    return t
def figure(d,path,caption,width=15):
    p=d.add_paragraph(); p.alignment=A.CENTER; p.paragraph_format.line_spacing=1.0
    p.paragraph_format.keep_with_next=True; p.add_run().add_picture(path,width=Cm(width))
    c=d.add_paragraph(); c.alignment=A.CENTER; _run(c,caption)
def sources(d,items):
    h1(d,"Список использованных источников")
    for k,it in enumerate(items,1):
        p=d.add_paragraph(); p.alignment=A.JUSTIFY; p.paragraph_format.first_line_indent=Cm(1.25); _run(p,f"{k}. {it}")
SRC=[
"Маглинец Ю. А. Анализ требований к автоматизированным информационным системам: учебное пособие. – М.: Интернет-Университет Информационных Технологий; БИНОМ. Лаборатория знаний, 2012. – 200 с. – URL: http://window.edu.ru/resource/437/57437",
"ISO/IEC/IEEE 29148:2018. Systems and software engineering – Life cycle processes – Requirements engineering.",
"ГОСТ 34.602-89. Информационная технология. Комплекс стандартов на автоматизированные системы. Техническое задание на создание автоматизированной системы.",
"ГОСТ 34.003-90. Информационная технология. Комплекс стандартов на автоматизированные системы. Термины и определения.",
"Леоненков А. В. Самоучитель UML. – 2-е изд. – СПб.: БХВ-Петербург, 2006. – 427 с.",
"Золотов С. Ю. Проектирование информационных систем: учебное пособие. – Томск: ТУСУР, 2016. – 117 с. – URL: https://edu.tusur.ru/publications/6478",
"Соммервилл И. Инженерия программного обеспечения. – 10-е изд. – М.: Вильямс, 2020.",
"Вигерс К., Битти Дж. Разработка требований к программному обеспечению. – 3-е изд. – СПб.: БХВ-Петербург, 2014.",
]
