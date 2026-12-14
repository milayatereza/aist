import subprocess, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
# иконка актёра
fig=plt.figure(figsize=(0.6,0.9),dpi=200); ax=fig.add_axes([0,0,1,1]); ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1.5)
ax.add_patch(plt.Circle((0.5,1.25),0.16,fill=False,lw=1.6,ec='#222'))
for xs,ys in [([.5,.5],[1.09,.55]),([.2,.8],[.9,.9]),([.5,.25],[.55,.1]),([.5,.75],[.55,.1])]: ax.plot(xs,ys,color='#222',lw=1.6)
fig.savefig('diag/actor.png',transparent=True); plt.close(fig)
F='fontname="DejaVu Sans"'
def dot(name,src):
    open(f'diag/{name}.dot','w',encoding='utf-8').write(src)
    subprocess.run(['dot','-Tpng','-Gdpi=130',f'diag/{name}.dot','-o',f'diag/{name}.png'],check=True)
HEAD=f'digraph G{{ rankdir=LR; compound=true; newrank=true; nodesep=0.35; ranksep=0.9; node [{F} fontsize=11]; edge [{F} fontsize=9];\n'
def actor(i,l,ext=False):
    lab=("«система»\\n" if ext else "")+l
    return f'{i} [shape=none image="diag/actor.png" imagescale=false label="{lab}" labelloc=b width=0.7 height=1.1 fontsize=10];\n'
def uc(i,l): return f'{i} [shape=ellipse style=filled fillcolor="#fffde7" label="{l}"];\n'
ASSOC='arrowhead=none'
INC='style=dashed arrowhead=open label="«include»"'
EXT='style=dashed arrowhead=open label="«extend»"'
GEN='arrowhead=empty'
# 0 контекст
s=HEAD.replace('rankdir=LR','rankdir=LR')
s+='subgraph cluster_L{style=invis;'+actor('a1','Абонент')+actor('a1a','Физическое лицо')+actor('a1b','Юридическое лицо')+actor('a2','Менеджер по\\nподключению')+actor('a3','Инженер-\\nмонтажник')+actor('a4','Оператор\\nподдержки')+'}\n'
s+='sys [shape=box style="filled,bold" fillcolor="#e3f2fd" label="Биллинговая ИС\\nтелекоммуникационной\\nкомпании (БИС «Телеком»)" width=3 height=2.2 fontsize=13];\n'
s+='subgraph cluster_R{style=invis;'+actor('b1','Бухгалтер')+actor('b2','Администратор')+actor('e1','Оборудование сети',True)+actor('e2','Платёжный шлюз',True)+actor('e3','Налоговые органы',True)+actor('e4','Госстатистика',True)+'}\n'
s+='a1a->a1 [%s]; a1b->a1 [%s];\n'%(GEN,GEN)
for a in ['a1','a2','a3','a4']: s+=f'{a}->sys [{ASSOC}];\n'
for a in ['b1','b2','e1','e2','e3','e4']: s+=f'sys->{a} [{ASSOC}];\n'
s+='}'
dot('lr3_context',s)
# 1 заявки и договоры
s=HEAD+actor('a1','Абонент')+actor('a2','Менеджер по\\nподключению')+actor('a3','Инженер-\\nмонтажник')
s+='subgraph cluster_S{label="Подсистема «Заявки и договоры»" labeljust=l style=solid fontsize=12;\n'
for i,l in [('u1','Подать заявку\\nна подключение'),('u2','Зарегистрировать\\nзаявку'),('u3','Проверить техническую\\nвозможность'),('u4','Оформить заказ\\nна монтаж'),('u5','Выполнить\\nмонтаж\\nоборудования'),('u6','Заключить договор'),('u7','Назначить тариф'),('u8','Открыть\\nлицевой счёт')]: s+=uc(i,l)
s+='}\n'
s+=f'a1->u1 [{ASSOC}]; a2->u2 [{ASSOC}]; a2->u6 [{ASSOC}]; a3->u5 [{ASSOC}];\n'
s+=f'u1->u2 [{INC}]; u2->u3 [{INC}]; u4->u2 [{EXT} label="«extend»\\n[нужен монтаж]"]; u4->u5 [{INC}]; u6->u7 [{INC}]; u6->u8 [{INC}];\n}}'
dot('lr3_uc1',s)
# 2 счета, платежи, услуги
s=HEAD+actor('a1','Абонент')+actor('a4','Оператор\\nподдержки')+actor('e2','Платёжный шлюз',True)+actor('e1','Оборудование сети',True)
s+='subgraph cluster_S{label="Подсистемы «Лицевые счета и платежи», «Учёт и тарификация услуг»" labeljust=l fontsize=12;\n'
for i,l in [('u1','Пополнить\\nлицевой счёт'),('u2','Принять платёж'),('u3','Зачислить средства\\nна лицевой счёт'),('u4','Принять событие\\nоб услуге'),('u5','Рассчитать стоимость\\nуслуги'),('u6','Списать стоимость\\nс лицевого счёта'),('u7','Ограничить услуги\\nпри нулевом остатке'),('u8','Получить отчёт\\nоб услугах'),('u9','Сформировать отчёт'),('u10','Проверить остаток\\nна счёте')]: s+=uc(i,l)
s+='}\n'
s+=f'a1->u1 [{ASSOC}]; a1->u8 [{ASSOC}]; a4->u10 [{ASSOC}]; u2->e2 [{ASSOC}]; e1->u4 [{ASSOC}];\n'
s+=f'u1->u2 [{INC}]; u2->u3 [{INC}]; u4->u5 [{INC}]; u4->u6 [{INC}]; u7->u6 [{EXT} label="«extend»\\n[остаток ≤ 0]"]; u8->u9 [{INC}]; u10->u9 [{INC}];\n}}'
dot('lr3_uc2',s)
# 3 отчётность и администрирование
s=HEAD+actor('b1','Бухгалтер')+actor('b2','Администратор')+actor('e3','Налоговые органы',True)+actor('e4','Госстатистика',True)
s+='subgraph cluster_S{label="Подсистемы «Отчётность» и «Администрирование»" labeljust=l fontsize=12;\n'
for i,l in [('u1','Сформировать налоговую\\nотчётность'),('u2','Рассчитать налоговые\\nотчисления'),('u3','Сформировать отчётность\\nдля госстатистики'),('u4','Передать отчётность'),('u5','Управлять тарифами'),('u6','Управлять пользователями\\nи правами'),('u7','Просмотреть журнал\\nдействий')]: s+=uc(i,l)
s+='}\n'
s+=f'b1->u1 [{ASSOC}]; b1->u3 [{ASSOC}]; b2->u5 [{ASSOC}]; b2->u6 [{ASSOC}]; b2->u7 [{ASSOC}]; u4->e3 [{ASSOC}]; u4->e4 [{ASSOC}];\n'
s+=f'u1->u2 [{INC}]; u1->u4 [{INC}]; u3->u4 [{INC}];\n}}'
dot('lr3_uc3',s)
