import docx,sys
from docx.oxml.ns import qn
m='{http://schemas.openxmlformats.org/officeDocument/2006/math}'
def om(e):
  t=e.tag
  g=lambda n:''.join(om(c) for c in e.find(m+n)) if e.find(m+n) is not None else ''
  if t==m+'t' or t==qn('w:t'): return e.text or ''
  if t==m+'f': return '{'+g('num')+'}/{'+g('den')+'}'
  if t==m+'sSup': return g('e')+'^{'+g('sup')+'}'
  if t==m+'sSub': return g('e')+'_{'+g('sub')+'}'
  if t==m+'rad': return '√{'+g('e')+'}'
  if t==m+'d': return '('+''.join(om(c) for c in e if c.tag==m+'e')+')'
  if t==qn('w:tab'): return ' '
  return ''.join(om(c) for c in e)
b=docx.Document(sys.argv[1]).element.body; on=0
for i,e in enumerate(b):
  t=om(e)
  if 'টাইপ ১ :' in t[:12]: on=1
  if 'টাইপ ২ :' in t[:12]: break
  if on:
    k=e.tag.split('}')[1]; pr=e.find(qn('w:pPr')); ind=pr.find(qn('w:ind')) if pr is not None else None; sh=pr.find(qn('w:shd')) if pr is not None else None
    print(i,k,ind.get(qn('w:left')) if ind is not None else '-',sh.get(qn('w:fill')) if sh is not None else '','D' if e.findall('.//'+qn('w:drawing')) else '','|',t)
