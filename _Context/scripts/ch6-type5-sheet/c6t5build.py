# -*- coding: utf-8 -*-
# python c6t5build.py IN.docx OUT.docx full|q   : rewrites Type 5 of the Chapter 6 lecture sheet / reorders the questions-only sheet
import sys,re,copy,unicodedata,docx
from docx.shared import Cm
from lxml import etree
import engine as E
from engine import w,m,trun,omath
from c6t5 import G
src,out,mode=sys.argv[1:4]
BN='০১২৩৪৫৬৭৮৯'; bn=lambda n:''.join(BN[int(c)] for c in str(n))
d=docx.Document(src); body=d.element.body; B=list(body)
N=lambda s:unicodedata.normalize('NFC',s)
T=lambda e:N(''.join(t.text or '' for t in e.iter(w('t'))))
h5=next(i for i,e in enumerate(B) if T(e).strip().startswith(N('টাইপ ৫')))
pr=next(i for i in range(h5,len(B)) if T(B[i]).strip()==N('নিজে করো'))
bar=B[pr]
qs={}
for i in range(h5+1,pr):
    k=re.match(N(r'(উদাহরণ|প্রশ্ন) ৫\.([০-৯]+)'),T(B[i]))
    if k: qs[int(''.join(str(BN.index(c)) for c in k.group(2)))]=B[i]
assert sorted(qs)==list(range(1,40)) and sorted(o for g in G for o,_ in g[2])==list(range(1,40))
for e in B[h5+1:pr]: body.remove(e)
at=bar
def add(e): at.addprevious(e); return e
def para(left=120,before=10,after=24,keep=False,hang=0,shd=None):
    p=etree.Element(w('p')); pp=etree.SubElement(p,w('pPr'))
    etree.SubElement(pp,w('pStyle')).set(w('val'),'Question')
    if keep: etree.SubElement(pp,w('keepNext'))
    etree.SubElement(pp,w('keepLines'))
    if shd: 
        x=etree.SubElement(pp,w('shd')); x.set(w('val'),'clear'); x.set(w('color'),'auto'); x.set(w('fill'),shd)
    s=etree.SubElement(pp,w('spacing'))
    for a,v in (('before',before),('after',after),('line',252)): s.set(w(a),str(v))
    s.set(w('lineRule'),'auto')
    i=etree.SubElement(pp,w('ind')); i.set(w('left'),str(left+hang)); i.set(w('right'),'0')
    i.set(w('hanging') if hang else w('firstLine'),str(hang))
    return p
def seg(p,s,bold=False,color=None,sz=None):
    red=False; b=bold
    for t in re.split(r'(\[\[|\]\]|\*\*|\$[^$]*\$)',s):
        if not t: continue
        if t=='[[': red=True
        elif t==']]': red=False
        elif t=='**': b=not b
        elif t[0]=='$': p.append(omath(t[1:-1],'C00000' if red else color))
        else: p.append(trun(t,b or red,'C00000' if red else color,sz))
LBL=r'(L\.H\.S|R\.H\.S|\(প্রমাণিত\)|\(দেখানো হলো\))'
def line(p,ln):
    main,_,why=ln.partition('##'); main=main.strip()
    if '$' not in main and (not re.search('[\u0980-\u09ff]',re.sub(LBL,'',main))) and re.sub(LBL,'',main).strip():
        red=False
        for t in re.split(r'(\[\[|\]\]|…[^…]*$|'+LBL[1:-1]+')',main):
            if not t or not t.strip(): continue
            if t=='[[': red=True
            elif t==']]': red=False
            elif t[0]=='…': p.append(trun('  '+t))
            elif re.fullmatch(LBL,t):
                pre='  ' if t[0]=='(' else ''
                p.append(trun(pre+t+' ',t[0] in 'LR','1F3864' if t[0] in 'LR' else None))
            else: 
                if t.strip() in '=∴⇒': p.append(trun((' ' if len(p)>1 and p[-1].tag!=w('r') else '')+t.strip()+' '))
                else: p.append(omath(t.strip(),'C00000' if red else None))
    else:
        for t in re.split(LBL,main):
            if re.fullmatch(LBL,t or '') and t[0] in 'LR': p.append(trun(t,True,'1F3864'))
            elif t: seg(p,t)
    if why: 
        seg(p,'   ['+why.strip()+']',color='595959',sz=21)
def gbar(txt,before=160):
    p=copy.deepcopy(bar)
    for c in list(p):
        if c.tag!=w('pPr'): p.remove(c)
    pp=p.find(w('pPr')); pp.find(w('spacing')).set(w('before'),str(before)); pp.find(w('ind')).set(w('left'),'100')
    p.append(trun(txt,True,'C00000')); return p
def sect(cols):
    s=copy.deepcopy(body.find(w('sectPr')))
    setcont(s); c=s.find(w('cols'))
    if cols==2: c.set(w('num'),'2'); c.set(w('sep'),'1'); c.set(w('space'),'300')
    p=para(0,0,0); sp=p.find(w('pPr')).find(w('spacing')); sp.set(w('line'),'20'); sp.set(w('lineRule'),'exact'); sp.attrib.pop(w('after'))
    p.find(w('pPr')).append(s); return p
def setcont(s):
    if s.find(w('type')) is None:
        t=etree.Element(w('type')); t.set(w('val'),'continuous'); s.find(w('pgSz')).addprevious(t)
def table(widths,fill,dash,cells):
    tb=etree.Element(w('tbl')); tp=etree.SubElement(tb,w('tblPr'))
    x=etree.SubElement(tp,w('tblW')); x.set(w('w'),str(sum(widths))); x.set(w('type'),'dxa')
    etree.SubElement(tp,w('jc')).set(w('val'),'center')
    bd=etree.SubElement(tp,w('tblBorders'))
    for k in ('top','left','bottom','right')+(() if dash else('insideH','insideV')):
        z=etree.SubElement(bd,w(k))
        for a,v in (('val','dashed' if dash else 'single'),('sz','6'),('space','0'),('color','7F7F7F' if dash else '8FAADC')): z.set(w(a),v)
    etree.SubElement(tp,w('tblLayout')).set(w('type'),'fixed')
    cm=etree.SubElement(tp,w('tblCellMar'))
    for k,v in (('top',25),('left',110),('bottom',25),('right',110)):
        z=etree.SubElement(cm,w(k)); z.set(w('w'),str(v)); z.set(w('type'),'dxa')
    g=etree.SubElement(tb,w('tblGrid'))
    for v in widths: etree.SubElement(g,w('gridCol')).set(w('w'),str(v))
    for row in cells:
        tr=etree.SubElement(tb,w('tr')); etree.SubElement(etree.SubElement(tr,w('trPr')),w('cantSplit'))
        for j,c in enumerate(row):
            tc=etree.SubElement(tr,w('tc')); q=etree.SubElement(tc,w('tcPr'))
            z=etree.SubElement(q,w('tcW')); z.set(w('w'),str(widths[j])); z.set(w('type'),'dxa')
            if j==0 and fill:
                z=etree.SubElement(q,w('shd')); z.set(w('val'),'clear'); z.set(w('color'),'auto'); z.set(w('fill'),fill)
            etree.SubElement(q,w('vAlign')).set(w('val'),'center')
            for t in c:
                if not isinstance(t,str): tc.append(t); continue
                p=para(0,20,20); seg(p,t,bold=(j==0 and bool(fill))); tc.append(p)
    return tb
if mode=='full':
    add(gbar('৫.১  দরকারি সূত্র',60))
    add(table([2300,8698],'E2F0D9',False,[
     (['অনুপাতের সম্পর্ক'],[r'$tanθ=\frac{sinθ}{cosθ}$,    $cotθ=\frac{cosθ}{sinθ}$,    $secθ=\frac{1}{cosθ}$,    $cosecθ=\frac{1}{sinθ}$,    $tanθ cotθ=1$']),
     (['মূল তিন অভেদ'],[r'[[$sin^{2}θ+cos^{2}θ=1$]],     [[$sec^{2}θ-tan^{2}θ=1$]],     [[$cosec^{2}θ-cot^{2}θ=1$]]']),
     (['ঘুরিয়ে লিখলে'],[r'$1-sin^{2}θ=cos^{2}θ$,    $1-cos^{2}θ=sin^{2}θ$',r'$1+tan^{2}θ=sec^{2}θ$,    $1+cot^{2}θ=cosec^{2}θ$']),
     (['কোনটি ধনাত্মক'],[r'১ম চতুর্ভাগ: সব;    ২য়: $sin, cosec$;    ৩য়: $tan, cot$;    ৪র্থ: $cos, sec$']),
    ]))
    add(gbar('৫.২  প্রমাণ: মূল তিন অভেদ',120))
    tmp=d.add_paragraph(); tmp.add_run().add_picture('tri.png',width=Cm(3.9)); r=tmp.runs[0]._r; tmp._p.getparent().remove(tmp._p)
    fp=para(0,20,20); z=etree.SubElement(fp.find(w('pPr')),w('jc')); z.set(w('val'),'center'); fp.append(r)
    add(table([8498,2500],None,True,[([
     r'সমকোণী ত্রিভুজে লম্ব $=p$, ভূমি $=b$, অতিভুজ $=h$।   পিথাগোরাস: $p^{2}+b^{2}=h^{2}$ … (1)',
     r'(1) কে $h^{2}$ দিয়ে ভাগ:  $\frac{p^{2}}{h^{2}}+\frac{b^{2}}{h^{2}}=1$ ⇒ [[$sin^{2}θ+cos^{2}θ=1$]]',
     r'(1) কে $b^{2}$ দিয়ে ভাগ:  $\frac{p^{2}}{b^{2}}+1=\frac{h^{2}}{b^{2}}$ ⇒ $tan^{2}θ+1=sec^{2}θ$ ⇒ [[$sec^{2}θ-tan^{2}θ=1$]]',
     r'(1) কে $p^{2}$ দিয়ে ভাগ:  $1+\frac{b^{2}}{p^{2}}=\frac{h^{2}}{p^{2}}$ ⇒ $1+cot^{2}θ=cosec^{2}θ$ ⇒ [[$cosec^{2}θ-cot^{2}θ=1$]]'],[fp])]))
    add(sect(1))
n=0; mp={}
for gi,(title,tip,items) in enumerate(G):
    add(gbar(title,160 if gi else 40))
    if mode=='full':
        p=para(60,30,30,keep=True); p.find(w('pPr')).find(w('ind')).set(w('right'),'90'); p.append(trun('কৌশল :  ',True,'C55A11')); seg(p,tip); add(p)
    for o,txt in items:
        n+=1; mp[o]=n; q=qs[o]
        t=next(x for x in q.iter(w('t')) if '৫.' in (x.text or '')); a=t.text
        t.text=re.sub(r'৫\.[০-৯]+','৫.'+bn(n),a,count=1); assert t.text.count('৫.'+bn(n))==1
        if mode=='full': q.find(w('pPr')).find(w('ind')).set(w('right'),'70')
        else:
            for k in q.find(w('pPr')).findall(w('keepNext')): k.getparent().remove(k)
        add(q)
        if mode!='full': continue
        L=txt.strip().split('\n')
        prove=any('প্রমাণ কর:' in T(q) for _ in (0,))
        for i,ln in enumerate(L):
            kn=i<2 or i==len(L)-2 or ln.startswith('@') or ln.rstrip().endswith(':')
            lab=('প্রমাণ :  ' if prove else 'সমাধান :  ')
            if i==0 and ln.startswith('@'):
                p=para(120,10,24,keep=True); p.append(trun(lab.strip(),True,'1F3864')); add(p)
            if ln.startswith('@'):
                p=para(120,50,24,keep=True); seg(p,ln[1:],bold=True,color='1F3864'); add(p); continue
            p=para(480 if ln.startswith('=') else 120,keep=kn)
            if i==0: p.append(trun(lab,True,'1F3864'))
            line(p,ln); p.append(trun('\u200b')); add(p)
if mode=='full':
    add(sect(2)); setcont(body.find(w('sectPr')))
d.save(out); print('old->new',', '.join('%d→%d'%(k,mp[k]) for k in sorted(mp)))
