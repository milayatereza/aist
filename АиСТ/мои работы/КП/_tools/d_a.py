import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(11.5,8.4)); ax.set_xlim(0,27); ax.set_ylim(-3.0,18.2); ax.axis('off')
W,H=4.1,2.0; DX=5.2; DY=3.3
bx=[(1.0+DX*i,13.4-DY*i) for i in range(5)]
names=["A1\nДопустить\nк консультации","A2\nПодтвердить\nличность","A3\nПровести\nконсультацию","A4\nОформить и\nподписать\nдокументы","A5\nХранить\nматериалы\nи вести аудит"]
for (x,y),n in zip(bx,names):
    ax.add_patch(Rectangle((x,y),W,H,fc='white',ec='black',lw=1.6))
    ax.text(x+W/2,y+H/2,n,ha='center',va='center',fontsize=8.8,weight='bold')
def poly(pts):
    xs,ys=zip(*pts); ax.plot(xs[:-1],ys[:-1],'k',lw=1.2,solid_capstyle='butt')
    ax.annotate("",xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>',lw=1.2,color='k',shrinkA=0,shrinkB=0))
def lab(x,y,t,ha='center',va='center',fs=8.6): ax.text(x,y,t,ha=ha,va=va,fontsize=fs,bbox=dict(fc='white',ec='none',pad=0.5))
for i in range(4):
    (xa,ya),(xb,yb)=bx[i],bx[i+1]; sx=xa+W+0.9
    poly([(xa+W,ya+1.0),(sx,ya+1.0),(sx,yb+1.0),(xb,yb+1.0)])
links=["Допущенный\nзапрос","Статус\nподтверждения\nличности","Данные\nконсультации","Подписанное\nзаключение"]
for i,t in enumerate(links):
    xa,ya=bx[i]; lab(xa+W+0.9,ya-0.95,t,fs=8.4)
x1,y1=bx[0]
poly([(0.1,y1+1.0),(x1,y1+1.0)]); lab(0.1,y1+1.7,"Запрос\nпациента",ha='left')
x2,y2=bx[1]; poly([(x2+W,y2+1.65),(x2+W+2.1,y2+1.65)]); lab(x2+W+0.1,y2+2.5,"Записи об\nидентификации\n(к A5)",ha='left',fs=8.2)
x4,y4=bx[3]; poly([(x4+W,y4+1.65),(x4+W+2.1,y4+1.65)]); lab(x4+W+0.1,y4+2.4,"Заключение\nпациенту",ha='left',fs=8.2)
x5,y5=bx[4]; poly([(x5+W,y5+1.0),(26.9,y5+1.0)]); lab(26.9,y5+1.7,"Выписки\nдля споров",ha='right',fs=8.2)
ctrl=["Приказ\n№ 193н","Законы\n№ 572-ФЗ,\n№ 152-ФЗ","Сроки по\nприказу № 193н","Закон № 63-ФЗ\n(УКЭП)","Политика ИБ,\nсроки хранения"]
for (x,y),c in zip(bx,ctrl):
    poly([(x+2.3,y+H+1.5),(x+2.3,y+H)]); lab(x+2.3,y+H+2.05,c,fs=8.4)
mech=["Администратор,\nПлатформа,\nфедеральный регистр","Платформа,\nЕСИА, ЕБС","Врач, пациент,\nвидеосвязь","Врач, МИС,\nсредство УКЭП","Платформа,\nспециалист по ИБ"]
for (x,y),m in zip(bx,mech):
    poly([(x+1.7,y-0.9),(x+1.7,y)]); lab(x+1.7,y-1.65,m,fs=8.2)
ax.text(0.1,-2.9,"Узел: A0   Название: «Телеконсультация с подтверждением личности участников (to-be)»",fontsize=9,ha='left')
plt.savefig('diag/kp_idef0.png',dpi=150,bbox_inches='tight'); plt.close()

fig,ax=plt.subplots(figsize=(11,8.6)); ax.set_xlim(0,26); ax.set_ylim(-3.0,19); ax.axis('off')
ll=[("Пациент",2.2),("Платформа",8.2),("ЕСИА",13.6),("ЕБС",18.6),("Журнал",23.6)]
X={n:x for n,x in ll}
for n,x in ll:
    ax.add_patch(Rectangle((x-1.5,17.4),3.0,1.3,fc='#eef2f7',ec='black',lw=1.2)); ax.text(x,18.05,n,ha='center',va='center',fontsize=9.5,weight='bold')
    ax.plot([x,x],[-1.1,17.4],color='gray',lw=0.9,ls='--')
def msg(a,b,y,t,ret=False):
    xa,xb=X[a],X[b]
    ax.annotate("",xy=(xb,y),xytext=(xa,y),arrowprops=dict(arrowstyle='->',lw=1.1,ls='--' if ret else '-',color='k',shrinkA=0,shrinkB=0))
    ax.text((xa+xb)/2,y+0.2,t,ha='center',va='bottom',fontsize=8.4)
y=16.4; D=1.2
seq=[("Пациент","Платформа","1: выбрать «Подтвердить по лицу и голосу»",False),
("Платформа","ЕСИА","2: проверить сессию и статус учётной записи",False),
("ЕСИА","Платформа","3: учётная запись подтверждена",True),
("Платформа","Пациент","4: показать условия и запросить согласие",True),
("Пациент","Платформа","5: подписать согласие электронной подписью",False),
("Платформа","Журнал","6: записать согласие",False),
("Платформа","ЕБС","7: запрос проверки (идентификатор сессии)",False),
("Пациент","ЕБС","8: изображение лица и запись голоса",False),
("ЕБС","Платформа","9: результат: совпало / не совпало / сбой",True)]
for a,b,t,r in seq:
    msg(a,b,y,t,r); y-=D
top=y+0.45; bot=-1.1
ax.add_patch(Rectangle((6.3,bot),19.0,top-bot,fc='none',ec='black',lw=1.1))
ax.add_patch(Rectangle((6.3,top-0.8),2.4,0.8,fc='white',ec='black',lw=1.1)); ax.text(7.5,top-0.4,"alt",ha='center',va='center',fontsize=9,weight='bold')
ax.text(9.0,top-0.4,"[совпало]",fontsize=8.6,va='center',style='italic')
y=top-1.6
msg("Платформа","Журнал",y,"10: записать результат, время, № запроса"); y-=D
msg("Платформа","Пациент",y,"11: допуск «ЕСИА + биометрия»",True); y-=D*0.75
ax.plot([6.3,25.3],[y+0.1,y+0.1],color='black',lw=1.0,ls='--')
ax.text(9.0,y-0.45,"[не совпало или сбой]",fontsize=8.6,va='center',style='italic'); y-=1.4
msg("Платформа","Журнал",y,"12: записать результат, время, № запроса"); y-=D
msg("Платформа","Пациент",y,"13: допуск «ЕСИА», врач проверяет без показа документа",True)
ax.text(0.2,-2.3,"Примечание: образцы лица и голоса передаются только в ЕБС; Платформа их не получает и не хранит.",fontsize=8.6,style='italic')
plt.savefig('diag/kp_sequence.png',dpi=150,bbox_inches='tight'); plt.close()
