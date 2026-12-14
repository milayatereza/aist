import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
plt.rcParams['font.family']='DejaVu Sans'
fig,ax=plt.subplots(figsize=(11,8.4)); ax.set_xlim(0,26); ax.set_ylim(0,20); ax.axis('off')
def box(x,y,w,h,t,fc='white',fs=9,bold=False,ls='-'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.25",fc=fc,ec='black',lw=1.2,ls=ls))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,weight='bold' if bold else 'normal')
def arrow(x1,y1,x2,y2,both=False):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='<->' if both else '->',lw=1.1,color='k',shrinkA=0,shrinkB=0))
ax.text(13,19.5,"Уровень клиентов",ha='center',fontsize=10,weight='bold')
for i,t in enumerate(["Кабинет пациента\nи представителя\n(веб, мобильный)","Кабинет врача","Кабинет администратора\nи специалиста по ИБ"]):
    box(1.2+8.4*i,16.6,7.4,2.3,t,'#eef2f7')
arrow(13,16.5,13,15.6,True)
box(1.2,14.4,23.6,1.1,"API-шлюз (TLS, ограничение запросов, проверка ролей)",'#dfe7f1',9.5,True)
ax.text(13,13.85,"Уровень сервисов Платформы",ha='center',fontsize=10,weight='bold')
sv=[("Сервис входа\n(адаптер ЕСИА)",1.2,11.0),("Сервис биометрической\nпроверки (адаптер ЕБС)",9.0,11.0),("Сервис\nсогласий",16.8,11.0),
("Сервис\nконсультаций\n(запись, видеосвязь, сроки)",1.2,7.4),("Сервис документов\n(заключения, УКЭП,\nпередача в МИС)",9.0,7.4),("Журнал\nидентификации\nи аудита",16.8,7.4)]
for t,x,y in sv: box(x,y,7.8,3.0,t,'white',9)
arrow(13,14.35,13,14.0)
ax.text(13,6.85,"Уровень данных",ha='center',fontsize=10,weight='bold')
box(1.2,3.6,11.0,2.6,"База данных PostgreSQL\n(учётные записи, записи на приём, консультации,\nсогласия, журнал, заключения)",'#eef2f7',9)
box(13.8,3.6,11.0,2.6,"Зашифрованное объектное хранилище\n(аудио- и видеозаписи, сообщения, изображения;\nсрок хранения один год)",'#eef2f7',9)
arrow(5,7.35,5,6.25); arrow(20,7.35,20,6.25); arrow(13,7.35,9,6.25); arrow(13,7.35,17,6.25)
ax.text(13,2.95,"Внешние системы",ha='center',fontsize=10,weight='bold')
for i,t in enumerate(["ЕСИА","ЕБС","МИС / ЭМК","Федеральный регистр\nи реестр","Средство УКЭП"]): box(0.6+5.0*i,0.5,4.6,2.0,t,'white',9,ls='--')
plt.savefig('diag/kp_arch.png',dpi=150,bbox_inches='tight'); plt.close()

fig,axs=plt.subplots(1,3,figsize=(12.5,6.6))
def screen(ax,title):
    ax.set_xlim(0,10); ax.set_ylim(0,20); ax.axis('off')
    ax.add_patch(Rectangle((0.2,0.2),9.6,19.6,fc='white',ec='black',lw=1.6))
    ax.add_patch(Rectangle((0.2,17.8),9.6,2.0,fc='#dfe7f1',ec='black',lw=1.2)); ax.text(5,18.8,title,ha='center',va='center',fontsize=9.5,weight='bold')
def btn(ax,y,t,fc='white',h=1.7,bold=False):
    ax.add_patch(FancyBboxPatch((1,y),8,h,boxstyle="round,pad=0.02,rounding_size=0.3",fc=fc,ec='black',lw=1.2)); ax.text(5,y+h/2,t,ha='center',va='center',fontsize=8.6,weight='bold' if bold else 'normal')
def txt(ax,y,t,fs=8.3,ha='left',x=1): ax.text(x,y,t,ha=ha,va='top',fontsize=fs)
a=axs[0]; screen(a,"Подтверждение личности")
txt(a,17.2,"Перед консультацией подтвердите\nличность. Основной способ — вход\nчерез Госуслуги (ЕСИА).")
btn(a,12.0,"Войти через Госуслуги (ЕСИА)",'#cfe0f5',bold=True)
a.plot([1,9],[10.8,10.8],'k',lw=0.8); txt(a,10.5,"Дополнительно, по желанию",8.5)
btn(a,7.6,"Подтвердить по лицу и голосу (ЕБС)")
txt(a,5.7,"Биометрия добровольна. Отказ не\nвлияет на доступ к консультации.",7.8)
txt(a,3.2,"Сведения о порядке идентификации\nи хранении материалов",7.8)
a=axs[1]; screen(a,"Согласие на биометрию")
txt(a,17.2,"Согласие на обработку\nбиометрических персональных данных",8.6)
a.add_patch(Rectangle((1,9.2),8,6.0,fc='#f6f6f6',ec='black',lw=0.8))
txt(a,15.0,"Оператор: название организации.\nЦель: подтверждение личности\nпри консультации. Образцы лица и\nголоса передаются в ЕБС и на\nПлатформе не хранятся. Согласие\nможно отозвать в любое время.",7.6,x=1.3)
a.add_patch(Rectangle((1,7.4),0.8,0.8,fc='white',ec='black',lw=1.0)); a.text(2.2,7.8,"Я согласен(на)",va='center',fontsize=8.4)
btn(a,4.4,"Подписать электронной подписью",'#cfe0f5',bold=True)
btn(a,1.8,"Отказаться и продолжить без биометрии",h=1.7)
a=axs[2]; screen(a,"Статус личности пациента")
txt(a,17.2,"Пациент: Иван И. (данные из ЕСИА)\nКонсультация № 000123",8.2)
rows=[("ЕСИА","подтверждена"),("Биометрия (ЕБС)","совпало, 14:02"),("Согласие на биометрию","действует"),("Законный представитель","не требуется")]
for i,(k,v) in enumerate(rows):
    y=13.2-i*2.3
    a.add_patch(Rectangle((1,y),8,1.9,fc='white',ec='black',lw=0.9)); a.text(1.3,y+0.95,k,va='center',fontsize=8); a.text(8.7,y+0.95,v,va='center',ha='right',fontsize=8,weight='bold')
txt(a,3.9,"Показ документа не требуется.\nРезультат записан в журнал.",7.8)
btn(a,0.7,"Начать консультацию",'#cfe0f5',h=1.9,bold=True)
plt.tight_layout(); plt.savefig('diag/kp_forms.png',dpi=150,bbox_inches='tight'); plt.close()
