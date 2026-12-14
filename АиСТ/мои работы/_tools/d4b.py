import subprocess
def run(name,src):
    open(f'diag/{name}.dot','w',encoding='utf8').write(src)
    subprocess.run(['dot','-Tpng','-Gdpi=160',f'diag/{name}.dot','-o',f'diag/{name}.png'],check=True)
F='fontname="DejaVu Sans"'
# IDEF3
run('pr4_idef3',f'''digraph G{{ rankdir=TB; nodesep=0.5; ranksep=0.4; node[{F},fontsize=11,shape=box,style=filled,fillcolor=white,width=2.6]; edge[{F},fontsize=10];
s[label="1\\nПринять заявку\\nабонента"]; c[label="2\\nПроверить техническую\\nвозможность подключения"];
x1[label="X",shape=square,width=0.4,fixedsize=true,fontsize=12]; 
d[label="3\\nЗаключить договор"]; o[label="4\\nВыдать отказ"];
x2[label="X",shape=square,width=0.4,fixedsize=true,fontsize=12];
e[label="5\\nУстановить\\nоборудование"]; x3[label="X",shape=square,width=0.4,fixedsize=true,fontsize=12];
p[label="6\\nПодключить услугу\\nи открыть лицевой счёт"];
s->c; c->x1; x1->d[label=" возможно"]; x1->o[label=" невозможно"]; d->x2; x2->e[label=" оборудование\\n нужно"]; x2->x3[label=" не нужно"]; e->x3; x3->p;
}}''')
# DFD
E_=f'shape=box,style="bold",fillcolor=white,{F},fontsize=11'
run('pr4_dfd',f'''digraph G{{ rankdir=TB; nodesep=0.5; ranksep=0.85; node[{F},fontsize=10.5]; edge[{F},fontsize=9];
ab[label="Абонент",shape=box,style=bold,width=1.3]; eq[label="Оборудование",shape=box,style=bold]; nal[label="Налоговые органы",shape=box,style=bold]; st[label="Органы статистики",shape=box,style=bold];
p1[label="1\\nПодключить\\nабонента",shape=box,style=rounded]; p2[label="2\\nПринять\\nплатёж",shape=box,style=rounded]; p3[label="3\\nТарифицировать\\nи списать",shape=box,style=rounded]; p4[label="4\\nСформировать\\nотчётность",shape=box,style=rounded];
d1[label="D1  Абоненты и договоры",shape=box3d,style=solid]; d2[label="D2  Лицевые счета",shape=box3d]; d3[label="D3  Факты услуг и списания",shape=box3d]; d4[label="D4  Тарифы",shape=box3d];
ab->p1[label="заявка"]; p1->ab[label="договор"]; p1->eq[label="заказ на установку"]; p1->d1[label="данные абонента\\nи договора"];
ab->p2[label="платёж"]; p2->d2[label="пополнение"];
eq->p3[label="факт услуги"]; d1->p3[label="подключённые\\nуслуги"]; d4->p3[label="тариф"]; p3->d3[label="факт, списание"]; d2->p3[label="остаток",dir=both];
d3->p4[label="списания"]; d2->p4[label="платежи, остаток"];
p4->ab[label="отчёт абоненту"]; p4->nal[label="налоговая отчётность"]; p4->st[label="статистическая\\nотчётность"];
}}''')
# ERD
def ent(n,pk,attrs):
    rows=''.join(f'<TR><TD ALIGN="LEFT">{a}</TD></TR>' for a in attrs)
    pkr=''.join(f'<TR><TD ALIGN="LEFT"><U>{a}</U></TD></TR>' for a in pk)
    body=pkr+'<TR><TD></TD></TR>'+rows if attrs else pkr
    return f'{n.replace(" ","_")}[label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2"><TR><TD><B>{n}</B></TD></TR><HR/>{pkr}<HR/>{rows}</TABLE>>];'
ents=[
('Абонент',['код_абонента (PK)'],['ФИО / наименование','тип','контакты']),
('Лицевой счёт',['код_счёта (PK)'],['код_абонента (FK)','остаток','дата_открытия']),
('Заявка',['код_заявки (PK)'],['код_абонента (FK)','дата','адрес','нужно_оборудование','статус']),
('Договор',['код_договора (PK)'],['код_абонента (FK)','код_заявки (FK)','номер','дата']),
('Услуга',['код_услуги (PK)'],['наименование','единица_измерения']),
('Тариф',['код_тарифа (PK)'],['код_услуги (FK)','цена','дата_начала','дата_окончания']),
('Подключение',['код_договора (PK,FK)','код_услуги (PK,FK)'],['дата_подключения','статус']),
('Оборудование',['код_оборудования (PK)'],['код_договора (FK)','тип','серийный_номер']),
('Факт услуги',['код_факта (PK)'],['код_договора (FK)','код_услуги (FK)','код_оборудования (FK)','дата_время','объём','стоимость']),
('Платёж',['код_платежа (PK)'],['код_счёта (FK)','дата','сумма']),
('Списание',['код_списания (PK)'],['код_счёта (FK)','код_факта (FK)','дата','сумма']),
]
nodes='\n'.join(ent(*e) for e in ents)
def ed(a,b,ident=False,l='1',r='N'):
    st='solid' if ident else 'dashed'
    return f'{a}->{b}[style={st},dir=both,arrowtail=tee,arrowhead=crow,taillabel="{l}",headlabel="{r}"];'
edges='\n'.join([ed('Абонент','Заявка'),ed('Абонент','Договор'),ed('Абонент','Лицевой_счёт'),ed('Заявка','Договор',l='1',r='0..1'),
 ed('Договор','Подключение',True),ed('Услуга','Подключение',True),ed('Услуга','Тариф'),ed('Договор','Оборудование'),
 ed('Подключение','Факт_услуги'),ed('Оборудование','Факт_услуги'),ed('Лицевой_счёт','Платёж'),ed('Лицевой_счёт','Списание'),ed('Факт_услуги','Списание',l='1',r='0..1')])
run('pr4_erd',f'''digraph G{{ rankdir=TB; nodesep=0.5; ranksep=0.7; node[shape=plain,{F},fontsize=10]; edge[{F},fontsize=9];
{nodes}
{edges}
}}''')
