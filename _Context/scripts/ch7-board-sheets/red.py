import sys,json,re,docx,copy
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree
W=lambda t:qn('w:'+t); J=json.load(open('chg.json',encoding='utf-8')); inv={b:a for a,b in J['M'].items() if a!=b}; inv.update({'৫.১১':'৫.১২','৫.১২':'৫.১৩','৫.১৩':'৫.১৪','৫.১৪':'৫.১১'}); inv.update({b:None for b in J['add']}); NH={h.split('|',1)[1] for h in J['new']}
d=docx.Document(sys.argv[1]); tt=lambda e:''.join(x.text or '' for x in e.iter(W('t')))
def red(r):
    p=r.find(W('rPr'))
    if p is None: p=OxmlElement('w:rPr'); (r.insert(0,p) if r.tag==W('r') else r.find(qn('m:t')).addprevious(p))
    c=p.find(W('color'))
    if c is None:
        c=OxmlElement('w:color'); k=next((x for x in p if etree.QName(x).localname not in('rStyle','rFonts','b','bCs','i','iCs')),None)
        (k.addprevious(c) if k is not None else p.append(c))
    for a in list(c.attrib): del c.attrib[a]
    c.set(W('val'),'D00000')
n=h=0; ty=None; hint=False
for p in d.element.body.findall(W('p')):
    t=tt(p).strip()
    if t.startswith('টাইপ '): ty=t.split()[1]
    m=re.match('\u00a0([০-৯]+\\.[০-৯]+)\u00a0',tt(p))
    if m and m[1] in inv:
        rs=p.findall(W('r')); red(rs[0]); r=copy.deepcopy(rs[0])
        s=r.find(W('rPr')).find(W('shd')); r.find(W('rPr')).remove(s)
        for q in('sz','szCs'): r.find(W('rPr')).find(W(q)).set(W('val'),'17')
        r.find(W('t')).text=('  (আগে '+inv[m[1]]+')' if inv[m[1]] else '  (নতুন)'); p.append(r); n+=1
    elif t in NH and ty not in('১','৫'):
        for r in p.iter(W('r')): red(r)
        h+=1
    elif t.startswith('কৌশল') and ty not in('১','৫'):
        for r in list(p.iter(W('r')))+list(p.iter(qn('m:r'))): red(r)
print('red problems',n,'headings',h); d.save(sys.argv[2])
