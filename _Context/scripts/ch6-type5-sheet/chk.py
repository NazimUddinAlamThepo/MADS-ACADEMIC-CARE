# numeric check of every math step
import re, math, random, cmath
from c6t5 import G
import engine as E
def ev(nodes):
    """node list -> python expr"""
    out=[]; i=0
    def atom(s):
        if out and out[-1] not in '+-*(' : out.append('*')
        out.append(s)
    bar=[False]
    while i<len(nodes):
        n=nodes[i]; k=n[0]
        if k=='c':
            c=n[1]
            if c in ' ': i+=1; continue
            if c.isdigit():
                j=i; s=''
                while j<len(nodes) and nodes[j][0]=='c' and nodes[j][1].isdigit(): s+=nodes[j][1]; j+=1
                atom(s); i=j; continue
            if c in '+-': out.append(c); i+=1; continue
            if c in '×·': out.append('*'); i+=1; continue
            if c in '({': 
                if out and out[-1] not in '+-*(': out.append('*')
                out.append('('); i+=1; continue
            if c in ')}': 
                out.append(')'); i+=1; continue
            if c=='|':
                if not bar[0]: atom('abs('); out[-1]='abs('; out.append('('); 
                else: out.append('))')
                bar[0]=not bar[0]; i+=1; continue
            if c=='°': out.append('*DEG'); i+=1; continue
            if c.isalpha(): atom('V["%s"]'%c); i+=1; continue
            raise ValueError(c)
        if k=='g' or k=='d': atom('('+ev(n[1])+')')
        elif k=='f': atom('(('+ev(n[1])+')/('+ev(n[2])+'))')
        elif k=='rad': atom('math.sqrt('+ev(n[2])+')')
        elif k=='fn' or (k=='script' and n[1][0]=='fn'):
            name=n[1] if k=='fn' else n[1][1]; pw=None if k=='fn' else ev(n[2]); i+=1
            a=[]
            while i<len(nodes) and nodes[i][0]=='c' and nodes[i][1].isalpha(): a.append(nodes[i]); i+=1
            assert a,'noarg'
            s='F["%s"](%s)'%(name,ev(a)); atom('(%s**(%s))'%(s,pw) if pw else s); continue
        elif k=='script':
            b=n[1]
            if n[3]: s='V["%s%s"]'%(b[1],n[3][0][1])
            elif b==('c',')'):
                s=None
            else: s=ev([b])
            p=ev(n[2]) if n[2] else None
            if b==('c',')'): out.append(')**(%s)'%p)
            elif b==('c','}'): out.append(')**(%s)'%p)
            elif p: atom('(%s)**(%s)'%(s,p)); 
            else: atom(s)
        else: raise ValueError(k)
        i+=1
    return ''.join(out)
F=dict(sin=math.sin,cos=math.cos,tan=math.tan,cot=lambda x:1/math.tan(x),sec=lambda x:1/math.cos(x),cosec=lambda x:1/math.sin(x))
def val(tex,V):
    r=[]
    for s in ((tex,) if '±' not in tex else (tex.replace('±','+'),tex.replace('±','-'))):
        n,_=E.parse(s); r.append(eval(ev(n),{'F':F,'V':V,'math':math,'abs':abs,'DEG':math.pi/180}))
    return r
def solve(f,a,b):
    for _ in range(200):
        m=(a+b)/2
        if f(a)*f(m)<=0: b=m
        else: a=m
    return (a+b)/2
at=math.atan; ac=math.acos; asn=math.asin
def envs(o):
    a,b=1.7,0.8; t=0.63
    d=dict(θ=t,α=t,x=t,A=t,B=1.1,C=.4,a=a,b=b,n=3)
    d.update(s=math.sin(t)+math.cos(t),p=math.sin(t)*math.cos(t),k=(math.sin(t)*math.cos(t))**2)
    L=[d]
    if o==3: d['θ']=at(a/b)
    if o==2: d['θ']=ac(3/13**.5)
    if o==29: d['x']=ac(-.5); d['x']=2*math.pi-d['x']
    if o==37: d['α']=asn(b/a)
    if o==4: d['x']=1.9; d['θ']=ac(3.8/(1.9**2+1))
    if o==36: d['α']=at(3**-.5)
    if o==17: d['c']=a*math.cos(t)**2+b*math.sin(t)**2
    if o==38: d['θ']=0
    if o==20: L=[dict(d,α=ac(.5)),dict(d,α=math.pi/2)]
    if o==12: L=[dict(d,θ=at(1)),dict(d,θ=at(3**-.5))]
    if o==13: L=[dict(d,A=asn(.8)),dict(d,A=asn(-2/3))]
    if o==14: d['α']=asn(.6)
    if o==15: d['x']=1/math.cos(t)+math.tan(t)
    if o==19: d['α']=at(1/(2**.5+1))
    if o==16: d['A']=asn(((5**.5-1)/2)**.5)
    if o==24: d['e']=.6; d['θ']=at((1-.36)**.5)
    if o==25:
        A,B=.5,.9; s=-1/(1/math.sin(A)+1/math.sin(B)); r=-1/(1/math.tan(A)+1/math.tan(B))
        L=[dict(d,A=A,B=B,C=asn(s)),dict(d,A=A,B=B,C=at(r))]
    if o==23: d['x'],d['y']=math.cos(t),math.sin(t)
    if o==28: d['k']=3; 
    if o==28:
        k=1.5; k=2.5; f=lambda u:math.tan(k*u)-k*math.tan(u); th=next(solve(f,u/100,u/100+.01) for u in range(50,900) if f(u/100)*f(u/100+.01)<0 and abs(f(u/100))<2); d['k']=k; d['θ']=th
    if o==21: d['m']=math.tan(t)+math.sin(t); d['n']=math.tan(t)-math.sin(t)
    if o==18: 
        d['c']=a*math.cos(t)-b*math.sin(t); d['p']=a*math.sin(t)+b*math.cos(t); L=[d,dict(d,α=math.pi/2,q=1),dict(d,α=0,q=-1)]
    if o==22: d['θ']=asn((a*a-b*b)/(a*a+b*b)); d['p']=0
    if o==27:
        d.update(a1=1.2,b1=.7,a2=-.5,b2=2.1); d['c1']=-(1.2*math.sin(t)+.7*math.cos(t)); d['c2']=-(-.5*math.sin(t)+2.1*math.cos(t))
    if o==26: d['y']=t; d['p']=d['q']=math.cos(t)**2
    return L
tot=bad=skip=0
for g in G:
  for o,txt in g[2]:
    for V0 in [envs(o)]:
      prev=[None]*len(V0)
      hold=False
      for ln in txt.strip().split('\n'):
        if 'শর্ত থেকে' in ln or 'বসাই' in ln: hold=o in (24,)
        if ln.startswith(('সূত্র:','এখানে')) or ln.startswith('@(1)'): continue
        m0=ln.split('##')[0]
        m0=m0.replace('[[','').replace(']]','')
        if 'এ বসাই' in m0: pass
        segs=re.findall(r'\$([^$]*)\$',m0) if '$' in m0 else ([] if re.search('[\u0980-\u09ff]',re.sub(r'\((প্রমাণিত|দেখানো হলো)\)','',m0)) else [m0])
        isfrag='$' in m0
        for s in segs:
            s=re.sub(r'\((প্রমাণিত|দেখানো হলো)\)|L\.H\.S|R\.H\.S','',s); s=re.sub(r'….*','',s).strip(' ⇒∴')
            s=s.rstrip(' =')
            if not s: continue
            if re.search('[≠≤≥<>Σ]|, ',s) or '×b_{2}-(2)' in s or '×a_{1}-(1)' in s: skip+=1; continue
            cont=s.startswith('=') and not re.search(r'[LR]\.H\.S|প্রদত্ত রাশি|বসাই',m0) and not hold
            hold=False
            if isfrag and not cont and '=' not in s: continue
            # formula with generic letters
            parts=[p for p in s.split('=') if p.strip()]
            ok=False; info=[]
            newprev=list(prev)
            for vi,V in enumerate(V0):
                try: vs=[val(p,V) for p in parts]
                except Exception as e: info.append(repr(e)[:50]); continue
                ch=([prev[vi]] if cont and prev[vi] is not None else [])+vs
                r=all(min(abs(x-y) for x in ch[i] for y in ch[i+1])<1e-6*(1+abs(ch[i][0])) for i in range(len(ch)-1))
                newprev[vi]=vs[-1]
                ok|=r
                if not r: info.append([['%.4g'%q for q in z] for z in ch])
            if not(isfrag and not cont): prev=newprev
            elif re.match('শর্ত|দেওয়া',m0): prev=newprev
            tot+=1
            if not ok: bad+=1; print(o,'|',ln,'|',info)
print('checked',tot,'flagged',bad,'skipped',skip)
