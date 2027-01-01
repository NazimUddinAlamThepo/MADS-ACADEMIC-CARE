import sys,copy,docx
from docx.oxml.ns import qn
W=lambda t:qn('w:'+t); d=docx.Document(sys.argv[1]); b=d.element.body; f=b.find(W('sectPr'))
T=lambda e:''.join(x.text or '' for x in e.iter(W('t')))
h=[e for e in b if T(e).strip()=='উত্তরমালা'][0]; p=h.getprevious(); s=copy.deepcopy(f); p.find(W('pPr')).append(s)
c=f.find(W('cols')); c.set(W('num'),'3'); c.set(W('space'),'240'); d.save(sys.argv[1])
