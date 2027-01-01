# -*- coding: utf-8 -*-
import docx,sys,re,copy,unicodedata
from lxml import etree
from docx.shared import Cm
from PIL import Image
import engine
engine.CMD.update({'angle':'∠','rightleftharpoons':'⇌','ll':'≪','propto':'∝','uparrow':'↑','downarrow':'↓','log':'log'})
from engine import Builder,w,trun
import engine as _e
def rich(p,s,bold=False,color=None):
    def fx(mm):
        x=mm.group(1)
        if '[[' not in x: return mm.group(0)
        a,r=x.split('[[',1); h,z=r.rsplit(']]',1)
        return ('$%s$'%a if a.strip() else a)+'[[$%s$]]'%h+('$%s$'%z if z.strip() else z)
    _e.rich(p,re.sub(r'\$([^$]*)\$',fx,s),bold,color)
NB=lambda s:s.replace('. বো. ','.\u00a0বো.\u00a0').replace(' ','\u00a0').replace(';\u00a0','; ').replace('-','\u2011')
import boxes
import importlib
CF=importlib.import_module(sys.argv[1]); D=CF.D
sheetmap=None
SMAP={}
BND=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
def stag(typ,x):
    q=SMAP.get((typ,x))
    return trun('  (শিট: T-%02d, প্রশ্ন %s)'%(typ,str(q[0]).translate(BND)),True,'404040') if q else None
N=lambda s:unicodedata.normalize('NFC',s or '')
d=docx.Document('template.docx');body=d.element.body;B=Builder(d)
for e in list(body)[2:-1]:body.remove(e)
sect=body[-1]
FULL=10998; BL='1F3864'
def el(t,p=None,**a):
    e=etree.Element(w(t)) if p is None else etree.SubElement(p,w(t))
    for k,v in a.items():e.set(w(k),str(v))
    return e
def put(x): sect.addprevious(x)
def rb(p,s):     # **bold** + rich
    for k,x in enumerate(s.split('**')):
        if x: rich(p,x,k%2==1)
def para(before=20,after=20,left=0,hang=0,jc=None,keep=False,lines=False):
    p=el('p');pp=el('pPr',p);el('pStyle',pp,val=B.T['L'].find(w('pPr')+'/'+w('pStyle')).get(w('val')))
    if keep:el('keepNext',pp)
    el('keepLines',pp)
    el('spacing',pp,before=before,after=after,line=252,lineRule='auto')
    i=el('ind',pp,left=left,right=0)
    i.set(w('hanging') if hang else w('firstLine'),str(hang))
    if jc:el('jc',pp,val=jc)
    return p
def line(s,**k): p=para(**k);rb(p,s);inline(p);return p
def inline(p):   # a paragraph holding only math would be centred by Word
    if not ''.join(t.text or '' for t in p.iter(w('t'))).strip(): p.append(trun('\u200b'))
def pic(f,cm,**k):
    t=d.add_paragraph();r=t.add_run();r.add_picture('fig/%s.png'%f,width=Cm(cm));p=para(jc='center',**k);p.append(r._r);t._p.getparent().remove(t._p);return p
def table(cols,border=None,fill=None,mar=(40,100,40,100)):
    t=el('tbl');tp=el('tblPr',t);el('tblW',tp,w=sum(cols),type='dxa');el('jc',tp,val='center')
    bd=el('tblBorders',tp)
    for s in ('top','left','bottom','right')+(('insideH','insideV') if border=='grid' else ()):
        el(s,bd,val='single' if border else 'nil',sz=6,space=0,color='8FAADC' if border=='grid' else (border or 'auto'))
    el('tblLayout',tp,type='fixed')
    cm=el('tblCellMar',tp)
    for s,v in zip(('top','left','bottom','right'),mar):el(s,cm,w=v,type='dxa')
    g=el('tblGrid',t)
    for c in cols:el('gridCol',g,w=c)
    return t
def row(t,cols,cells,fills=None,va='center'):
    r=el('tr',t);el('cantSplit',el('trPr',r))
    for k,(c,ps) in enumerate(zip(cols,cells)):
        tc=el('tc',r);q=el('tcPr',tc);el('tcW',q,w=c,type='dxa')
        if fills and fills[k]:el('shd',q,val='clear',color='auto',fill=fills[k])
        el('vAlign',q,val=va)
        for p in ps:tc.append(p)
def side(lines,f,cm):
    fw=int(cm*567)+200;cols=[FULL-fw,fw];t=table(cols,mar=(0,60,0,60))
    row(t,cols,[lines,[pic(f,cm,before=0,after=0)]]);return t
QB='DEEBF7'
n=0;typ=CF.START-1
for k,b in enumerate(D):
    c=b[0]
    if c=='H':
        typ+=1;n=0
        p=B.block(b)[0];o=p.find(w('pPr')).find(w('pageBreakBefore'))
        if o is not None:o.getparent().remove(o)
        put(p)
    elif c=='C':
        p=B.shell('SUB');rich(p,b[1],True,'C00000');pp=p.find(w('pPr'))
        if pp.find(w('keepNext')) is None:pp.find(w('pStyle')).addnext(el('keepNext'))
        put(p)
    elif c=='L':put(line(b[1],jc='center' if len(b)>2 else None,before=30,after=50,left=60))
    elif c=='F':put(side([line(x,before=20,after=30) for x in b[3]],b[1],b[2]));put(boxes.spacer(B))
    elif c=='IMG':put(pic(b[1],b[2],keep=True))
    elif c=='TABW':
        R=b[2];cols=b[1];nc=len(cols);hdr=b[3] if len(b)>3 else 'row'
        t=table(cols,border='grid',mar=(20,60,20,60))
        for i,r in enumerate(R):
            cells=[]
            for j,x in enumerate(r):
                p=para(jc='center',before=10,after=10,keep=i<len(R)-1);rich(p,x,i==0 or (hdr=='both' and j==0));inline(p);cells.append([p])
            row(t,cols,cells,[('D9E2F3' if i==0 or (hdr=='both' and j==0) else None) for j in range(nc)])
        put(t);put(boxes.spacer(B))
    elif c=='TIP':
        p=para(before=20,after=20);p.append(trun(b[2]+' :  ' if len(b)>2 else 'মনে রাখো :  ',True,'385723'));rb(p,b[1])
        t=table([FULL],border='70AD47',mar=(40,140,40,120));row(t,[FULL],[[p]],['E2F0D9']);put(t);put(boxes.spacer(B))
    elif c=='STEP':   # ('STEP', pal, title, [lines or ('T',cols,rows)], lesson)
        fill,bor,lab=boxes.PAL[b[1]]
        t=table([FULL],border=bor,mar=(50,140,50,140))
        h=para(before=20,after=20,keep=True);h.append(trun(b[2],True,lab,24))
        row(t,[FULL],[[h]],[fill])
        sb=[]
        for x in b[3]:
            if isinstance(x,tuple):
                cs=x[1];it=table(cs,border='grid',mar=(20,60,20,60))
                for i,r in enumerate(x[2]):
                    cells=[]
                    for j,v in enumerate(r):
                        p=para(jc='center',before=10,after=10);rich(p,v,i==0 or j==0);inline(p);cells.append([p])
                    row(it,cs,cells,[(fill if i==0 or j==0 else None) for j in range(len(cs))])
                sb.append(it);sb.append(para(before=0,after=0))
            else:sb.append(line(x,before=20,after=30))
        row(t,[FULL],[sb])
        if len(b)>4 and b[4]:
            p=para(before=20,after=20);p.append(trun('শিক্ষা  ➜  ',True,lab));rb(p,b[4])
            row(t,[FULL],[[p]],[fill])
        put(t);put(boxes.spacer(B))
    elif c=='BOX':
        ps=[line(x,jc='center',before=30,after=30) for x in b[2]];fill,bor,_=boxes.PAL[b[1]]
        t=table([FULL],border=bor,mar=(60,120,60,120));row(t,[FULL],[ps],[fill]);put(boxes.spacer(B));put(t);put(boxes.spacer(B))
    elif c in('TAB','TAB6'):
        R=b[1];nc=len(R[0]);cols=[2000,4298,2700,2000] if c=='TAB6' else [1400,1700,1700,6198] if nc==4 else [FULL-((FULL-900)//(nc-1))*(nc-1)]+[(FULL-900)//(nc-1)]*(nc-1)
        t=table(cols,border='grid',mar=(20,60,20,60))
        for i,r in enumerate(R):
            cells=[]
            for j,x in enumerate(r):
                p=para(jc='center',before=10,after=10,keep=i<len(R)-1);rich(p,x,i==0 or j==0);inline(p);cells.append([p])
            row(t,cols,cells,[('D9E2F3' if i==0 or ((nc>4 or c=='TAB6') and j==0) else None) for j in range(nc)])
        put(t);put(boxes.spacer(B))
    elif c in('DEF','FDEF'):
        L=b[1] if c=='DEF' else b[3]; W0=FULL if c=='DEF' else FULL-int(b[2]*567)-200
        a=2300 if c=='DEF' else 1750; cols=[a,W0-a]
        if c=='FDEF':cols+=[FULL-W0]
        t=table(cols,border='grid',mar=(25,110,25,110))
        for i,(h,x) in enumerate(L):
            ke=i<len(L)-1
            p=para(before=10,after=10,keep=ke);rich(p,h,True);inline(p)
            q=line(x,before=10,after=10,keep=ke); cells=[[p],[q]]
            if c=='FDEF':cells.append([pic(b[1],b[2],before=0,after=0)] if i==0 else [para()])
            row(t,cols,cells,['E2F0D9',None]+([None] if c=='FDEF' else []))
            if c=='FDEF':
                q_=t[-1][-1].find(w('tcPr')); v=el('vMerge'); 
                if i==0:v.set(w('val'),'restart')
                q_.find(w('tcW')).addnext(v)
        put(t);put(boxes.spacer(B))
    elif c=='PRF':
        fw=int(b[2]*567)+250 if b[1] else 0; cols=[FULL-fw]+([fw] if fw else [])
        t=table(cols,border='7F7F7F',mar=(50,140,50,120))
        for z in t.iter(w('top'),w('left'),w('bottom'),w('right')):
            if z.get(w('val'))=='single':z.set(w('val'),'dashed')
        row(t,cols,[[line(x,before=20,after=30) for x in b[3]]]+([[pic(b[1],b[2],before=0,after=0)]] if fw else []))
        put(t);put(boxes.spacer(B))
    elif c=='NOTE':
        p=para(before=20,after=20);p.append(trun('সাবধান :  ',True,'C00000'));rb(p,b[1])
        t=table([FULL],border='BF9000',mar=(40,140,40,120));row(t,[FULL],[[p]],['FFF2CC']);put(t);put(boxes.spacer(B))
    elif c=='REC':
        cols=[4700,FULL-4700];t=table(cols,border='grid',mar=(30,120,30,120))
        for i,r in enumerate(b[1]):
            cells=[]
            for x in r:
                p=para(before=10,after=10,keep=i<len(b[1])-1);rich(p,x,i==0);inline(p);cells.append([p])
            row(t,cols,cells,['D9E2F3']*2 if i==0 else None)
        put(t);put(boxes.spacer(B))
    elif c=='X':
        n+=1
        q=para(before=130,after=50,keep=True);pp=q.find(w('pPr'));pp.find(w('spacing')).addprevious(el('shd',val='clear',color='auto',fill=QB))
        q.append(trun('উদাহরণ %s : '%('%d.%d'%(typ,n)).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')),True,'C00000'));rich(q,b[1],True)
        if b[2]:q.append(trun('  [%s]'%NB(b[2]),True,BL))
        _s=stag(typ,b[1])
        if _s is not None:q.append(_s)
        put(q)
        ls=[]
        for i,x in enumerate(b[3]):
            p=para(before=10,after=30,left=0 if len(b)>4 else 120,keep=i<len(b[3])-1 or (len(b)<5 and D[k+1][0] in('TAB','IMG')))
            if i==0:p.append(trun('প্রমাণ :  ' if 'প্রমাণ কর:' in N(b[1]) else 'সমাধান :  ',True,BL))
            rb(p,x);inline(p);ls.append(p)
        if len(b)>4:put(side(ls,b[4],b[5]));put(boxes.spacer(B))
        else:
            for p in ls:put(p)
    elif c=='P':
        p=B.shell('SUB');p.append(trun('নিজে করো',True,'C00000',26));pp=p.find(w('pPr'))
        if pp.find(w('keepNext')) is None:pp.find(w('pStyle')).addnext(el('keepNext'))
        put(p)
        cols=[FULL-3400,3400];t=table(cols,border='grid',mar=(20,100,20,100))
        for i,(a,z) in enumerate(b[1],1):
            p=para(left=340,hang=340,before=10,after=10,keep=i<len(b[1]));p.append(trun('%s.  '%str(i).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')),True));rich(p,a)
            _s=stag(typ,a)
            if _s is not None:p.append(_s)
            r=para(before=10,after=10,jc='center');r.append(trun('উত্তর: ',True,BL));rich(r,z);row(t,cols,[[p],[r]],[None,'F2F2F2'])
        put(t);put(boxes.spacer(B))
ts=list(body[0].iter(w('t')));ts[0].text=CF.TITLE
for t in ts[1:]:t.text=''
for t in body[1].iter(w('t')):
    s=N(t.text)
    if 'Higher Math' in s:t.text=CF.HDR[0]
    elif 'অধ্যা' in s:t.text=CF.HDR[1]
    elif 'T-05' in s:t.text=CF.HDR[2]
    elif 'Solve' in s:t.text=s.replace('Solve','Lecture')
print([t.text for t in body[1].iter(w('t'))])
d.save(CF.OUT+'.docx')
