"""Keep the user's own edit in the question sheet: 1.1 without '(i) sin930°'.  useredit.py FILE"""
import sys,re,docx
from docx.oxml.ns import qn
f=sys.argv[1]; d=docx.Document(f); tx=lambda e:''.join(t.text or '' for t in e.iter() if t.tag in(qn('w:t'),qn('m:t')))
p=next(p._p for p in d.paragraphs if re.match(r'\s*১\.১(?![০-৯])',tx(p._p)))
k=list(p); i=next(i for i,c in enumerate(k) if tx(c).endswith('(i) ')); m,n=k[i+1],k[i+2]
assert tx(m)=='sin930°' and tx(n).strip()=='(ii)'
t=[x for x in k[i].iter(qn('w:t'))][-1]; t.text=t.text.replace('(i) ',''); p.remove(m)
t=next(n.iter(qn('w:t'))); t.text=t.text.lstrip()
d.save(f); print(tx(p))
