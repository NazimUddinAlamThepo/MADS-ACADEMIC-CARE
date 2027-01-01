import sys,re,copy
_A=sys.argv[1:3]
a0=open('../ch7-board-sheets/addtop.py',encoding='utf-8').read(); sys.argv=['x','a','b','full']; exec(a0[:a0.index("PR = ('b'")]); MODE,DST=_A
import docx
from docx.shared import Cm
from data import T,src,BN
bn=lambda x:str(x).translate(BN)
d=docx.Document('../../sources/ch7-board-solution-source.docx'); b=d.element.body; k=list(b); W=lambda t:qn('w:'+t)
title,info,h2,box=k[0],k[1],k[2],k[4]; final=b.find(W('sectPr'))
def st(p,txts):
    for t,x in zip([t for t in p.iter(W('t'))],txts): t.text=x
st(title,['Board Question Sheet : কনিক — '+('টাইপভিত্তিক সমাধান' if MODE=='full' else 'টাইপভিত্তিক প্রশ্ন')])
st(info,['Higher Math 2nd Paper','অধ্যায় ৬ : কনিক','সকল বোর্ড (২০১৭ – ২০২৫)','Solve Sheet' if MODE=='full' else 'Question Sheet'])
for e in k:
    if e not in (title,info,final): b.remove(e)
put=lambda e:(final.addprevious(e),e)[1]
def H2(t):
    p=copy.deepcopy(h2); r=p.findall(W('r'))
    for x in r[1:]: p.remove(x)
    r[0].find(W('t')).text=' '+t; put(p)
def BOX(lines):
    t=copy.deepcopy(box); tc=t.find('.//'+W('tc')); pr=tc.find(W('p'))
    ps=tc.findall(W('p'))
    for p in ps: tc.remove(p)
    for l in lines:
        p=copy.deepcopy(pr)
        for c in list(p):
            if c.tag!=W('pPr'): p.remove(c)
        for c in P(f'<w:p>{segs(L(*l))}</w:p>'): p.append(c)
        tc.append(p)
    tp=t.find(W('tblPr')); tp.find(W('tblW')).set(W('w'),'5400')
    for g in t.iter(W('gridCol')): g.set(W('w'),'5400')
    for g in t.iter(W('tcW')): g.set(W('w'),'5400')
    put(t); put(P('<w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="0" w:line="80" w:lineRule="exact"/></w:pPr></w:p>'))
ZW=('t','\u200b')
def spl(parts):   # let long math wrap at ", "
    o=[]
    for p in parts:
        if isinstance(p,str) and p.startswith('$'):
            dep=0;cur='';i=0;s=p[1:]
            while i<len(s):
                c=s[i]; dep+=c in'({'; dep-=c in')}'
                if dep==0 and s[i:i+2]==', ': o+=['$'+cur,', ']; cur=''; i+=2; continue
                cur+=c; i+=1
            o.append('$'+cur)
        else: o.append(p)
    return o
def line(l,last,first):
    l=[l] if isinstance(l,str) else l
    it=L(*spl(l)); cont=(not first and isinstance(l[0],str) and l[0].startswith('$='))
    p=sol(([('b','সমাধান :  ')] if first else [])+it+[ZW],last)
    if cont: p.find(W('pPr')).find(W('ind')).set(W('left'),'480')
    return p
tot=0
def SM(p):
    for r in p.iter(W('rPr')):
        for t in('sz','szCs'):
            e=etree.SubElement(r,W(t)); e.set(W('val'),'18')
for i,(t,bx,subs) in enumerate(T,1):
    H2(f'টাইপ {bn(i)} : {t}'); BOX(bx); j=0
    for si,(sb,hint,qs) in enumerate(subs):
        if si: put(P(f'<w:p><w:pPr><w:pStyle w:val="Question"/><w:keepNext/></w:pPr>{trun("Case-")}</w:p>'))
        put(heading(sb))
        if MODE=='full': put(sol([('b','কৌশল :  ')]+L(*spl(hint))+[ZW]))
        for q,s,ls,an in qs:
            j+=1; tot+=1; pr=put(problem(bn(f'{i}.{j}'),spl(q),src(s)))
            if MODE!='full':
                pp=pr.find(W('pPr')); pp.remove(pp.find(W('keepNext'))); continue
            fg='@FIG' in ls; ls=[x for x in ls if x!='@FIG']
            for z,l in enumerate(ls): put(line(l,(1<z<len(ls)-3 or z==len(ls)-1) and not(fg and z==len(ls)-1),z==0))
            if fg:
                p=d.add_paragraph(); p.alignment=1; p.add_run().add_picture('fig.png',width=Cm(8.6)); put(p._p)
if MODE!='full':
    H2('উত্তরমালা')
    for i,(t,bx,subs) in enumerate(T,1):
        put(heading(f'টাইপ {bn(i)}')); j=0
        for g in subs:
            for q,s,ls,an in g[2]:
                j+=1; it=[('b',bn(f'{i}.{j}')+'\u2002')]
                for z,x in enumerate(an):
                    if z and not (isinstance(an[z-1],str) and re.match(r'\([iv]+\) $',an[z-1])): it.append(('t','; '))
                    it+=L(*spl([x] if isinstance(x,str) else x))
                p=sol(it+[ZW],True); pp=p.find(W('pPr')); ind=pp.find(W('ind')); ind.set(W('left'),'480'); ind.attrib.pop(W('firstLine')); ind.set(W('hanging'),'480'); SM(p); pp.find(W('spacing')).set(W('line'),'228'); pp.find(W('spacing')).set(W('before'),'0'); pp.find(W('spacing')).set(W('after'),'10'); put(p)
d.save(DST); print('problems',tot)
