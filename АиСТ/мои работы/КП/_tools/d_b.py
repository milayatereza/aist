import subprocess
F='fontname="DejaVu Sans"'
act='''digraph A{rankdir=TB; nodesep=0.4; ranksep=0.35; %s fontsize=11;
node[%s,fontsize=10.5,shape=box,style="rounded",margin="0.15,0.08"]; edge[%s,fontsize=10];
s[shape=circle,style=filled,fillcolor=black,label="",width=0.22];
a1[label="Пациент (или законный представитель)\\nвходит через ЕСИА"];
d1[shape=diamond,style="",label="Учётная запись\\nподтверждена?",margin="0.05,0.03"];
x1[label="Отказ во входе,\\nподсказка по подтверждению\\nучётной записи"];
a2[label="Платформа проверяет врача\\nи организацию по регистру и реестру"];
a3[label="Показ обязательной информации\\n(порядок идентификации, согласия,\\nместо хранения материалов)"];
d2[shape=diamond,style="",label="Пациент выбирает\\nбиометрию?",margin="0.05,0.03"];
a4[label="Оформление согласия\\nна биометрию (электронная подпись)"];
a5[label="Проверка по лицу и голосу\\nсредствами ЕБС"];
d3[shape=diamond,style="",label="Совпало?",margin="0.05,0.03"];
a6[label="Уровень «ЕСИА + биометрия»"];
a7[label="Уровень «ЕСИА»:\\nформальный контроль врачом\\nбез показа документа"];
a8[label="Запись в журнал идентификации:\\nспособ, результат, время, участник"];
a9[label="Допуск к консультации"];
e[shape=doublecircle,style=filled,fillcolor=black,label="",width=0.18];
s->a1->d1; d1->x1[label=" нет"]; d1->a2[label=" да"]; a2->a3->d2; d2->a4[label=" да"]; d2->a7[label=" нет"];
a4->a5->d3; d3->a6[label=" да"]; d3->a7[label=" нет или сбой"]; a6->a8; a7->a8; a8->a9->e;
x1->e[style=dashed];
}'''%(F,F,F)
open('diag/act.dot','w').write(act)
subprocess.run(['dot','-Tpng','-Gdpi=140','diag/act.dot','-o','diag/kp_activity.png'],check=True)
def ent(name,attrs):
    rows=''.join('<TR><TD ALIGN="LEFT">%s</TD></TR>'%a for a in attrs)
    return '%s[label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="2"><TR><TD BGCOLOR="#dfe7f1"><B>%s</B></TD></TR><HR/>%s</TABLE>>];'%(name,name.replace('_',' '),rows)
E={
'ORGANIZATION':['<U>id</U>','название','ОГРН','в реестре (да/нет)'],
'DOCTOR':['<U>id</U>','id_организации (FK)','№ в федеральном регистре','в регистре (да/нет)'],
'USER_ACCOUNT':['<U>id</U>','esia_oid','роль','статус'],
'PATIENT':['<U>id</U>','id_учётной записи (FK)','дата рождения'],
'GUARDIANSHIP':['<U>id</U>','id_пациента (FK)','id_представителя (FK)','основание, срок'],
'APPOINTMENT':['<U>id</U>','id_пациента (FK)','id_врача (FK)','форма, срок ответа'],
'CONSULTATION':['<U>id</U>','id_записи (FK)','режим (онлайн/отложенная)','начало, окончание'],
'IDENTIFICATION_EVENT':['<U>id</U>','id_консультации (FK)','id_участника (FK)','способ, результат','№ запроса ЕБС, время'],
'BIOMETRIC_CONSENT':['<U>id</U>','id_пациента (FK)','id_подписанта (FK)','дата согласия','дата отзыва','подпись (ЭП)'],
'CONCLUSION':['<U>id</U>','id_консультации (FK)','текст, id_ЭМК','подпись УКЭП'],
'MEDIA_RECORD':['<U>id</U>','id_консультации (FK)','тип','хранить до'],
'AUDIT_LOG':['<U>id</U>','id_пользователя (FK)','действие, объект','время'],
}
body='\n'.join(ent(k,v) for k,v in E.items())
rel=[('ORGANIZATION','DOCTOR','1','N'),('USER_ACCOUNT','PATIENT','1','1'),('PATIENT','GUARDIANSHIP','1','N'),('USER_ACCOUNT','GUARDIANSHIP','1','N'),
('PATIENT','APPOINTMENT','1','N'),('DOCTOR','APPOINTMENT','1','N'),('APPOINTMENT','CONSULTATION','1','1'),('CONSULTATION','IDENTIFICATION_EVENT','1','N'),
('PATIENT','BIOMETRIC_CONSENT','1','N'),('CONSULTATION','CONCLUSION','1','N'),('CONSULTATION','MEDIA_RECORD','1','N'),('USER_ACCOUNT','AUDIT_LOG','1','N'),('USER_ACCOUNT','DOCTOR','1','1')]
edges='\n'.join('%s->%s[taillabel="%s",headlabel="%s",arrowhead=none,labeldistance=1.6,fontsize=11];'%(a,b,x,y) for a,b,x,y in rel)
er='digraph ER{rankdir=LR; nodesep=0.45; ranksep=0.9; node[shape=plain,fontname="DejaVu Sans",fontsize=10.5]; edge[fontname="DejaVu Sans"];\n'+body+'\n'+edges+'\n}'
open('diag/er.dot','w').write(er)
subprocess.run(['dot','-Tpng','-Gdpi=140','diag/er.dot','-o','diag/kp_er.png'],check=True)
