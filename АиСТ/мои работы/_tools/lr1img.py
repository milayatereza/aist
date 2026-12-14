import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
def ph(path,title,lines):
    fig,ax=plt.subplots(figsize=(8,4.2)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,5.25)
    ax.add_patch(Rectangle((0.1,0.1),9.8,5.05,fill=False,ec='#555',ls='--',lw=1.5))
    ax.text(5,4.3,'МЕСТО ДЛЯ СКРИНШОТА',ha='center',fontsize=16,weight='bold',color='#555')
    ax.text(5,3.6,title,ha='center',fontsize=12,weight='bold')
    for i,l in enumerate(lines): ax.text(5,2.9-0.5*i,l,ha='center',fontsize=10.5,color='#333')
    fig.savefig(path,dpi=150,bbox_inches='tight'); plt.close(fig)
ph('diag/lr1_s1.png','Главная страница visual-paradigm.com',['Откройте сайт, сделайте скриншот страницы (клавиша PrtScn),','вставьте изображение вместо этой рамки.'])
ph('diag/lr1_s2.png','Страница загрузок Downloads, Community Edition',['Пункт «Get Community Edition (FREE for non-commercial use)»','и кнопка «Download Visual Paradigm Community Edition».'])
ph('diag/lr1_s3.png','Мастер установки / запуск программы',['Окно установщика и первое окно запуска Visual Paradigm.'])
ph('diag/lr1_s4.png','Диалог выбора рабочего пространства (Workspace)',['Флажок «Use this as the default and do not ask again».'])
# schematic main window
fig,ax=plt.subplots(figsize=(9,5.6)); ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,62)
def box(x,y,w,h,t,fc,fs=9,num=None):
    ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec='#222',lw=1))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,wrap=True)
    if num: ax.text(x+1,y+h-1.2,str(num),fontsize=10,weight='bold',color='#b00',va='top')
box(0,56,100,5,'Строка меню (Проект, Диаграмма, Представление, Инструменты, Моделирование, Окно, Помощь …)','#dde7f5',9,1)
box(0,50,100,5.5,'Панель инструментов (кнопки зависят от выбранного меню)','#e8f0dc',9,2)
box(0,6,5,43.5,'Diagram\nNav.\nModel\nExpl.\nProp.','#f3e3c8',7,3)
box(5.5,6,19,43.5,'Панель «Диаграммы» /\nнавигатор:\nUML-диаграммы,\nТребования,\nБазы данных,\nБизнес-процессы,\nПрочие','#f8ecd4',9,4)
box(25,6,50,43.5,'Область редактирования диаграммы\n(Diagram Editor)','#ffffff',11,5)
box(75.5,6,24.5,43.5,'Палитра элементов\nи связей выбранной\nдиаграммы','#f5dede',9,6)
box(0,0,100,5.5,'Нижние панели: Message Pane (сообщения), Description Pane (описание элемента)','#e6e6e6',9,7)
ax.text(50,-2.2,'Условная схема расположения элементов главного окна (не скриншот)',ha='center',fontsize=9,style='italic')
fig.savefig('diag/lr1_window.png',dpi=150,bbox_inches='tight'); plt.close(fig)
