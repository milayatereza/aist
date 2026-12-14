import subprocess
dot='''digraph G{
rankdir=LR; splines=true; nodesep=0.35; ranksep=0.9; fontname="DejaVu Sans"; fontsize=12;
node[fontname="DejaVu Sans",fontsize=11]; edge[fontname="DejaVu Sans",fontsize=10];
subgraph cluster_sys{label="Платформа телемедицинских консультаций"; style=solid; labeljust=c; fontsize=13;
 node[shape=ellipse,style=solid,width=2.6,height=0.7,margin="0.05,0.03"];
 login[label="Войти через ЕСИА"]; bio[label="Пройти биометрическую\\nпроверку (ЕБС)"]; cons[label="Дать или отозвать\\nсогласие на биометрию"];
 jour[label="Вести журнал\\nидентификации"]; book[label="Записаться\\nна консультацию"]; verify[label="Проверить врача\\nи организацию"];
 join[label="Провести\\nвидеоконсультацию"]; sla[label="Контролировать\\nсрок ответа"]; sign[label="Оформить заключение\\nс подписью УКЭП"]; store[label="Хранить записи\\nи материалы"];
 report[label="Сформировать выписку\\nдля разбора спора"]; roles[label="Управлять ролями\\nи доступом"]; rep[label="Действовать как\\nзаконный представитель"];
}
node[shape=box,style=solid,margin="0.15,0.1"];
pat[label="«actor»\\nПациент"]; doc[label="«actor»\\nВрач"]; adm[label="«actor»\\nАдминистратор"]; sec[label="«actor»\\nСпециалист по ИБ"]; lr[label="«actor»\\nЗаконный представитель"];
node[shape=box,style=dashed]; esia[label="«system»\\nЕСИА"]; ebs[label="«system»\\nЕБС"];
edge[arrowhead=none];
pat->login; pat->bio; pat->cons; pat->book;
lr->rep; lr->book;
doc->join; doc->sign;
adm->roles; adm->verify;
sec->report; sec->jour;
edge[arrowhead=open,style=dashed];
bio->login[label="«include»"]; book->login[label="«include»"]; bio->cons[label="«include»"]; bio->jour[label="«include»"]; book->verify[label="«include»"];
sla->join[label="«extend»"]; join->store[label="«include»"]; sign->store[label="«include»"]; report->jour[label="«include»"]; rep->login[label="«include»"];
edge[arrowhead=none,style=dotted]; login->esia; bio->ebs;
}'''
open('diag/uc.dot','w').write(dot)
subprocess.run(['dot','-Tpng','-Gdpi=130','diag/uc.dot','-o','diag/kp_usecase.png'],check=True)
