import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(12,7.6)); ax.set_xlim(0,17.4); ax.set_ylim(-0.9,9.7); ax.axis('off')
W,H=2.4,1.3
bx=[(1.4+3.7*i,6.6-2.0*i) for i in range(4)]
names=["A1\nПодключить\nабонента","A2\nПринять\nплатёж","A3\nТарифицировать\nи списать","A4\nСформировать\nотчётность"]
for (x,y),n in zip(bx,names):
    ax.add_patch(Rectangle((x,y),W,H,fc='white',ec='black',lw=1.6))
    ax.text(x+W/2,y+H/2,n,ha='center',va='center',fontsize=9.5,weight='bold')
def poly(pts):
    xs,ys=zip(*pts); ax.plot(xs[:-1],ys[:-1],'k',lw=1.2,solid_capstyle='butt')
    ax.annotate("",xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='-|>',lw=1.2,color='k',shrinkA=0,shrinkB=0))
def lab(x,y,t,ha='center',va='center',fs=9.5): ax.text(x,y,t,ha=ha,va=va,fontsize=fs,bbox=dict(fc='white',ec='none',pad=0.8))
(x1,y1),(x2,y2),(x3,y3),(x4,y4)=bx
poly([(0.1,y1+0.65),(x1,y1+0.65)]); lab(0.1,y1+1.05,"Заявка\nабонента",ha='left')
poly([(0.6,y2+0.35),(x2,y2+0.35)]); lab(0.6,y2+0.05,"Платёж абонента",ha='left',va='top')
poly([(5.6,y3+0.3),(x3,y3+0.3)]); lab(5.6,y3+0.0,"Факты услуг (от оборудования)",ha='left',va='top',fs=9)
poly([(x1+W,y1+0.95),(4.6,y1+0.95),(4.6,y2+0.95),(x2,y2+0.95)]); lab(4.7,6.3,"Договор",ha='left')
poly([(x1+W,y1+0.35),(4.15,y1+0.35),(4.15,y3+1.1),(x3,y3+1.1)]); lab(4.25,4.15,"Подключённые\nуслуги",ha='left',fs=9)
poly([(x2+W,y2+0.95),(8.1,y2+0.95),(8.1,y3+0.7),(x3,y3+0.7)]); lab(7.6,y2+1.25,"Пополнение счёта",ha='left')
poly([(x2+W,y2+0.35),(12.2,y2+0.35),(12.2,y4+0.35),(x4,y4+0.35)]); lab(10.15,y2+0.75,"Сведения о\nплатежах",ha='left',fs=9)
poly([(x3+W,y3+0.65),(11.7,y3+0.65),(11.7,y4+0.95),(x4,y4+0.95)]); lab(11.25,y3+1.1,"Записи\nсписаний",ha='left',fs=8.5)
poly([(x4+W,y4+0.95),(16.9,y4+0.95)]); lab(16.9,y4+1.25,"Отчёт абоненту",ha='right',fs=9)
poly([(x4+W,y4+0.35),(16.9,y4+0.35)]); lab(16.9,y4+0.2,"Налоговая и\nстатистич.\nотчётность",ha='right',va='top',fs=9)
poly([(x1+0.6,8.9),(x1+0.6,y1+H)]); lab(x1+0.6,9.15,"Тарифы и условия",fs=9)
poly([(x1+1.8,8.5),(x1+1.8,y1+H)]); lab(x1+1.8,8.75,"Закон «О связи»",fs=9)
poly([(x2+1.2,6.9),(x2+1.2,y2+H)]); lab(x2+1.2,7.1,"Порядок приёма платежей",fs=9)
poly([(x3+1.2,5.9),(x3+1.2,y3+H)]); lab(x3+1.2,6.1,"Тарифы",fs=9)
poly([(x4+1.2,2.9),(x4+1.2,y4+H)]); lab(x4+1.2,3.1,"НК РФ, формы Росстата",fs=9)
poly([(x1+1.2,5.6),(x1+1.2,y1)]); lab(x1+1.2,5.38,"Оператор, технич. служба",fs=9)
poly([(x2+1.0,4.0),(x2+1.0,y2)]); lab(x2+1.1,4.2,"Бухгалтер,\nбиллинговая ИС",ha='left',fs=8.5)
poly([(x3+1.2,1.7),(x3+1.2,y3)]); lab(x3+1.2,1.3,"Биллинговая ИС,\nоборудование",fs=9)
poly([(x4+1.2,0.05),(x4+1.2,y4)]); lab(x4+1.2,-0.2,"Бухгалтер, биллинговая ИС",fs=9)
ax.text(0.1,-0.75,"Узел: A0   Название: «Предоставление телекоммуникационных услуг»",fontsize=9,ha='left')
plt.savefig('diag/pr4_idef0_a0.png',dpi=140,bbox_inches='tight'); plt.close()
