import sys, copy
sys.argv = [sys.argv[0], 'full3.docx', 'full4.docx', 'full']
src = open('addtop.py', encoding='utf8').read().split('d = docx.Document(SRC)')[0]
exec(src)
from docx.oxml.ns import qn
Mt = '{http://schemas.openxmlformats.org/officeDocument/2006/math}t'
def t(e): return ''.join((x.text or '') for x in e.iter() if x.tag in (qn('w:t'), Mt))
d = docx.Document('full3.docx'); b = list(d.element.body)
i1 = [k for k, e in enumerate(b) if t(e).startswith('সমস্যা ৫.১ :')][0]
i2 = [k for k, e in enumerate(b) if t(e).startswith('সমস্যা ৫.২ :')][0]
i3 = [k for k, e in enumerate(b) if t(e).startswith('সমস্যা ৫.৩ :')][0]
assert i3 - i2 == 3
first = copy.deepcopy(b[i1 + 1])            # সমাধান : শর্ত: cos(α+β)=1 ⇒ α+β=2nπ ⇒ α=2nπ−β
l2 = sol(L('$sinα=sin(2nπ-β)=sin(-β)=-sinβ', ';   ', '$cosα=cos(2nπ-β)=cos(-β)=cosβ'))
l3 = sol(L('বামপক্ষ ', r'$=sinα cosecβ+cosα secβ=(-sinβ)·\f{1}{sinβ}+cosβ·\f{1}{cosβ}=-1+1=0', ' = ডানপক্ষ'), last=True)
for e in b[i2 + 1:i3]: e.getparent().remove(e)
b[i2].addnext(first); first.addnext(l2); l2.addnext(l3)
d.save('full4.docx'); print('5.2 replaced')
