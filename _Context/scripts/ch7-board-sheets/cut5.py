import sys,docx
from docx.oxml.ns import qn
d=docx.Document(sys.argv[1]); b=d.element.body; E=list(b)
tt=lambda e:''.join(x.text or '' for x in e.iter(qn('w:t'))).strip()
s=[k for k,e in enumerate(E) if tt(e).startswith('টাইপ ৫ :')][0]; z=[k for k,e in enumerate(E) if tt(e).startswith('টাইপ ৬ :')][0]
for k,e in enumerate(E):
    if k>1 and not s<=k<z and e.tag!=qn('w:sectPr'): b.remove(e)
c=b.find(qn('w:sectPr')).find(qn('w:cols')); c.set(qn('w:num'),'2'); c.set(qn('w:space'),'300'); c.set(qn('w:sep'),'1')
b.find(qn('w:sectPr')).find(qn('w:type')).set(qn('w:val'),'continuous')
d.save(sys.argv[2])
