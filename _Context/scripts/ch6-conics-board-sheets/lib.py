# Conic sheet engine: exact step-by-step solutions in the mini-markup of addtop.py
from fractions import Fraction as Fr
from math import isqrt
import re
BN=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
BD=dict(D='ঢাকা',R='রাজশাহী',C='কুমিল্লা',J='যশোর',T='চট্টগ্রাম',B='বরিশাল',S='সিলেট',N='দিনাজপুর',M='ময়মনসিংহ',X='বোর্ড')
def src(s): return '; '.join(f"{BD[k[0]]} ২০{k[1:].translate(BN)}" for k in s.split())
def n(v):
    v=Fr(v); s='-' if v<0 else ''; v=abs(v)
    return s+(str(v.numerator) if v.denominator==1 else r'\f{%d}{%d}'%(v.numerator,v.denominator))
def sf(k):
    o=1;i=2
    while i*i<=k:
        while k%(i*i)==0: k//=i*i; o*=i
        i+=1
    return o,k
def _rt(k):
    o,r=sf(k); return str(o) if r==1 else (('' if o==1 else str(o))+r'\s{%d}'%r)
def r(q):
    "square root of rational q, as the book writes it: sqrt(p)/sqrt(q)"
    q=Fr(q); a,b=_rt(q.numerator),_rt(q.denominator)
    oa,ra=sf(q.numerator); ob,rb=sf(q.denominator)
    g=__import__('math').gcd(oa,ob)
    a=(str(oa//g) if ra==1 else ('' if oa//g==1 else str(oa//g))+r'\s{%d}'%ra); b=(str(ob//g) if rb==1 else ('' if ob//g==1 else str(ob//g))+r'\s{%d}'%rb)
    return a if b=='1' else r'\f{%s}{%s}'%(a,b)
def rat(q):
    "rational root or None"
    q=Fr(q); a,b=isqrt(q.numerator),isqrt(q.denominator)
    return Fr(a,b) if a*a==q.numerator and b*b==q.denominator else None
def sh(v,h):
    h=Fr(h); return v if h==0 else (v+'-'+n(h) if h>0 else v+'+'+n(-h))
def par(s): return r'\p{'+s+'}' if r'\f' in s or r'\s' in s else '('+s+')'
def sq(v,h): return r'\u{%s}{2}'%(v if Fr(h)==0 else par(sh(v,h)))
def co(c): c=Fr(c); return '' if c==1 else '-' if c==-1 else n(c)
def poly(d):
    "d: dict term->coef"
    o=''
    for t in ('xx','xy','yy','x','y','1'):
        c=Fr(d.get(t,0))
        if c==0: continue
        m={'xx':r'\u{x}{2}','xy':'xy','yy':r'\u{y}{2}','x':'x','y':'y','1':''}[t]
        s=n(c) if t=='1' else co(c)+m
        o+=s if (s[0]=='-' or not o) else '+'+s
    return o or '0'
def add(a,b,k=1):
    o=dict(a)
    for t,c in b.items(): o[t]=Fr(o.get(t,0))+Fr(k)*Fr(c)
    return o
def prim(d):
    from math import gcd
    v=[Fr(c) for c in d.values() if c]; L=1
    for c in v: L=L*c.denominator//gcd(L,c.denominator)
    g=0
    for c in v: g=gcd(g,abs(int(c*L)))
    k=Fr(L,g); f=next(Fr(d[t]) for t in('xx','xy','yy','x','y') if d.get(t))
    if f<0: k=-k
    return {t:Fr(c)*k for t,c in d.items()}
def lin(a,b,c): return poly({'x':a,'y':b,'1':c})
def linp(a,b,c): return poly(prim({'x':a,'y':b,'1':c}))+'=0'
def pt(x,y,nm=''):
    s=n(x)+', '+n(y); return nm+(par(s))
def pm(c,q2,v):
    "v-c=+-sqrt(q2) -> (lines, [val strings])"
    c=Fr(c); k=rat(q2)
    if k is not None: return [n(c+k),n(c-k)]
    return [ (n(c) if c else '')+('+' if c else '')+r(q2), (n(c) if c else '')+'-'+r(q2)]
def grp(A,D,v,h2=None):
    "A(v^2 + (D/A) v [+ h^2])"
    A,D=Fr(A),Fr(D); m=D/A
    if D==0: return co(A)+r'\u{%s}{2}'%v
    s=r'\u{%s}{2}'%v+('' if m<0 else '+')+co(m)+v
    if h2 is not None: s+='+'+n(h2)
    return s if A==1 else co(A)+par(s)
def j(a,b): return a+(b if b[0]=='-' else '+'+b)
def sm(*v):
    o=''
    for x in v:
        if Fr(x)==0 and o: continue
        s=n(x); o+=s if not o or s[0]=='-' else '+'+s
    return o

# ---------------- central conics ----------------
def std(A,C,D,E,F,asks,given=None,show=''):
    """A x^2+C y^2+D x+E y+F=0 ; returns (lines, answers)"""
    A,C,D,E,F=map(Fr,(A,C,D,E,F)); h,k=-D/(2*A),-E/(2*C); K=A*h*h+C*k*k-F
    o=[['প্রদত্ত সমীকরণ:  ','$'+(given or poly({'xx':A,'yy':C,'x':D,'y':E,'1':F})+'=0')]]
    if D or E:
        o.append('$⇒'+j(grp(A,D,'x'),grp(C,E,'y'))+'='+n(-F))
        o.append('$⇒'+j(grp(A,D,'x',h*h),grp(C,E,'y',k*k))+'='+sm(-F,A*h*h,C*k*k))
        o.append('$⇒'+j(co(A)+sq('x',h),co(C)+sq('y',k))+'='+n(K))
    elif given is None or '=1' not in given: 
        if F!=-K or True:
            l='$⇒'+j(co(A)+sq('x',0),co(C)+sq('y',0))+'='+n(K)
            if l[2:]!=(given or ''): o.append(l)
    a2,b2=K/A,K/C; ell=a2>0 and b2>0
    fx,fy=r'\f{%s}{%s}'%(sq('x',h),n(abs(a2))),r'\f{%s}{%s}'%(sq('y',k),n(abs(b2)))
    if abs(a2).denominator>1: fx=r'\f{%s}{\f{%d}{%d}}'%(sq('x',h),abs(a2).numerator,a2.denominator)
    hz=a2>0
    eq=(fx+'+'+fy if ell else fx+'-'+fy if hz else fy+'-'+fx)+'=1'
    if given!=eq: o.append('$⇒'+eq)
    a2,b2=abs(a2),abs(b2)
    return fin(ell,hz,a2,b2,h,k,asks,o,show)
def fin(ell,hz,a2,b2,h,k,asks,o,show=''):
    X,Y=('x','y') if h==0==k else ('X','Y'); ans=[]
    if X=='X': o.append('$X='+sh('x',h)+', Y='+sh('y',k)+r' ধরি'.replace(' ধরি','') ); o[-1]=[o[-1],' ধরি']
    form=r'\f{\u{%s}{2}}{\u{a}{2}}'%X,r'\f{\u{%s}{2}}{\u{b}{2}}'%Y
    f=form[0]+'+'+form[1] if ell else form[0]+'-'+form[1] if hz else form[1]+'-'+form[0]
    o.append(['এটি ','$'+f+'=1',' আকারের '+('উপবৃত্ত' if ell else 'অধিবৃত্ত')])
    aa,bb=r(a2),r(b2)
    o.append([r'$\u{a}{2}='+n(a2)+r', \u{b}{2}='+n(b2)])
    o.append(['$∴a='+aa+', b='+bb]+([('   (','t')[0],'$'+('a>b' if a2>b2 else 'a<b'),')'] if ell else []))
    if ell: big=a2>b2
    else: big=hz
    M2,m2=(a2,b2) if big else (b2,a2); M,m=('a','b') if big else ('b','a')
    V,cv,w,cw=(X,h,'x',k) if big else (Y,k,'y',h); ow='y' if w=='x' else 'x'; OW=Y if big else X
    e2=1-m2/M2 if ell else 1+m2/M2
    need=set(asks)&{'e','foci','dir','LE','dist','foot','fd','zz'}
    if 'nature' in asks or 'show' in asks:
        o.append('∴ কনিকটি একটি '+('উপবৃত্ত' if ell else 'অধিবৃত্ত')+('  (দেখানো হলো)' if 'show' in asks else '')); ans.append('উপবৃত্ত' if ell else 'অধিবৃত্ত')
    def point(nm,q2,lab,val):
        "points (+-q along axis)"
        o.append([nm+'  ',f'$({X}, {Y})='+('(±%s, 0)'%lab if big else '(0, ±%s)'%lab)])
        v=pm(cv,q2,w)
        if X=='x':
            s=('(±%s, 0)' if big else '(0, ±%s)')%r(q2); s=s if r'\f' not in s and r'\s' not in s else r'\p{'+s[1:-1]+'}'
            o.append(['∴ '+nm+'  ','$'+s]); ans.append('$'+s); return
        o.append('$'+V+'=±'+r(q2)+'⇒'+sh(w,cv)+'=±'+r(q2)) if cv else None
        o.append('$'+('∴' if cv else '')+w+'='+(v[0]+', '+v[1] if rat(q2) is not None else (n(cv) if cv else '')+'±'+r(q2)))
        o.append('$'+OW+'=0⇒'+ow+'='+n(cw))
        ps=[(x+', '+n(cw)) if big else (n(cw)+', '+x) for x in v]; ps=[par(p) for p in ps]
        o.append(['∴ '+nm+'  ','$'+ps[0],' ও ','$'+ps[1]]); ans.append('$'+ps[0]); ans.append('$'+ps[1])
    def line(nm,q2,lab):
        v=pm(cv,q2,w)
        o.append([nm+'  ','$'+V+'=±'+lab])
        if cv: o.append('$⇒'+sh(w,cv)+'=±'+r(q2))
        k_=rat(q2)
        if k_ is not None:
            s=[linp(*((1,0,-(cv+t)) if w=='x' else (0,1,-(cv+t)))) for t in (k_,-k_)]
            if cv: o.append('$⇒'+w+'='+v[0]+', '+v[1])
            else: o.append('$⇒'+w+'=±'+r(q2))
            o.append(['∴ '+nm+'  ','$'+s[0],' ও ','$'+s[1]]); ans.append('$'+s[0]+', '+s[1])
        else:
            s=w+'='+(n(cv) if cv else '')+'±'+r(q2); o.append(['∴ '+nm+'  ','$'+s]); ans.append('$'+s)
    if need:
        o.append(['উৎকেন্দ্রিকতা  ',r'$e=\s{1%s\f{\u{%s}{2}}{\u{%s}{2}}}'%('-' if ell else '+',m,M)])
        t=m2/M2
        if m2.denominator==1==M2.denominator: o.append(r'$=\s{1%s\f{%s}{%s}}'%('-' if ell else '+',n(m2),n(M2)))
        else: o.append(r'$=\s{1%s%s÷%s}'%('-' if ell else '+',n(m2),n(M2))); 
        if rat(e2) is None or True: 
            if r(e2)!=n(e2): 
                l=r'$=\s{%s}'%n(e2)
                if l!='$='+r(e2): o.append(l)
            o.append('$='+r(e2))
        if 'e' in asks: ans.append('$e='+r(e2))
    c2=M2*e2; z2=M2/e2
    if set(asks)&{'foci','LE','dist'}:
        o.append(f'${M}e='+r(M2)+('·' )+r(e2)); o.append('$='+r(c2))
    if 'cent' in asks:
        o.append(['কেন্দ্র  ','$(X, Y)=(0, 0)']); o.append(['∴ কেন্দ্র  ','$'+pt(h,k)]); ans.append('$'+pt(h,k))
    if 'vert' in asks: point('শীর্ষবিন্দু',M2,M,0)
    if 'foci' in asks: point('উপকেন্দ্র',c2,M+'e',0)
    if 'dist' in asks:
        o.append(['উপকেন্দ্রদ্বয়ের দূরত্ব ',f'$=2{M}e']); o.append(['$=2·'+r(c2)]); o.append(['$='+r(4*c2),' একক']); ans.append('$'+r(4*c2))
    if 'LL' in asks:
        L2=4*m2*m2/M2
        o.append(['উপকেন্দ্রিক লম্বের দৈর্ঘ্য ',r'$=\f{2\u{%s}{2}}{%s}'%(m,M)])
        o.append(r'$=\f{2×%s}{%s}'%(n(m2),r(M2)) if r'\f' not in r(M2)+n(m2) else '$=2×%s÷%s'%(n(m2),r(M2))); o.append(['$='+r(L2),' একক']); ans.append('$'+r(L2))
    if 'LE' in asks: line('উপকেন্দ্রিক লম্বের সমীকরণ',c2,M+'e')
    if set(asks)&{'dir','foot'}:
        o.append(r'$\f{%s}{e}='%M+r(M2)+'÷'+r(e2)); o.append('$='+r(z2))
    if 'dir' in asks: line('নিয়ামকের সমীকরণ',z2,r'\f{%s}{e}'%M)
    if 'foot' in asks: point('নিয়ামকের পাদবিন্দু',z2,r'\f{%s}{e}'%M,0)
    if 'asym' in asks:
        s2=b2/a2; o.append(['অসীমতট  ','$'+Y+r'=±\f{b}{a}'+X])
        if h or k: o.append('$⇒'+sh('y',k)+'=±'+r(s2)+par(sh('x',h)))
        else: o.append('$⇒y=±'+r(s2)+'x')
        t=rat(s2)
        if t is not None:
            L=[linp(t,-1,k-t*h),linp(t,1,-k-t*h)]; o.append(['∴ অসীমতটদ্বয়  ','$'+L[0],' ও ','$'+L[1]]); ans.append('$'+L[0]+', '+L[1])
        else: ans.append(o[-1].replace('⇒',''))
    if 'axes' in asks:
        if ell: l=[('বৃহৎ অক্ষের দৈর্ঘ্য ',M,M2),('ক্ষুদ্র অক্ষের দৈর্ঘ্য ',m,m2)]
        else: l=[('আড় অক্ষের দৈর্ঘ্য ',M,M2),('অনুবন্ধী অক্ষের দৈর্ঘ্য ',m,m2)]
        for q,s,t in l: o.append([q,'$=2'+s+'='+r(4*t),' একক']); ans.append('$'+r(4*t))
    if 'majlen' in asks: o.append(['বৃহৎ অক্ষের দৈর্ঘ্য ','$=2'+M+'='+r(4*M2),' একক']); ans.append('$'+r(4*M2))
    if 'fd' in asks:
        o.append(['উপকেন্দ্র ও অনুরূপ নিয়ামকের দূরত্ব ',r'$=\f{%s}{e}-%se'%(M,M)]); o.append('$='+r(z2)+'-'+r(c2))
        d2=z2+c2-2*M2; o.append(['$='+r(d2),' একক']); ans.append('$'+r(d2))
    return o,ans

# ---------------- parabola ----------------
def parab(v,A,B,C_,F,asks,given=None,pre=None):
    """A v^2 + B v + C_ w + F=0 (w = other variable)"""
    A,B,C_,F=map(Fr,(A,B,C_,F)); w='y' if v=='x' else 'x'; h=-B/(2*A); f4=-C_/A; k=(A*h*h-F)/C_ ; a=f4/4
    o=[['প্রদত্ত সমীকরণ:  ','$'+(given or poly({v*2:A,v:B,w:C_,'1':F})+'=0')]]
    if pre is not None: o+=pre
    elif B==0:
        o.append('$⇒'+co(A)+sq(v,0)+'='+poly({w:-C_,'1':-F}))
    else:
        o.append('$⇒'+grp(A,B,v)+'='+poly({w:-C_,'1':-F}))
        rhs=poly({w:-C_}); o.append('$⇒'+grp(A,B,v,h*h)+'='+rhs+('+' if -F>0 else '')+(n(-F) if F else '')+('+'+n(A*h*h)))
        if A!=1: o.append('$⇒'+co(A)+sq(v,h)+'='+poly({w:-C_,'1':A*h*h-F}))
    last='$⇒'+sq(v,h)+'='+co(f4)+(w if k==0 else par(sh(w,k)))
    if '$⇒'+ (o[0][1][1:] )!=last and o[-1]!=last: o.append(last)
    X,Y=('x','y') if h==0==k else ('X','Y')
    hx,hy=(h,k) if v=='x' else (k,h)
    if X=='X': o.append(['$X='+sh('x',hx)+', Y='+sh('y',hy),' ধরি'])
    Vv,Ww=(X,Y) if v=='x' else (Y,X)
    o.append(['এটি ',r'$\u{%s}{2}=4a%s'%(Vv,Ww),' আকারের পরাবৃত্ত'])
    o.append('$4a='+n(f4)+('⇒a='+n(a)))
    ans=[]
    def P(vv,ww): return (vv,ww) if v=='x' else (ww,vv)
    def point(nm,sym,vv,ww):
        o.append([nm+'  ',f'$({X}, {Y})='+sym])
        if X=='X':
            p=P(h+vv,k+ww)
            o.append('$'+Vv+'='+n(vv)+'⇒'+v+'='+n(h+vv)); o.append('$'+Ww+'='+n(ww)+'⇒'+w+'='+n(k+ww))
        o.append(['∴ '+nm+'  ','$'+pt(*P(h+vv,k+ww))]); ans.append('$'+pt(*P(h+vv,k+ww)))
    def line(nm,sym,var,c0,val):
        o.append([nm+'  ','$'+sym])
        if X=='X': o.append('$⇒'+sh(var,c0)+'='+n(val))
        t=c0+val; s=linp(*((1,0,-t) if var=='x' else (0,1,-t))); o.append('$∴'+s); ans.append('$'+s)
    for q in asks:
        if q=='vertex': point('শীর্ষবিন্দু','(0, 0)',0,0)
        if q=='focus': point('উপকেন্দ্র','(0, a)' if v=='x' else '(a, 0)',0,a)
        if q=='dir': line('নিয়ামকের সমীকরণ',Ww+'=-a',w,k,-a)
        if q=='LE': line('উপকেন্দ্রিক লম্বের সমীকরণ',Ww+'=a',w,k,a)
        if q=='axis': line('অক্ষের সমীকরণ',Vv+'=0',v,h,0)
        if q=='LL': o.append(['উপকেন্দ্রিক লম্বের দৈর্ঘ্য ','$=|4a|']); o.append(['$='+n(abs(f4)),' একক']); ans.append('$'+n(abs(f4)))
        if q=='ends':
            o.append(['উপকেন্দ্রিক লম্বের প্রান্তবিন্দু  ',f'$({X}, {Y})='+('(±2a, a)' if v=='x' else '(a, ±2a)')])
            o.append('$'+Vv+'=±'+n(abs(2*a))+'⇒'+v+'='+n(h+abs(2*a))+', '+n(h-abs(2*a))); o.append('$'+Ww+'='+n(a)+'⇒'+w+'='+n(k+a))
            p=[P(h+t,k+a) for t in(abs(2*a),-abs(2*a))]; o.append(['∴ প্রান্তবিন্দুদ্বয়  ','$'+pt(*p[0]),' ও ','$'+pt(*p[1])]); ans+= ['$'+pt(*p[0]),'$'+pt(*p[1])]
    return o,ans

# ---------------- focus + directrix + e ----------------
SQF={'xx':1}
def fd(S,L,e2=1,kind='পরাবৃত্ত',S_='S',intro=True,square=True,name=None):
    al,be=map(Fr,S); a,b,c=map(Fr,L); e2=Fr(e2); N=a*a+b*b; p,q=e2.numerator,e2.denominator
    o=[]
    if intro: o.append(['ধরি ','$P(x, y)',' '+kind+'ের উপর যেকোনো বিন্দু এবং ','$PM',' নিয়ামকের উপর লম্ব'])
    es='' if e2==1 else 'e·'
    o.append(['সংজ্ঞানুসারে  ','$'+S_+'P='+es+'PM'])
    l=lin(a,b,c); dd='|'+l+'|'
    R=dd if N==1 else r'\f{%s}{%s}'%(dd,r(N)) 
    o.append(r'$⇒\s{%s+%s}='%(sq('x',al),sq('y',be))+('' if e2==1 else r(e2)+'·')+R)
    o.append('উভয়পক্ষকে বর্গ করে:')
    l2=r'\u{(%s)}{2}'%l
    den=q*N; o.append('$'+sq('x',al)+'+'+sq('y',be)+'='+((co(p) if p!=1 else '')+l2 if den==1 else r'\f{%s}{%s}'%((co(p) if p!=1 else '')+l2,n(den))))
    lhs={'xx':1,'yy':1,'x':-2*al,'y':-2*be,'1':al*al+be*be}; rhs={'xx':a*a,'yy':b*b,'xy':2*a*b,'x':2*a*c,'y':2*b*c,'1':c*c}
    def m(k,s): return s if k==1 else n(k)+'('+s+')' if r'\f' not in s else n(k)+r'\p{'+s+'}'
    o.append('$⇒'+m(den,poly(lhs))+'='+m(p,poly(rhs)))
    f=add({t:den*Fr(v) for t,v in lhs.items()},rhs,-p); 
    if den!=1 or p!=1: o.append('$⇒'+poly({t:den*Fr(v) for t,v in lhs.items()})+'='+poly({t:p*Fr(v) for t,v in rhs.items()}))
    g=prim(f); 
    if g!={t:Fr(v) for t,v in f.items()} and any(g[t]!=-Fr(f.get(t,0)) for t in g): o.append('$⇒'+poly(f)+'=0')
    o.append('$∴'+poly(g)+'=0'); return o,['$'+poly(g)+'=0'],g
def dirx(Z,a,b,why):
    "line a x+b y+c=0 through Z"
    c=-(Fr(a)*Z[0]+Fr(b)*Z[1]); return c
def perp(S,Z):
    "directrix through Z perpendicular to SZ, integer coeffs"
    a,b=Fr(Z[0])-Fr(S[0]),Fr(Z[1])-Fr(S[1]); c=-(a*Z[0]+b*Z[1]); d=prim({'x':a,'y':b,'1':c}); return d['x'],d['y'],d.get('1',Fr(0))
def steps_dir(S,Z,zn='Z',sn='S'):
    a,b,c=perp(S,Z); o=[]
    dx,dy=Fr(Z[0])-Fr(S[0]),Fr(Z[1])-Fr(S[1])
    if dx and dy:
        o.append(['অক্ষ ','$'+sn+zn,' এর ঢাল ',r'$=\f{%s}{%s}'%(sm(Z[1],-Fr(S[1])) if S[1] else n(Z[1]),sm(Z[0],-Fr(S[0])) if S[0] else n(Z[0]))]); o.append('$='+n(dy/dx))
        o.append(['নিয়ামক অক্ষের উপর লম্ব, তাই এর ঢাল ','$='+n(-dx/dy)])
        o.append(['নিয়ামক ','$'+zn+pt(*Z),' বিন্দুগামী:'])
        o.append('$'+sh('y',Z[1])+'='+('' if -dx/dy==1 else '-' if -dx/dy==-1 else n(-dx/dy))+par(sh('x',Z[0])))
    else: o.append(['নিয়ামক অক্ষের উপর লম্ব ও ','$'+zn+pt(*Z),' বিন্দুগামী'])
    o.append('$∴'+lin(a,b,c)+'=0'); return o,(a,b,c)
def midZ(S,A,sn='S'):
    Z=(2*Fr(A[0])-Fr(S[0]),2*Fr(A[1])-Fr(S[1]))
    def f(g,s,a): return r'\f{%s%s}{2}='%(g,('' if Fr(s)==0 else ('+' if s>0 else '')+n(s)))+n(a)
    o=[['ধরি, অক্ষ ও নিয়ামকের ছেদবিন্দু ','$Z(α, β)'],['শীর্ষ ','$A',' হলো ','$'+sn+'Z',' এর মধ্যবিন্দু'],
       '$'+f('α',S[0],A[0])+'⇒α='+n(Z[0]),'$'+f('β',S[1],A[1])+'⇒β='+n(Z[1]),'$∴Z'+pt(*Z)]
    return o,Z
def SA(S,A,only=False):
    o,Z=midZ(S,A); d,L=steps_dir(S,Z); o+=d
    if only: o[-1]=['∴ নিয়ামকের সমীকরণ  ','$'+lin(*L)+'=0']; return o,['$'+lin(*L)+'=0'],None
    f,a,g=fd(S,L); return o+f,a,g
def AL(A,L,latus=False):
    "vertex + directrix"
    a,b,c=map(Fr,L); A=tuple(map(Fr,A)); k=-(b*A[0]-a*A[1]); dd=a*A[0]+b*A[1]+c; N=a*a+b*b
    Z=(A[0]-a*dd/N,A[1]-b*dd/N); S=(2*A[0]-Z[0],2*A[1]-Z[1]); o=[]
    o.append(['নিয়ামক  ','$'+lin(a,b,c)+'=0 … (i)'])
    o.append(['অক্ষ নিয়ামকের উপর লম্ব, তাই ধরি অক্ষ  ','$'+poly({'x':b,'y':-a})+'+k=0']) if b>0 else o.append(['অক্ষ নিয়ামকের উপর লম্ব, তাই ধরি অক্ষ  ','$'+poly({'x':-b,'y':a})+'+k=0'])
    s=1 if b>0 else -1
    o.append(['এটি শীর্ষ ','$A'+pt(*A),' বিন্দুগামী, তাই ','$k='+n(s*k)])
    o.append(['$∴'+lin(s*b,-s*a,s*k)+'=0 … (ii)'])
    o.append(['(i) ও (ii) সমাধান করে নিয়ামকের পাদবিন্দু  ','$Z'+pt(*Z)])
    o.append(['ধরি, উপকেন্দ্র ','$S(α, β)','; শীর্ষ ','$A',' হলো ','$SZ',' এর মধ্যবিন্দু'])
    def f(g,s,a): return r'%s=2×%s-%s'%(g,n(a) if a>=0 else '('+n(a)+')',n(s) if s>=0 else r'\p{'+n(s)+'}')+'='+n(2*a-s)
    o.append('$'+f('α',Z[0],A[0])); o.append('$'+f('β',Z[1],A[1])); o.append('$∴S'+pt(*S))
    if latus:
        o.append(['উপকেন্দ্রিক লম্ব নিয়ামকের সমান্তরাল, তাই ধরি  ','$'+poly({'x':a,'y':b})+'+m=0']); m=-(a*S[0]+b*S[1])
        o.append(['এটি ','$S',' বিন্দুগামী, তাই ','$m='+n(m)]); o.append(['∴ উপকেন্দ্রিক লম্বের সমীকরণ  ','$'+lin(a,b,m)+'=0']); return o,['$'+lin(a,b,m)+'=0'],None
    F,an,g=fd(S,L); return o+F,an,g
def AP(A,S=None,d=None,Z=None,LL=False):
    "axis parallel to an axis. A vertex; S focus or directrix value d"
    A=tuple(map(Fr,A)); o=[]
    if S is not None: v='x' if A[0]==S[0] else 'y'
    else: v,d=d; d=Fr(d); v='x' if v=='y' else 'y'
    i=0 if v=='y' else 1; w='xy'[i]; wn='x অক্ষের' if w=='x' else 'y অক্ষের'
    if S is not None:
        a=Fr(S[i])-A[i]; o.append(['শীর্ষ ও উপকেন্দ্রের '+('কোটি' if w=='x' else 'ভুজ')+' সমান, তাই অক্ষ ','$'+w,' অক্ষের সমান্তরাল'])
    else:
        a=A[i]-d; o.append(['নিয়ামক ','$'+w+'='+n(d),', তাই অক্ষ ','$'+w,' অক্ষের সমান্তরাল'])
    o.append(['ধরি, পরাবৃত্তটি  ',r'$%s=4a%s'%(sq(v,A[1-i]),w if A[i]==0 else par(sh(w,A[i])))])
    nm='উপকেন্দ্র' 
    if S is not None: o.append(['$a',' = উপকেন্দ্রের '+('ভুজ' if w=='x' else 'কোটি')+' − শীর্ষের '+('ভুজ' if w=='x' else 'কোটি')]); o.append('$='+(n(S[i])+('-'+n(A[i]) if A[i]>=0 else '-('+n(A[i])+')'))+'='+n(a))
    else: o.append(['$a',' = শীর্ষের '+('ভুজ' if w=='x' else 'কোটি')+' − নিয়ামকের '+('ভুজ' if w=='x' else 'কোটি')]); o.append('$='+n(A[i])+('-'+n(d) if d>=0 else '-('+n(d)+')')+'='+n(a))
    o.append('$∴'+sq(v,A[1-i])+'='+co(4*a)+(w if A[i]==0 else par(sh(w,A[i]))))
    f={v*2:Fr(1),v:-2*A[1-i],w:-4*a,'1':A[1-i]**2+4*a*A[i]}
    g='$'+poly(f)+'=0'
    if A!=(0,0) and A[1-i]!=0: o.append(['$∴'+poly(f)+'=0'])
    else: g=o[-1].replace('∴','')
    an=[g]
    if LL: o.append(['উপকেন্দ্রিক লম্বের দৈর্ঘ্য ','$=|4a|='+n(abs(4*a)),' একক']); an.append('$'+n(abs(4*a)))
    return o,an,f
def ABC(v,A,P,names='abc'):
    "v=variable that is squared: 'y' -> x=a y^2+b y+c"
    A=tuple(map(Fr,A)); w='x' if v=='y' else 'y'; iv,iw=('xy'.index(v),'xy'.index(w)); a4=(Fr(P[iv])-A[iv])**2/(Fr(P[iw])-A[iw])
    a,b,c=names
    g=f'${w}={a}'+r'\u{%s}{2}'%v+f'+{b}{v}+{c}'
    o=[['প্রদত্ত  ',g+' … (i)'],['(i) এর অক্ষ ','$'+w,' অক্ষের সমান্তরাল; শীর্ষ ','$'+pt(*A),' হলে সমীকরণ'],
       '$'+sq(v,A[iv])+'=4p'+par(sh(w,A[iw]))+' … (ii)',['(ii) ','$'+pt(*P),' বিন্দুগামী'],
       r'$⇒\u{(%s)}{2}=4p(%s)'%(sm(P[iv],-A[iv]),sm(P[iw],-A[iw])), '$⇒4p='+n(a4),
       '$∴'+sq(v,A[iv])+'='+co(a4)+par(sh(w,A[iw]))]
    e={v*2:1,v:-2*A[iv],'1':A[iv]**2+a4*A[iw]}; o.append('$⇒'+co(a4)+w+'='+poly(e))
    c1={t:Fr(x)/a4 for t,x in e.items()}
    if a4!=1: o.append('$⇒'+w+'='+poly(c1))
    va=(c1[v*2],c1[v],c1['1'])
    o.append(['(i) এর সাথে তুলনা করে'])
    o.append('$'+', '.join(f'{q}={n(x)}' for q,x in zip(names,va))); return o,[o[-1]],va
def EQ(ell,hz,a2,b2,h=0,k=0):
    a2,b2=Fr(a2),Fr(b2)
    def t(v,c,q): return r'\f{%s}{%s}'%((('' if q.denominator==1 else str(q.denominator))+sq(v,c)),q.numerator) if q.numerator!=1 else ((('' if q.denominator==1 else str(q.denominator))+sq(v,c)))
    x,y=t('x',h,a2),t('y',k,b2); return (x+'+'+y if ell else x+'-'+y if hz else y+'-'+x)+'=1'
def HF(S,T,e2,asym=False,dist=None):
    "hyperbola: two foci on a horizontal line, eccentricity"
    e2=Fr(e2); o=[]
    if dist is None:
        S,T=[tuple(map(Fr,p)) for p in(S,T)]; h,k=(S[0]+T[0])/2,S[1]; D=abs(S[0]-T[0])
        if (h,k)!=(0,0):
            o.append(['উপকেন্দ্রদ্বয়ের কোটি সমান, তাই আড় অক্ষ ','$x',' অক্ষের সমান্তরাল']); o.append(['কেন্দ্র ',r'$=\p{\f{%s}{2}, \f{%s}{2}}='%(sm(S[0],T[0]),sm(S[1],T[1]))+pt(h,k)])
        else: o.append(['কেন্দ্র মূলবিন্দু ও আড় অক্ষ ','$x',' অক্ষ বরাবর'])
    else: h=k=Fr(0); D=Fr(dist)
    gen=r'\f{%s}{\u{a}{2}}-\f{%s}{\u{b}{2}}=1'%(sq('x',h),sq('y',k))
    o.append(['ধরি, অধিবৃত্তটি  ','$'+gen+' … (i)'])
    o.append(['উপকেন্দ্রদ্বয়ের দূরত্ব  ','$2ae='+n(D)]); o.append('$⇒ae='+n(D/2)); a2=(D/2)**2/e2
    o.append('$⇒a='+n(D/2)+'÷'+r(e2)); o.append('$='+r(a2)); o.append(r'$∴\u{a}{2}='+n(a2)); b2=a2*(e2-1)
    o.append(['আবার, ',r'$\u{b}{2}=\u{a}{2}(\u{e}{2}-1)']); o.append('$='+n(a2)+'('+n(e2)+'-1)' if r'\f' not in n(e2) else '$='+n(a2)+r'\p{'+n(e2)+'-1}'); o.append('$='+n(b2))
    if asym:
        o.append(r'$∴a=%s, b=%s'%(r(a2),r(b2))); o.append(['অসীমতট  ','$'+sh('y',k)+r'=±\f{b}{a}'+(par(sh('x',h)) if h else 'x') ]); s='$'+sh('y',k)+'=±'+r(b2/a2)+(par(sh('x',h)) if h else 'x'); o.append('$∴'+s[1:]); return o,[s],(a2,b2,h,k)
    E_=EQ(False,True,a2,b2,h,k); o.append(['(i) এ মান বসিয়ে  ','$'+E_]); return o,['$'+E_],(a2,b2,h,k)
def EF(S,T,mj=None,mn=None):
    "ellipse: horizontal foci and major (or minor) axis length"
    S,T=[tuple(map(Fr,p)) for p in(S,T)]; h,k=(S[0]+T[0])/2,S[1]; D=abs(S[0]-T[0]); o=[]
    if (h,k)!=(0,0):
        o.append(['উপকেন্দ্রদ্বয়ের কোটি সমান, তাই বৃহৎ অক্ষ ','$x',' অক্ষের সমান্তরাল']); o.append(['কেন্দ্র ',r'$=\p{\f{%s}{2}, \f{%s}{2}}='%(sm(S[0],T[0]),sm(S[1],T[1]))+pt(h,k)])
    else: o.append(['কেন্দ্র মূলবিন্দু ও বৃহৎ অক্ষ ','$x',' অক্ষ বরাবর'])
    o.append(['ধরি, উপবৃত্তটি  ',r'$\f{%s}{\u{a}{2}}+\f{%s}{\u{b}{2}}=1 … (i)'%(sq('x',h),sq('y',k)),'  (','$a>b',')'])
    c=D/2; o1=['উপকেন্দ্রদ্বয়ের দূরত্ব  ','$2ae='+n(D)+'⇒ae='+n(c)]; rel=r'$\u{b}{2}=\u{a}{2}(1-\u{e}{2})=\u{a}{2}-\u{(ae)}{2}'
    if mj:
        a=Fr(mj)/2; o.append(['বৃহৎ অক্ষের দৈর্ঘ্য  ','$2a='+n(mj)+'⇒a='+n(a)]); o.append(o1); o.append(['আমরা জানি, ',rel]); b2=a*a-c*c; a2=a*a; o.append(r'$=%s-%s'%(n(a2),n(c*c))); o.append('$='+n(b2))
    else:
        b=Fr(mn)/2; b2=b*b; a2=b2+c*c; o.append(['ক্ষুদ্র অক্ষের দৈর্ঘ্য  ','$2b='+n(mn)+'⇒b='+n(b)]); o.append(o1); o.append(['আমরা জানি, ',rel]); o.append(r'$⇒\u{a}{2}=\u{b}{2}+\u{(ae)}{2}'); o.append('$='+n(b2)+'+'+n(c*c)); o.append('$='+n(a2))
    E_=EQ(True,True,a2,b2,h,k); o.append(['(i) এ মান বসিয়ে  ','$'+E_]); return o,['$'+E_],(a2,b2,h,k)
