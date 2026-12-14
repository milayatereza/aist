from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
TNR='Times New Roman'
def _run(p,t,b=False,i=False,sz=14,font=TNR):
    r=p.add_run(t); r.bold=b; r.italic=i; r.font.size=Pt(sz); r.font.name=font
    rpr=r._r.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),font)
    return r
def _fmt(p,line=1.5,before=0,after=0,indent=True,align=A.JUSTIFY,keep=False,pb=False):
    pf=p.paragraph_format; pf.line_spacing=line; pf.space_before=Pt(before); pf.space_after=Pt(after)
    if indent: pf.first_line_indent=Cm(1.25)
    if align is not None: p.alignment=align
    pf.keep_with_next=keep; pf.page_break_before=pb
def _rich(p,t,sz=14):
    for k,x in enumerate(t.split('**')):
        if x: _run(p,x,b=(k%2==1),sz=sz)
def sty(doc,sid):
    for x in doc.styles:
        if x.style_id==sid: return x
    raise KeyError(sid)
class B:
    def __init__(s,doc): s.d=doc
    def _p(s,sid):
        p=s.d.add_paragraph(); p.style=sty(s.d,sid); return p
    def para(s,t,indent=True,keep=False):
        p=s.d.add_paragraph(); _fmt(p,indent=indent,keep=keep); _rich(p,t); return p
    def h1(s,t,pb=True,center=False):
        p=s._p('Heading1'); _fmt(p,line=1.5,after=12,indent=not center,align=A.CENTER if center else None,keep=True,pb=pb); _run(p,t,True); return p
    def h2(s,t):
        p=s._p('Heading2'); _fmt(p,before=12,after=6,indent=True,align=None,keep=True); _run(p,t,True); return p
    def h3(s,t):
        p=s.d.add_paragraph(); _fmt(p,before=6,after=0,indent=True,align=A.LEFT,keep=True); _run(p,t,True,True); return p
    def bullets(s,items):
        for it in items:
            p=s._p('ListParagraph'); _fmt(p,indent=False)
            numPr=OxmlElement('w:numPr'); il=OxmlElement('w:ilvl'); il.set(qn('w:val'),'0'); ni=OxmlElement('w:numId'); ni.set(qn('w:val'),'2'); numPr.append(il); numPr.append(ni)
            pPr=p._p.pPr; pPr.find(qn('w:pStyle')).addnext(numPr)
            _rich(p,it)
    def table(s,caption,header,rows,widths,sz=12,first_bold=False,nocap=False):
        if not nocap:
            p=s.d.add_paragraph(); _fmt(p,line=1.5,before=6,after=3,indent=False,align=A.LEFT,keep=True); _run(p,caption)
        t=s.d.add_table(rows=1,cols=len(header)); t.autofit=False
        tblPr=t._tbl.tblPr
        for e in list(tblPr):
            if e.tag in (qn('w:tblStyle'),qn('w:tblW')): tblPr.remove(e)
        tw=OxmlElement('w:tblW'); tw.set(qn('w:type'),'dxa'); tw.set(qn('w:w'),str(int(sum(widths)*567))); tblPr.insert(0,tw)
        lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
        for i,gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(int(widths[i]*567)))
        def cell(c,idx,txt,bold=False,fill=None,center=False):
            tcPr=c._tc.get_or_add_tcPr()
            for x in tcPr.findall(qn('w:tcW')): tcPr.remove(x)
            w=OxmlElement('w:tcW'); w.set(qn('w:type'),'dxa'); w.set(qn('w:w'),str(int(widths[idx]*567))); tcPr.insert(0,w)
            b=OxmlElement('w:tcBorders')
            for e in ('top','left','bottom','right'):
                x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'000000'); b.append(x)
            tcPr.append(b)
            if fill:
                sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),fill); tcPr.append(sh)
            mar=OxmlElement('w:tcMar')
            for e,v in (('top',40),('left',90),('bottom',40),('right',90)):
                x=OxmlElement('w:'+e); x.set(qn('w:w'),str(v)); x.set(qn('w:type'),'dxa'); mar.append(x)
            tcPr.append(mar)
            c.text=''
            for k,ln in enumerate(str(txt).split('\n')):
                pp=c.paragraphs[0] if k==0 else c.add_paragraph()
                _fmt(pp,line=1.0,indent=False,align=A.CENTER if center else A.LEFT)
                if bold: _run(pp,ln.replace('**',''),True,sz=sz)
                else: _rich(pp,ln,sz=sz)
        for i,h in enumerate(header): cell(t.rows[0].cells[i],i,h,True,'D9D9D9',True)
        trPr=t.rows[0]._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:cantSplit')); trPr.append(OxmlElement('w:tblHeader'))
        for r in rows:
            row=t.add_row(); row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            for i,v in enumerate(r): cell(row.cells[i],i,v,bold=(first_bold and i==0))
        sp=s.d.add_paragraph(); _fmt(sp,line=1.0,indent=False)
        return t
    def figure(s,path,caption,width=15,height=None):
        p=s.d.add_paragraph(); _fmt(p,line=1.0,before=6,after=0,indent=False,align=A.CENTER,keep=True)
        r=p.add_run()
        if height: r.add_picture(path,height=Cm(height))
        else: r.add_picture(path,width=Cm(width))
        c=s.d.add_paragraph(); _fmt(c,line=1.5,before=3,after=6,indent=False,align=A.CENTER); _run(c,caption)
    def code(s,text):
        for ln in text.split('\n'):
            p=s.d.add_paragraph(); _fmt(p,line=1.0,indent=False,align=A.LEFT); _run(p,ln if ln else ' ',sz=9,font='Courier New')
