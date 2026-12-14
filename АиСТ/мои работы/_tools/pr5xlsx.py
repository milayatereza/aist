from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L
F='Times New Roman'
thin=Side(style='thin'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
hdr=PatternFill('solid',fgColor='D9E1F2'); der=PatternFill('solid',fgColor='EDEDED'); res=PatternFill('solid',fgColor='FFF2CC'); bad=PatternFill('solid',fgColor='F8CBAD')
wb=Workbook(); ws=wb.active; ws.title='Матрица'
def put(ws,r,c,v,b=False,fill=None,al='center'):
    x=ws.cell(r,c,v); x.font=Font(name=F,bold=b,size=11); x.border=B
    x.alignment=Alignment(horizontal=al,vertical='center',wrap_text=True)
    if fill: x.fill=fill
    return x
TC=['TC-001','TC-002','TC-003','TC-004']; CM=['C-Algo','C-DB','C-Notify','C-API']
desc={'BR-001':'Сократить время комплектации заказа в 2 раза',
'UR-001':'Кладовщик: список товаров в порядке расположения на полках','UR-002':'Менеджер: уведомление, если сборка > 15 минут','UR-003':'Кладовщик: сканирование штрих-кода, товар отмечается собранным',
'FR-001':'Расчёт оптимального маршрута обхода ячеек по карте склада','FR-002':'API для интеграции с ручными сканерами штрих-кодов','FR-003':'Сохранение timestamp каждого сканирования в БД','FR-004':'Email-уведомление при превышении лимита времени сборки','FR-005':'Интерфейс терминала в портретном режиме'}
fr={'FR-001':('UR-001',['TC-001','TC-004'],['C-Algo']),
'FR-002':('UR-003',['TC-003'],['C-API']),
'FR-003':('UR-002, UR-003',[],['C-DB','C-API']),
'FR-004':('UR-002',['TC-002'],['C-Notify','C-DB']),
'FR-005':('UR-001',['TC-004'],[])}
ur={'UR-001':('BR-001','FR-001, FR-005'),'UR-002':('— (нет прямой связи)','FR-003, FR-004'),'UR-003':('BR-001','FR-002, FR-003')}
def union(frs):
    t=set();c=set()
    for f in frs: t|=set(fr[f][1]); c|=set(fr[f][2])
    return t,c
ws['A1']='Матрица прослеживаемости требований: облачный сервис «Умный склад»'; ws['A1'].font=Font(name=F,bold=True,size=13)
ws['A2']='Строки FR – прямые связи (исходные данные); строки BR и UR (серая заливка) – производные, получены через связанные FR. Ячейка содержит ID связанного артефакта, пустая – связи нет.'; ws['A2'].font=Font(name=F,italic=True,size=10)
heads=['ID','Требование','Связь вверх (родитель)','Связь вниз (дочерние)']+TC+CM+['Тест-кейсов','Компонентов','Статус покрытия']
for i,h in enumerate(heads,1): put(ws,4,i,h,True,hdr)
ws.cell(3,5,'Тест-кейсы (TC)').font=Font(name=F,bold=True); ws.cell(3,9,'Архитектурные компоненты (C)').font=Font(name=F,bold=True)
ws.merge_cells('E3:H3'); ws.merge_cells('I3:L3')
for c in (5,9): ws.cell(3,c).alignment=Alignment(horizontal='center')
r=5
def row(idn,up,down,tcs,cms,derived,frrow):
    global r
    put(ws,r,1,idn,True,der if derived else None); put(ws,r,2,desc[idn],al='left',fill=der if derived else None)
    put(ws,r,3,up,fill=der if derived else None); put(ws,r,4,down,fill=der if derived else None)
    for k,t in enumerate(TC): put(ws,r,5+k,t if t in tcs else None,fill=der if derived else None)
    for k,c in enumerate(CM): put(ws,r,9+k,c if c in cms else None,fill=der if derived else None)
    put(ws,r,13,f'=COUNTA(E{r}:H{r})',True,res); put(ws,r,14,f'=COUNTA(I{r}:L{r})',True,res)
    if frrow: put(ws,r,15,f'=IF(M{r}=0,"НЕТ ТЕСТ-КЕЙСА",IF(N{r}=0,"НЕТ КОМПОНЕНТА","покрыто"))',True,res)
    else: put(ws,r,15,f'=IF(M{r}=0,"НЕТ ТЕСТ-КЕЙСА",IF(N{r}=0,"НЕТ КОМПОНЕНТА","покрыто (через FR)"))',False,res)
    r+=1
t,c=union(['FR-001','FR-002','FR-003','FR-004','FR-005'])
t1,c1=union(['FR-001','FR-005']);t3,c3=union(['FR-002','FR-003'])
tb=t1|t3; cb=c1|c3
row('BR-001','—','UR-001, UR-003 (UR-002 – косвенно)',tb,cb,True,False)
for u,(up,dn) in ur.items():
    frs=[x.strip() for x in dn.split(',')]; tt,cc=union(frs); row(u,up,dn,tt,cc,True,False)
fr0=r
for f,(u,tt,cc) in fr.items(): row(f,u,', '.join(tt+cc) if False else '—',tt,cc,False,True)
fr1=r-1
# totals
put(ws,r,1,'Σ FR',True,hdr); put(ws,r,2,'Сколько FR связано с артефактом столбца',True,hdr,'left')
for c_ in (3,4): put(ws,r,c_,None,fill=hdr)
for k in range(8): col=L(5+k); put(ws,r,5+k,f'=COUNTA({col}{fr0}:{col}{fr1})',True,res)
for c_ in (13,14,15): put(ws,r,c_,None,fill=hdr)
tot=r
for col,w in zip('ABCDEFGHIJKLMNO',[9,42,18,22,9,9,9,9,10,9,11,9,11,12,20]): ws.column_dimensions[col].width=w
ws.row_dimensions[4].height=32
ws.freeze_panes='E5'
# reverse
w2=wb.create_sheet('Обратная трассировка')
w2['A1']='Обратная трассировка: от тест-кейсов и компонентов к требованиям'; w2['A1'].font=Font(name=F,bold=True,size=13)
for i,h in enumerate(['Артефакт','Описание','Реализует / проверяет FR','Через FR – пользовательские UR','Бизнес-цель BR','Число FR'],1): put(w2,3,i,h,True,hdr)
tcd={'TC-001':'Построение маршрута при закрытой ячейке','TC-002':'Email-уведомление при таймауте 16 минут','TC-003':'Считывание повреждённого штрих-кода','TC-004':'Отображение списка товаров на терминале',
'C-Algo':'Модуль алгоритмов маршрутизации','C-DB':'Модуль базы данных событий','C-Notify':'Модуль системы уведомлений','C-API':'Модуль API для периферийных устройств'}
rr=4
for a in TC+CM:
    i=TC.index(a) if a in TC else None
    col=L(5+TC.index(a)) if a in TC else L(9+CM.index(a))
    frs=[f for f,(u,t,c) in fr.items() if a in t or a in c]
    urs=sorted({x.strip() for f in frs for x in fr[f][0].split(',')})
    put(w2,rr,1,a,True); put(w2,rr,2,tcd[a],al='left'); put(w2,rr,3,', '.join(frs) or '—'); put(w2,rr,4,', '.join(urs) or '—')
    put(w2,rr,5,'BR-001' if any(u in('UR-001','UR-003') for u in urs) else ('косвенно' if urs else '—'))
    put(w2,rr,6,f"=COUNTA('Матрица'!{col}{fr0}:{col}{fr1})",True,res); rr+=1
for col,w in zip('ABCDEF',[12,42,24,26,14,10]): w2.column_dimensions[col].width=w
# analysis
w3=wb.create_sheet('Анализ')
w3['A1']='Анализ покрытия (значения считаются по листу «Матрица»)'; w3['A1'].font=Font(name=F,bold=True,size=13)
put(w3,3,1,'1. FR без тест-кейса',True,hdr,'left'); put(w3,3,2,f"=IFERROR(INDEX('Матрица'!A{fr0}:A{fr1},MATCH(0,'Матрица'!M{fr0}:M{fr1},0)),\"нет\")",True,res)
put(w3,4,1,'   FR без компонента',True,hdr,'left'); put(w3,4,2,f"=IFERROR(INDEX('Матрица'!A{fr0}:A{fr1},MATCH(0,'Матрица'!N{fr0}:N{fr1},0)),\"нет\")",True,res)
put(w3,6,1,'2. Компонент',True,hdr); put(w3,6,2,'Число FR',True,hdr); put(w3,6,3,'Вывод',True,hdr)
for k,cname in enumerate(CM):
    rw=7+k; col=L(9+k); put(w3,rw,1,cname,True); put(w3,rw,2,f"=COUNTA('Матрица'!{col}{fr0}:{col}{fr1})",True,res)
    put(w3,rw,3,f'=IF(B{rw}=0,"не нужен ни одному FR",IF(B{rw}=1,"задействован в одном FR","используется в нескольких FR"))',al='left')
put(w3,12,1,'3. Влияние замены email на Telegram',True,hdr,'left'); put(w3,12,2,'Артефакт',True,hdr); put(w3,12,3,'Что требует пересмотра',True,hdr)
imp=[('FR-004','Формулировка: канал доставки email → Telegram'),('UR-002','Проверить: формулировка нейтральна к каналу, но менеджеру нужен Telegram'),('TC-002','Переписать: проверка доставки в Telegram при таймауте 16 минут'),('C-Notify','Заменить email-отправку интеграцией с Telegram Bot API'),('C-DB','Возможно: хранение идентификатора чата менеджера, журнал доставки'),('Не затронуты','BR-001, UR-001, UR-003, FR-001, FR-002, FR-003, FR-005, TC-001, TC-003, TC-004, C-Algo, C-API')]
for k,(a,b) in enumerate(imp): put(w3,13+k,2,a,True); put(w3,13+k,3,b,al='left')
for col,w in zip('ABC',[34,16,80]): w3.column_dimensions[col].width=w
wb.save('out/Практическая_работа_№5_ИльяшенкоОИ_251_951.xlsx'); print(fr0,fr1,tot)
