import subprocess,re
from docx import Document
d=Document('out/draft.docx')
items=[p.text.replace('\n',' ').strip() for p in d.paragraphs if p.style.style_id in ('Heading1','Heading2') or p.text.strip()=='ВВЕДЕНИЕ']
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo','out/draft.pdf'],capture_output=True,text=True).stdout).group(1))
lines={pg:[re.sub(r'\s+',' ',l).strip() for l in subprocess.run(['pdftotext','-f',str(pg),'-l',str(pg),'out/draft.pdf','-'],capture_output=True,text=True).stdout.split('\n')] for pg in range(3,n+1)}
pages={}
for it in items:
    key=re.sub(r'\s+',' ',it)[:25]
    for pg in range(3,n+1):
        if any(l.startswith(key) for l in lines[pg]): pages[it]=pg; break
    else: print('NOT FOUND',it)
open('toc_pages.txt','w',encoding='utf8').write(repr(pages))
for k,v in pages.items(): print(v,k[:60])
