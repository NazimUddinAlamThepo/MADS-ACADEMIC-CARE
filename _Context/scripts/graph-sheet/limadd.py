import copy,re,sys,docx
from docx.shared import Cm
from engine import w,m,trun,rich,omath,etree
from limfigs import E,inter
d=docx.Document(sys.argv[1]); body=d.element.body; b=list(body); tt=lambda e:''.join(t.text or '' for t in e.iter(w('t')))
BN='০১২৩৪৫৬৭৮৯'; bn=lambda n:''.join(BN[int(c)] for c in str(n))
hd={int(mm[1].translate(str.maketrans(BN,'0123456789'))):i for i,e in enumerate(b) if (mm:=re.match('উদাহরণ ৬\\.([০-৯]+) :',tt(e)))}
assert not [1 for e in b if re.search('৬\\.(১[৩-৯]|২[০-৯])',tt(e)) and not re.match('উদাহরণ ৬\\.',tt(e))]
assert 'sin2x' in ''.join(x.text or '' for x in b[hd[13]].iter() if x.tag in(w('t'),m('t'))) and hd[14]==hd[13]+7 and hd[15]==hd[14]+8
H,SL,IM,TB,GAP,CH=b[hd[13]],b[hd[13]+2],b[hd[13]+5],b[hd[13]+3],b[hd[13]+4],b[hd[15]+8]
assert tt(CH).strip()=='T-07 MCQ' and IM.find('.//'+w('drawing')) is not None
def shell(src,keep=None):
    p=copy.deepcopy(src)
    for c in list(p):
        if c.tag!=w('pPr'): p.remove(c)
    pr=p.find(w('pPr')); k=pr.find(w('keepNext'))
    if keep is False and k is not None: pr.remove(k)
    if keep and k is None: pr.insert(1,etree.Element(w('keepNext')))
    return p
def line(s,keep=False,bold=None):
    p=shell(SL,keep)
    if bold: p.append(trun(bold,True,'1F3864'))
    rich(p,s); p.append(trun('\u200b')); return p
def sub(s):   # part heading
    p=shell(SL,True); sp=p.find(w('pPr')).find(w('spacing')); sp.set(w('before'),'110'); sp.set(w('after'),'50')
    p.find(w('pPr')).find(w('ind')).set(w('left'),'0')
    shd=etree.Element(w('shd')); shd.set(w('val'),'clear'); shd.set(w('color'),'auto'); shd.set(w('fill'),'E2EFDA'); sp.addprevious(shd)
    for part in re.split(r'(\$[^$]*\$)',s):
        if part: p.append(omath(part[1:-1]) if part[0]=='$' else trun(part,True,'2E6B1F'))
    return p
def chap(s):
    p=shell(CH,True); r=copy.deepcopy(next(CH.iter(w('r')))); r.find(w('t')).text=s; p.append(r); return p
def img(f,cm,keep=False):
    p=d.add_paragraph(); p.add_run().add_picture('fig/'+f+'.png',width=Cm(cm)); r=p._p.find(w('r')); q=shell(IM,keep); q.append(r); body.remove(p._p); return q
def cellp(s,keep,just='center'):
    p=copy.deepcopy(TB.find('.//'+w('p')))
    for c in list(p):
        if c.tag!=w('pPr'): p.remove(c)
    k=p.find(w('pPr')).find(w('keepNext'))
    if not keep and k is not None: p.find(w('pPr')).remove(k)
    rich(p,s); p.append(trun('\u200b')); return p
def table(rows,first=1900,widths=None):
    n=len(rows[0]); t=copy.deepcopy(TB)
    for x in t.findall(w('tr')): t.remove(x)
    g=t.find(w('tblGrid')); [g.remove(x) for x in list(g)]
    W=widths or [first]+[(10998-first)//(n-1)]*(n-1); W[-1]+=10998-sum(W)
    for x in W: etree.SubElement(g,w('gridCol')).set(w('w'),str(x))
    for i,row in enumerate(rows):
        tr=etree.SubElement(t,w('tr')); etree.SubElement(etree.SubElement(tr,w('trPr')),w('cantSplit'))
        for j,v in enumerate(row):
            tc=etree.SubElement(tr,w('tc')); pr=etree.SubElement(tc,w('tcPr')); q=etree.SubElement(pr,w('tcW')); q.set(w('w'),str(W[j])); q.set(w('type'),'dxa')
            if i==0 or j==0: z=etree.SubElement(pr,w('shd')); z.set(w('val'),'clear'); z.set(w('color'),'auto'); z.set(w('fill'),'D9E2F3')
            etree.SubElement(pr,w('vAlign')).set(w('val'),'center'); tc.append(cellp(v,i<len(rows)-1))
    return t
def panels(k,caps):
    t=table([['','']]*2,widths=[5499,5499])
    for i,tc in enumerate(t.iter(w('tc'))):
        z=tc.find(w('tcPr')).find(w('shd'))
        if z is not None: tc.find(w('tcPr')).remove(z)
        for p in tc.findall(w('p')): tc.remove(p)
        p=cellp("",False); p.insert(1,trun('①②③④'[i]+'  ',True,'C00000')); rest=cellp(caps[i],False)
        for c in rest.findall('*')[1:]: p.append(c)
        tc.append(p); tc.append(img(f'{k}_s{i+1}',9.2))
    return t
gap=lambda:copy.deepcopy(GAP)
f2=lambda v:('%.2f'%v).rstrip('0').rstrip('.').replace('-0','-0') if abs(v)>5e-3 else '0'
mi=lambda s:s.replace('-','−')
dg=lambda v:'$'+('%.1f'%v).rstrip('0').rstrip('.')+'°$'
def vals(k,xs,extra=None):
    q=E[k]; names=[n.replace('\\','').replace('$','').replace('y=','').replace(' ','') for n in q['n']]
    rows=[['$x$']+[dg(x) for x in xs]]
    for n,fn in (extra or [])+list(zip(names,q['f'])): rows.append([f'${n}$']+[mi(f2(float(fn(x)))) for x in xs])
    return rows
def others(k,L):
    rows=[['limit','সমাধান $x$']]
    for lo,hi in L: rows.append([f'$[{lo}°, {hi}°]$',',  '.join(dg(v) for v in inter(E[k],lo,hi))])
    return table(rows,widths=[2600,8398])
import numpy as np
from limfigs import s as sn,c as cs
def block(k,pats,scale,rows,caps,gen,limh,limv,cut,check,oth,tail=()):
    o=[sub('ক.  limit ছাড়া আঁকি')]+[line(x) for x in pats]+[line(scale,True),rows,gap(),panels(k,caps),gap()]
    o+=[line(gen[0],True),img(k+'_gen',18.8)]+[line(x) for x in gen[1:]]
    o+=[sub('খ.  limit বসাই:  '+limh),line('limit এর দুই প্রান্তে খাড়া রেখা টানি;   মাঝের অংশটুকু রাখি, বাইরেরটুকু বাদ',True),img(k+'_lim',18.8)]+[line(x) for x in limv]+cut+check
    return o+[sub('গ.  অন্য limit দিলে (একই লেখ, শুধু খাড়া রেখা সরবে)'),others(k,oth),gap()]+list(tail)
five='$0°, 90°, 180°, 270°, 360°$'
# ---- general rule
rule=[chap('যেকোনো limit এ লেখ এঁকে সমাধানের নিয়ম'),
 line('দুই পাশকে আলাদা $y$ ধরি:   বাম পাশ $=$ ডান পাশ  ⇒  দুটি লেখ',bold='১.  '),
 line('পর্যায় $T$ বের করি;   $sin ax, cos ax$ এ $T=\\frac{360°}{a}$',bold='২.  '),
 line('একটি পর্যায়ে ৫টি বিন্দু বসাই:   $0, \\frac{T}{4}, \\frac{T}{2}, \\frac{3T}{4}, T$',True,bold='৩.  '),
 table([['$x$','$0$','$\\frac{T}{4}$','$\\frac{T}{2}$','$\\frac{3T}{4}$','$T$'],['$sin ax$','0','1','0','−1','0'],['$cos ax$','1','0','−1','0','1']]),gap(),
 line('বিন্দুগুলো মসৃণ বক্ররেখায় যোগ করি;   চূড়া গোল হবে, কোণা নয়',bold='৪.  '),
 line('একই নকশা ডানে ও বামে বারবার বসাই  ⇒  limit ছাড়া লেখ',bold='৫.  '),
 line('এক পর্যায়ের ছেদবিন্দু $+\\,nT$  ⇒  সব ছেদবিন্দু  $(n=0, ±1, ±2, …)$',bold='৬.  '),
 line('limit এর দুই প্রান্তে খাড়া রেখা টেনে মাঝের ছেদবিন্দু নিই;   $\\le$ হলে প্রান্ত ধরি,  $<$ হলে ধরি না',bold='৭.  ')]
# ---- 14 (new)
h=copy.deepcopy(H)
for c in list(h)[2:]: h.remove(c)
h.append(trun('লেখচিত্রের সাহায্যে সমাধান কর:  ',True)); h.append(omath('sinx=cosx;  [0\\le x\\le \\frac{π}{2}]')); h.append(trun('।  ',True))
last=[r for r in H.findall(w('r'))][-1]; z=copy.deepcopy(last); z.find(w('t')).text='[দি. বো. ১৫; ঢা. বো. ১৪, ১২, ০৯, ০৭; য. বো. ১৪, ১১; রা. বো. ১৩, ০৮; চ. বো. ১২, ০৯, ০৭; ব. বো. ১২, ০৯, ০৭; কু. বো. ০৯, ০৫]'; h.append(z)
q14=[h,line('$y=sinx$ ও $y=cosx$ এর লেখ আঁকি',bold='সমাধান :  ')]+block('q14',
 ['$y=sinx$:   $T=360°$;   '+five+' এ $y=0, 1, 0, -1, 0$','$y=cosx$:   $T=360°$;   '+five+' এ $y=1, 0, -1, 0, 1$'],
 'স্কেল:   $x$ অক্ষে ১ ঘর $=15°$;   $y$ অক্ষে ১০ ঘর $=1$',table(vals('q14',range(0,361,45)),1300),
 ['$y=sinx$ এর বিন্দু বসাই','মসৃণ বক্ররেখায় যোগ করি','এবার $y=cosx$ আঁকি','দুটি একসাথে;  ছেদবিন্দু থেকে $x$ অক্ষে লম্ব'],
 ['একই নকশা প্রতি $360°$ পরপর বসাই (নীল অংশ = একটি পর্যায়):','এক পর্যায়ে ছেদ:  $45°, 225°$;   ব্যবধান $180°$   ⇒   [[$x=45°+180°n$]]'],
 '$0\\le x\\le \\frac{π}{2}$   অর্থাৎ   $[0°, 90°]$',
 ['$n=0$:  $x=45°$  ✓;      $n=1$:  $225°>90°$  ✗;      $n=-1$:  $-135°<0°$  ✗'],
 [line('limit এর অংশটুকু বড় করে:   ১ ঘর $=3°$',True),table(vals('q14',range(0,91,15)),1300),gap(),img('q14_cut',11.5),line('ছেদবিন্দু $(45°, 0.71)$   ⇒   [[$x=\\frac{π}{4}$]]')],
 [line('যাচাই:  $sinx=cosx$  ⇒  $tanx=1$  ⇒  $x=\\frac{π}{4}$  ✓')],
 [(0,180),(0,360),(-180,180),(-360,0),(-180,360)])
# ---- 15
i=hd[13]; a=b[i:i+7]
q15=[a[0],a[1]]+block('q15',
 ['$y=sin2x$:   $T=\\frac{360°}{2}=180°$;   $0°, 45°, 90°, 135°, 180°$ এ $y=0, 1, 0, -1, 0$;   $360°$ তে দুইটি ঢেউ','$y=sinx$:   $T=360°$;   '+five+' এ $y=0, 1, 0, -1, 0$;   $360°$ তে একটি ঢেউ'],
 'স্কেল:   $x$ অক্ষে ১ ঘর $=15°$;   $y$ অক্ষে ১০ ঘর $=1$',table(vals('q15',[0,45,60,90,135,180,225,270,300,315,360]),1200),
 ['$y=sin2x$ এর বিন্দু বসাই','মসৃণ বক্ররেখায় যোগ করি','এবার $y=sinx$ আঁকি','দুটি একসাথে;  ছেদবিন্দু থেকে $x$ অক্ষে লম্ব'],
 ['একই নকশা প্রতি $360°$ পরপর বসাই (নীল অংশ = একটি পর্যায়):','এক পর্যায়ে ছেদ:  $0°, 60°, 180°, 300°$   ⇒   [[$x=180°n$]]   অথবা   [[$x=360°n±60°$]]'],
 '$0\\le x\\le 2π$   অর্থাৎ   $[0°, 360°]$',
 ['$x=180°n$:   $n=0, 1, 2$   ⇒   $0°, 180°, 360°$   (দুই প্রান্ত $0°$ ও $360°$ ধরা হলো, কারণ $\\le$)','$x=360°n±60°$:   $60°, 300°$','[[$x=0, \\frac{π}{3}, π, \\frac{5π}{3}, 2π$]]'],
 [a[5]],[a[2]],[(0,180),(-180,180),(-90,90),(0,540),(-360,0)])
# ---- 16
i=hd[14]; e=b[i:i+8]
q16=[e[0],e[1]]+block('q16',
 ['$y=5sinx+2cosx=\\sqrt{5^{2}+2^{2}}\\,sin(x+21.8°)=5.39\\,sin(x+21.8°)$;   $tan21.8°=\\frac{2}{5}$;   $T=360°$',
  '$sinx$ এর লেখ বামে $21.8°$ সরে:   সর্বোচ্চ $90°-21.8°=68.2°$,   সর্বনিম্ন $270°-21.8°=248.2°$,   $x$-ছেদ $158.2°, 338.2°$','$y=5$:   $x$ অক্ষের সমান্তরাল সরলরেখা'],
 'স্কেল:   $x$ অক্ষে ১ ঘর $=15°$;   $y$ অক্ষে ২ ঘর $=1$',
 table(vals('q16',E['q16']['p'][0],[('5sinx',lambda x:5*sn(x)),('2cosx',lambda x:2*cs(x))]),1750),
 ['$y=5sinx+2cosx$ এর বিন্দু বসাই','মসৃণ বক্ররেখায় যোগ করি','এবার $y=5$ আঁকি','দুটি একসাথে;  ছেদবিন্দু থেকে $x$ অক্ষে লম্ব'],
 ['একই নকশা প্রতি $360°$ পরপর বসাই (নীল অংশ = একটি পর্যায়):','এক পর্যায়ে ছেদ:  $46.4°, 90°$   ⇒   [[$x=360°n+46.4°$]]   অথবা   [[$x=360°n+90°$]]'],
 '$0°\\le x\\le 270°$',
 ['$n=0$:   $46.4°, 90°$  ✓;      $n=1$:   $406.4°, 450°>270°$  ✗;      $n=-1$:   $-313.6°, -270°<0°$  ✗','[[$x=46.4°, 90°$]]'],
 [e[6]],[e[2],e[3]],[(0,360),(-180,180),(-360,0),(0,720),(90,360)])
# ---- 17
i=hd[15]; g=b[i:i+8]
q17=[g[0],g[1],g[2]]+block('q17',
 ['$y=cos2x$:   $T=\\frac{360°}{2}=180°$;   $0°, 45°, 90°, 135°, 180°$ এ $y=1, 0, -1, 0, 1$','$y=sin2x$:   $T=180°$;   $0°, 45°, 90°, 135°, 180°$ এ $y=0, 1, 0, -1, 0$'],
 'স্কেল:   $x$ অক্ষে ১ ঘর $=7.5°$;   $y$ অক্ষে ১০ ঘর $=1$',table(vals('q17',np.arange(0,181,22.5)),1300),
 ['$y=cos2x$ এর বিন্দু বসাই','মসৃণ বক্ররেখায় যোগ করি','এবার $y=sin2x$ আঁকি','দুটি একসাথে;  ছেদবিন্দু থেকে $x$ অক্ষে লম্ব'],
 ['একই নকশা প্রতি $180°$ পরপর বসাই (নীল অংশ = একটি পর্যায়):','এক পর্যায়ে ছেদ:  $22.5°, 112.5°$;   ব্যবধান $90°$   ⇒   [[$x=22.5°+90°n$]]'],
 '$0\\le x\\le π$   অর্থাৎ   $[0°, 180°]$',
 ['$n=0$:  $22.5°$  ✓;      $n=1$:  $112.5°$  ✓;      $n=2$:  $202.5°>180°$  ✗','[[$x=\\frac{π}{8}, \\frac{5π}{8}$]]'],
 [g[6]],[g[3]],[(0,90),(0,360),(-180,180),(-90,90),(180,360)],
 [line('সরাসরি $y=cotx$ ও $y=2+tanx$ আঁকলেও একই $x$:   $x=0°, 90°, 180°$ এ লেখ বিচ্ছিন্ন (ডট রেখা)',True),img('q17_dir',18.8)])
for n in sorted((k for k in hd if k>=13),reverse=True):
    t=next(x for x in b[hd[n]].iter(w('t')) if '৬.'+bn(n) in (x.text or '')); t.text=t.text.replace('৬.'+bn(n),'৬.'+bn(n+1))
for x in b[hd[13]:hd[15]+8]: body.remove(x)
for x in rule+q14+q15+q16+q17: CH.addprevious(x)
for n,x in enumerate(body.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr'),1): x.set('id',str(n)); x.set('name',f'Picture {n}')
d.save(sys.argv[2]); print('removed',[len(a),len(e),len(g)],'examples',len(hd)+1)
