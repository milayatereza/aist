import sys, re, os
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from build_lib import *
from build_lib import _fmt,_run,_rich
import data
TOC_PAGES=eval(open('toc_pages.txt',encoding='utf8').read()) if sys.argv[1]=='final' else {}
doc=Document('gl1.docx'); body=doc.element.body
paras=list(doc.paragraphs)
idx=[i for i,p in enumerate(paras) if p.text.strip()=='СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ'][0]
old_src=[re.sub(r'^\d+\.\s*','',p.text) for p in paras[idx+1:] if p.text.strip()]
for p in paras[idx:]: body.remove(p._p)
assert len(old_src)==12
intro=[p for p in doc.paragraphs if p.text.strip()=='ВВЕДЕНИЕ'][0]
intro.paragraph_format.page_break_before=True
intro._p.get_or_add_pPr().append(OxmlElement('w:outlineLvl')); intro._p.pPr[-1].set(qn('w:val'),'0')
b=B(doc)
exec(open('content.py',encoding='utf8').read())
SRC=old_src+[
"Федеральный закон от 27.07.2006 № 152-ФЗ «О персональных данных».",
"Постановление Правительства Российской Федерации от 01.11.2012 № 1119 «Об утверждении требований к защите персональных данных при их обработке в информационных системах персональных данных».",
"Приказ ФСТЭК России от 18.02.2013 № 21 «Об утверждении Состава и содержания организационных и технических мер по обеспечению безопасности персональных данных при их обработке в информационных системах персональных данных».",
"Федеральный закон от 06.04.2011 № 63-ФЗ «Об электронной подписи».",
"ГОСТ 34.602-2020. Информационные технологии. Комплекс стандартов на автоматизированные системы. Техническое задание на создание автоматизированной системы. – Введ. 2022-01-01.",
"ГОСТ Р 59793-2021. Информационные технологии. Комплекс стандартов на автоматизированные системы. Автоматизированные системы. Стадии создания.",
"Web Content Accessibility Guidelines (WCAG) 2.1 [Электронный ресурс] / W3C Recommendation. – 2018. – URL: https://www.w3.org/TR/WCAG21/",
"ISO/IEC/IEEE 29148:2018. Systems and software engineering – Life cycle processes – Requirements engineering.",
"Unified Modeling Language (UML). Version 2.5.1 [Электронный ресурс] / Object Management Group. – 2017. – URL: https://www.omg.org/spec/UML/2.5.1",
"PostgreSQL Documentation [Электронный ресурс]. – URL: https://www.postgresql.org/docs/",
"ГОСТ 34.201-2020. Информационные технологии. Комплекс стандартов на автоматизированные системы. Виды, комплектность и обозначение документов при создании автоматизированных систем.",
"The OAuth 2.0 Authorization Framework: RFC 6749 [Электронный ресурс] / ed. D. Hardt. – IETF, 2012. – URL: https://www.rfc-editor.org/info/rfc6749",
"Гражданский кодекс Российской Федерации (часть первая) от 30.11.1994 № 51-ФЗ.",
]
b.h1('СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ',pb=True,center=True)
for k,it in enumerate(SRC,1):
    p=doc.add_paragraph(); _fmt(p,line=1.5,indent=True); _run(p,f"{k}. {it}")
exec(open('appendices.py',encoding='utf8').read())
# ---- оглавление ----
items=[(0 if p.style.style_id!='Heading2' else 1,p.text.replace('\n',' ').strip(),p) for p in doc.paragraphs if p.style.style_id in ('Heading1','Heading2') or p._p is intro._p]
def mk(level,text,page):
    q=OxmlElement('w:p'); pp=OxmlElement('w:pPr')
    tabs=OxmlElement('w:tabs'); tb=OxmlElement('w:tab'); tb.set(qn('w:val'),'right'); tb.set(qn('w:leader'),'dot'); tb.set(qn('w:pos'),'9638'); tabs.append(tb); pp.append(tabs)
    sp=OxmlElement('w:spacing'); sp.set(qn('w:line'),'312'); sp.set(qn('w:before'),'0'); sp.set(qn('w:after'),'0'); pp.append(sp)
    ind=OxmlElement('w:ind'); ind.set(qn('w:left'),'0' if level==0 else '425'); ind.set(qn('w:right'),'567'); pp.append(ind)
    q.append(pp)
    def r(t,tab=False):
        rr=OxmlElement('w:r'); rp=OxmlElement('w:rPr'); rf=OxmlElement('w:rFonts')
        for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),'Times New Roman')
        rp.append(rf); sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'28'); rp.append(sz); rr.append(rp)
        if tab: rr.append(OxmlElement('w:tab'))
        else:
            tt=OxmlElement('w:t'); tt.set(qn('xml:space'),'preserve'); tt.text=t; rr.append(tt)
        return rr
    q.append(r(text)); q.append(r('',True)); q.append(r(str(page))); return q
th=doc.add_paragraph(); th.alignment=A.CENTER; th.paragraph_format.page_break_before=True; th.paragraph_format.space_after=Pt(12)
_run(th,'СОДЕРЖАНИЕ',True)
new=[mk(l,t,TOC_PAGES.get(t,'0')) for l,t,_ in items]
body.remove(th._p); intro._p.addprevious(th._p)
for q in new: intro._p.addprevious(q)
out=sys.argv[2]; doc.save(out); print('saved',out)
