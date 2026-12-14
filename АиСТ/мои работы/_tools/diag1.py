import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(12,7)); ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
ax.add_patch(Rectangle((4,2.3),4,2.4,fill=False,lw=2))
ax.text(6,3.5,"Предоставление\nтелекоммуникационных\nуслуг абонентам",ha='center',va='center',fontsize=13,weight='bold')
ax.text(7.8,2.4,"A0",ha='right',fontsize=10)
def arr(x1,y1,x2,y2,t,tx,ty,ha='center'):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='-|>',lw=1.5))
    ax.text(tx,ty,t,ha=ha,va='center',fontsize=10)
for y,t in ((4.1,"Заявка абонента\nна подключение"),(3.5,"Платежи абонента\n(авансы)"),(2.9,"Факты оказания услуг\n(данные оборудования)")):
    arr(0.2,y,4,y,"",0,0); ax.text(0.2,y+0.28,t,fontsize=9.5,ha='left',va='center')
for x,t in ((4.8,"Тарифы и условия\nдоговора оферты"),(7.2,"Законодательство (НК РФ,\nФЗ «О связи»), лицензия")):
    arr(x,6.2 if x==4.8 else 5.7,x,4.7,"",0,0); ax.text(x,6.55 if x==4.8 else 6.05,t,fontsize=9.5,ha='center')
for y,t in ((4.1,"Подключённая услуга,\nустановленное оборудование"),(3.5,"Отчёт абоненту об услугах\nи остатке на счёте"),(2.9,"Налоговые отчисления и\nстатистическая отчётность")):
    arr(8,y,11.8,y,"",0,0); ax.text(11.8,y+0.3,t,fontsize=9.5,ha='right',va='center')
for x,t in ((4.8,"Сотрудники компании\n(операторы, бухгалтер)"),(7.2,"Биллинговая ИС и\nсетевое оборудование")):
    arr(x,0.8 if x==4.8 else 1.3,x,2.3,"",0,0); ax.text(x,0.45 if x==4.8 else 0.95,t,fontsize=9.5,ha='center')
plt.savefig('diag/pr1_idef0.png',dpi=150,bbox_inches='tight'); plt.close()
