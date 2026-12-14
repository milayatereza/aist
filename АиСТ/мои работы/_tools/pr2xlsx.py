from pr2calc import *
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L
wb=Workbook(); wb.remove(wb.active)
thin=Side(style='thin'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
bold=Font(bold=True,name='Times New Roman'); norm=Font(name='Times New Roman')
hdr=PatternFill('solid',fgColor='D9E1F2'); res=PatternFill('solid',fgColor='FFF2CC')
def put(ws,r,c,v,b=False,fill=None,fmt=None):
    x=ws.cell(r,c,v); x.font=bold if b else norm; x.border=B
    x.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    if fill: x.fill=fill
    if fmt: x.number_format=fmt
def build(name,edges,title):
    m=metrics(p,edges); ws=wb.create_sheet(name)
    ws['A1']=title; ws['A1'].font=Font(bold=True,size=13,name='Times New Roman')
    ws['A2']="Связи: "+", ".join(f"{a}–{b}" for a,b in edges)+f".  p = {p}, q = {len(edges)}"; ws['A2'].font=norm
    ws['A4']="1. Матрица смежности S (ρi – вес элемента)"; ws['A4'].font=bold
    r0=5; WC=L(2+p)
    put(ws,r0,1,"",True,hdr)
    for j in range(p): put(ws,r0,2+j,j+1,True,hdr)
    put(ws,r0,2+p,"ρi",True,hdr)
    for i in range(p):
        r=r0+1+i; put(ws,r,1,i+1,True,hdr)
        for j in range(p): put(ws,r,2+j,m['A'][i][j])
        put(ws,r,2+p,f"=SUM(B{r}:{L(1+p)}{r})",True,res)
    a1,a2=r0+1,r0+p
    d0=a2+3; ws.cell(d0-1,1,"2. Дистанционная матрица D (кратчайшие пути, алгоритм Флойда–Уоршелла)").font=bold
    put(ws,d0,1,"",True,hdr)
    for j in range(p): put(ws,d0,2+j,j+1,True,hdr)
    put(ws,d0,2+p,"Σj dij",True,hdr)
    for i in range(p):
        r=d0+1+i; put(ws,r,1,i+1,True,hdr)
        for j in range(p): put(ws,r,2+j,m['D'][i][j])
        put(ws,r,2+p,f"=SUM(B{r}:{L(1+p)}{r})",True,res)
    e1,e2=d0+1,d0+p
    W=f"{WC}{a1}:{WC}{a2}"; S=f"{WC}{e1}:{WC}{e2}"
    # metrics block
    k=e2+3; ws.cell(k-1,1,"3. Показатели структуры").font=bold
    r={n:k+i for i,n in enumerate(["p","q","R","m","E","Emax","Eo","br","d","Q","Qmin","Qo","Zm","delta","Zs","Ps"])}
    t0=r["Ps"]+3  # Zi table header row
    zr1,zr2=t0+1,t0+p
    rows=[("p","Число вершин p",p,"0"),
     ("q","Число рёбер q = Σρi / 2",f"=SUM({W})/2","0"),
     ("R","Избыточность R = q/(p−1) − 1",f"=B{r['q']}/(B{r['p']}-1)-1","0.000"),
     ("m","Средний вес ρ̄ = Σρi / p",f"=SUM({W})/B{r['p']}","0.000"),
     ("E","E = √Σ(ρi − ρ̄)²",f"=SQRT(SUMPRODUCT(({W}-B{r['m']})^2))","0.000"),
     ("Emax","Emax = √(p(p−1) − 4(p−1)²/p)",f"=SQRT(B{r['p']}*(B{r['p']}-1)-4*(B{r['p']}-1)^2/B{r['p']})","0.000"),
     ("Eo","Eотн = E / Emax",f"=B{r['E']}/B{r['Emax']}","0.000"),
     ("br","Число разделяющих связей (перебор рёбер)",len(m['bridges']),"0"),
     ("d","Диаметр d = max dij",f"=MAX(B{e1}:{L(1+p)}{e2})","0"),
     ("Q","Компактность Q = ΣΣ dij",f"=SUM({S})","0"),
     ("Qmin","Qmin = p(p−1) (структура «сеть»)",f"=B{r['p']}*(B{r['p']}-1)","0"),
     ("Qo","Qотн = Q/Qmin − 1",f"=B{r['Q']}/B{r['Qmin']}-1","0.000"),
     ("Zm","Zmax = max Zi",f"=MAX(C{zr1}:C{zr2})","0.000"),
     ("delta","Индекс центральности δ = (p−1)(2Zmax−p)/((p−2)Zmax)",f"=(B{r['p']}-1)*(2*B{r['Zm']}-B{r['p']})/((B{r['p']}-2)*B{r['Zm']})","0.000"),
     ("Zs","Полная центральность Z = ΣZi",f"=SUM(C{zr1}:C{zr2})","0.000"),
     ("Ps","Полная периферийность P = ΣPi",f"=SUM(D{zr1}:D{zr2})","0.000")]
    for key,lab,val,fmt in rows:
        put(ws,r[key],1,lab); put(ws,r[key],2,val,True,res,fmt)
    ws.cell(t0-1,1,"4. Центральность и периферийность элементов").font=bold
    for c,h in enumerate(["Элемент i","Σj dij","Zi = Q/(2·Σj dij)","Pi = Zi − Zmax"],1): put(ws,t0,c,h,True,hdr)
    for i in range(p):
        rr=zr1+i; put(ws,rr,1,i+1,True,hdr); put(ws,rr,2,f"={WC}{e1+i}")
        put(ws,rr,3,f"=$B${r['Q']}/(2*B{rr})",fmt="0.000"); put(ws,rr,4,f"=C{rr}-$B${r['Zm']}",fmt="0.000")
    ws.column_dimensions['A'].width=54
    for c in range(2,4+p): ws.column_dimensions[L(c)].width=11
    ws.column_dimensions['C'].width=18; ws.column_dimensions['D'].width=16
    return r
refs={}
for nm,tt in [("Вариант 2","Вариант 2 (граф из задания ПР2, дерево)"),("Звезда","Классический тип «Звезда», p = 10"),("Магистраль","Классический тип «Магистраль», p = 10"),("Кольцо","Кольцевая структура, p = 10"),("Сеть","Структура типа «Сеть» (полный граф), p = 10")]:
    refs[nm]=build(nm,GRAPHS[nm],tt)
# summary sheet with links to formulas
ws=wb.create_sheet("Сравнение",0)
ws['A1']="Сравнение показателей структуры варианта 2 с классическими типами (p = 10)"; ws['A1'].font=Font(bold=True,size=13,name='Times New Roman')
names=list(GRAPHS)
put(ws,3,1,"Показатель",True,hdr)
for j,n in enumerate(names): put(ws,3,2+j,n,True,hdr)
items=[("Число связей q","q","0"),("Избыточность R","R","0.000"),("Неравномерность E","E","0.000"),("Eотн","Eo","0.000"),("Разделяющих связей","br","0"),("Диаметр d","d","0"),("Компактность Q","Q","0"),("Qотн","Qo","0.000"),("Zmax","Zm","0.000"),("Индекс центральности δ","delta","0.000"),("Полная центральность Z","Zs","0.000"),("Полная периферийность P","Ps","0.000")]
for i,(lab,key,fmt) in enumerate(items):
    put(ws,4+i,1,lab,True)
    for j,n in enumerate(names): put(ws,4+i,2+j,f"='{n}'!B{refs[n][key]}",fmt=fmt)
ws.column_dimensions['A'].width=30
for c in range(2,7): ws.column_dimensions[L(c)].width=15
wb.save('out/pr2_raw.xlsx')
