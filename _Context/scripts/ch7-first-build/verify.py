# numeric check of every board part (random values satisfying the conditions)
from math import *
import random
R = random.Random(7)
d = radians
def tri():
    A = R.uniform(.2, 2.2); B = R.uniform(.2, pi - A - .2); C = pi - A - B
    k = R.uniform(1, 3); return A, B, C, k * sin(A), k * sin(B), k * sin(C), k / 2
def tri_hp():  # A+B+C = pi/2
    A = R.uniform(.1, 1.2); B = R.uniform(.1, pi / 2 - A - .1); return A, B, pi / 2 - A - B
sec = lambda x: 1 / cos(x); cosec = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)
C = {}
def c(q, p):
    def w(f): C[(q, p)] = f; return f
    return w

# ---- values (return lhs - expected)
@c(1,'ক')
def _(): A = atan(5/12); return sin(2*A) - 120/169
@c(1,'খ')
def _():
    # need cotP+cotQ+cotR = sqrt3 -> only equilateral; check identity there
    P=Q=Rr=pi/3; return (cot(P)**2+cot(Q)**2+cot(Rr)**2)-(cot(P)*cot(Q)+cot(Q)*cot(Rr)+cot(Rr)*cot(P))
@c(1,'গ')
def _():
    P,Q,Rr,p,q,r,_=tri(); return (q-r)/p*cos(P/2) - sin(Q/2-Rr/2)
@c(2,'ক')
def _():
    a=R.uniform(.2,1.3); b=atan(4/tan(a)); return cos(a+b)/cos(a-b)+3/5
@c(2,'খ')
def _():
    A,B,Cc,a,b,cc,k=tri(); D=.5*b*cc*sin(A)
    return sin(B+Cc-A)+sin(Cc+A-B)+sin(A+B-Cc)-32*D**3/(a*a*b*b*cc*cc)
@c(2,'গ')
def _():
    # B=60 forced; check: B=60 -> 4s(s-b)=3ca
    A=R.uniform(.2,1.8); B=pi/3; Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); s=(a+b+cc)/2
    return 4*s*(s-b)-3*cc*a
@c(3,'ক')
def _():
    f=R.uniform(.1,1); t=atan(sqrt(1+2*tan(f)**2)); return cos(2*f)-(1+2*cos(2*t))
@c(3,'খ')
def _():
    x,y=R.uniform(-1,1),R.uniform(-1,1); a=sin(x)+sin(y); b=cos(x)+cos(y)
    return cos((x-y)/4)**2-(0.25*sqrt(a*a+b*b)+.5)
@c(3,'গ')
def _():
    L=pi/4; M=R.uniform(.2,2); N=pi-L-M; l,m,n=sin(L),sin(M),sin(N)
    return l-sqrt(m*m+n*n-sqrt(2)*m*n)
@c(4,'ক')
def _(): return .5*2.5*3.5*sin(d(30))-2.1875
@c(4,'খ')
def _():
    al,be=R.uniform(0,1.5),R.uniform(0,1.5)
    # choose m,n with m sin a + n sin b = m cos a + n cos b
    n=1.0; m=n*(cos(be)-sin(be))/(sin(al)-cos(al)); P=m*sin(al)+n*sin(be)
    return cos((al-be)/2)**2-(2*P*P-(m-n)**2)/(4*m*n)
@c(4,'গ')
def _():
    # sinx+siny=2sin(x+y): choose x, solve y numerically
    x=0.7; f=lambda y: sin(x)+sin(y)-2*sin(x+y)
    lo,hi=-3.0,-1.0
    import itertools
    ys=[i/1000 for i in range(-3140,3140)]
    for y0,y1 in zip(ys,ys[1:]):
        if f(y0)*f(y1)<0 and abs(x+y0)>.01:
            y=y0
            for _ in range(60):
                mid=(y0+y1)/2
                if f(y0)*f(mid)<=0: y1=mid
                else: y0=mid
            return tan(x/2)*tan(y0/2)-1/3
@c(5,'ক')
def _(): return tan(d(75))-(2+sqrt(3))
@c(5,'খ')
def _():
    A=pi/3; B=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); return (b+cc)/a-2*cos((B-Cc)/2)
@c(5,'গ')
def _():
    al=R.uniform(.2,1.5); be=R.uniform(.2,pi-al-.2); ga=pi-al-be
    return sin(2*al)**2+sin(2*be)**2+sin(2*ga)**2+2*cos(2*al)*cos(2*be)*cos(2*ga)-2
@c(6,'ক')
def _(): t=R.uniform(-.7,.7); return sec(pi/4+t)*sec(pi/4-t)-2*sec(2*t)
@c(6,'খ')
def _():
    n=R.uniform(-2,.9); a=R.uniform(.1,1.2); tb=n*sin(a)*cos(a)/(1-n*sin(a)**2); b=atan(tb)
    return tan(a-b)-(1-n)*tan(a)
@c(6,'গ')
def _():
    # Q^2=3 -> only equilateral (check that cot sum sqrt3 there; and min of sum cot is sqrt3)
    A,B,Cc,*_=tri(); return min(0,(cot(A)+cot(B)+cot(Cc))**2-3) + ((3*cot(pi/3))**2-3)
@c(7,'ক')
def _():
    A,B,Cc,a,b,cc,_=tri(); return (a+b)/(a-b)-tan((A+B)/2)/tan((A-B)/2)
@c(7,'খ')
def _(): A=R.uniform(.1,1.4); B=pi/2-A; return (1+tan(A/2))*(1+tan(B/2))-2
@c(7,'গ')
def _():
    A=d(75); a=sqrt(3)+1; b=a*sin(d(45))/sin(A); return .5*a*b*sin(d(60))-(3+sqrt(3))/2
@c(8,'ক')
def _(): t=R.uniform(-1,1); return sin(pi/4+t/2)**2-sin(pi/4-t/2)**2-sin(t)
@c(8,'খ')
def _(): A=d(20); assert abs(4*cos(A)**3-cos(d(60))-3*cos(A))<1e-12; return tan(A)*tan(2*A)*tan(3*A)*tan(4*A)-3
@c(8,'গ')
def _():
    A,B,Cc=tri_hp(); assert abs(cot(A)+cot(B)+cot(Cc)-cot(A)*cot(B)*cot(Cc))<1e-9
    return cos(A)**2+cos(B)**2+sin(Cc)**2-1-2*cos(A)*cos(B)*sin(Cc)
@c(9,'ক')
def _(): return tan(d(22))+tan(d(23))-(1-tan(d(22))*tan(d(23)))
@c(9,'খ')
def _():
    P=R.uniform(.2,1.4); Q=pi/2-P; return sin(P)+cos(P)-sin(Q)-cos(Q)
@c(9,'গ')
def _():
    a,b,cc=6,8,10; s=12; D=24; return (D/s)/(a*b*cc/(4*D))-2/5
@c(10,'ক')
def _(): return sin(d(33))+cos(d(33))-sqrt(2)*cos(d(12))
@c(10,'খ')
def _():
    A,B,Cc,*_=tri(); return sin(4*A)+sin(4*B)+sin(4*Cc)+4*sin(2*A)*sin(2*B)*sin(2*Cc)
@c(10,'গ')
def _():
    A=d(15); B=R.uniform(.2,2.5); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc)
    return b**4+cc**4+a**4-sqrt(3)*b*b*cc*cc-2*a*a*(b*b+cc*cc)
@c(11,'ক')
def _(): x=R.uniform(-1,1); return sec(x/2+pi/4)-2/sqrt(2-2*sin(x))
@c(11,'খ')
def _(): B=d(30); return 16*sin(B/3)*sin(5*B/3)*sin(7*B/3)-cosec(B)
@c(11,'গ')
def _():
    B,A=d(30),d(45); Cc=pi-A-B; cc=sqrt(3)+1; a=cc*sin(A)/sin(Cc); return .5*cc*a*sin(B)-(sqrt(3)+1)/2
@c(12,'ক')
def _(): return tan(d(33))+tan(d(12))+tan(d(33))*tan(d(12))-1
@c(12,'খ')
def _():
    A=pi/3; B=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc)
    return ((a+b+cc)*(b+cc-a)-3*b*cc) + ((b+cc)/a-2*cos((B-Cc)/2))
@c(12,'গ')
def _():
    A,B,Cc,a,b,cc,_=tri()
    return a**3*cos(2*Cc+A-pi)+b**3*cos(2*A+B-pi)-(3*a*b*cc-cc**3*cos(2*B+Cc-pi))
@c(13,'ক')
def _(): return 2*tan(d(20))-(tan(d(55))-tan(d(35)))
@c(13,'খ')
def _():
    al=R.uniform(-2,2); x,y=al-d(120),al+d(120); return cos(x)**2+cos((x+y)/2)**2+cos(y)**2-1.5
@c(13,'গ')
def _():
    A,B,Cc,*_=tri()
    return cos(pi-B-Cc)**2+cos(pi-Cc-A)**2+cos(pi-A-B)**2-(1+2*cos(pi-A)*cos(pi-B)*cos(pi-Cc))
@c(14,'ক')
def _(): t=atan(1/sqrt(2)); return cos(2*t)-1/3
@c(14,'খ')
def _(): A=d(20); return sqrt(3)/4*cosec(A)-.25*sec(A)-1
@c(14,'গ')
def _():
    th=d(60); A=R.uniform(-2,2); return 3-cos(th+A)**2-cos(A)**2-cos(th-A)**2-1.5
@c(15,'ক')
def _(): t=R.uniform(-.4,.4); return tan(3*t)-(3*tan(t)-tan(t)**3)/(1-3*tan(t)**2)
@c(15,'খ')
def _():
    x,y=R.uniform(-1,1),R.uniform(-1,1); a=cos(x)+cos(y); b=sin(x)+sin(y); return cos(x+y)-(a*a-b*b)/(a*a+b*b)
@c(15,'গ')
def _():
    A,B,Cc,a,b,cc,_=tri(); return a*cos(Cc)-a*cos(B)-(b-cc)*(1+cos(A))
@c(16,'ক')
def _():
    x,y=R.uniform(.5,2),R.uniform(-2,2); t=atan(y/x); return x*cos(2*t)+y*sin(2*t)-x
@c(16,'খ')
def _(): return sqrt(144+81-2*12*9*cos(d(135)))-19.4354
@c(16,'গ')
def _():
    Rr=pi/3; P=R.uniform(.2,1.9); Q=pi-P-Rr; l,m,n=sin(P),sin(Q),sin(Rr); T=l+m+n
    return 1/(T-m)+1/(T-l)-3/T
@c(17,'ক')
def _(): return tan(d(42))*tan(d(78))/(cot(d(6))*cot(d(66)))-1
@c(17,'খ')
def _():
    S,T,E,p,q,r,_=tri(); return tan(E/2)-(p-q)/(p+q)*cot((S-T)/2)
@c(17,'গ')
def _():
    out=0
    for S in (d(45),d(135)):
        T=R.uniform(.1,pi-S-.1); E=pi-S-T; p,q,r=sin(S),sin(T),sin(E)
        out+=abs(p**4+q**4+r**4-2*p*p*(q*q+r*r))
    return out
@c(18,'ক')
def _():
    A,B,Cc,*_=tri(); return tan(A)+tan(B)+tan(Cc)-tan(A)*tan(B)*tan(Cc)
@c(18,'খ')
def _():
    A,B,Cc,a,b,cc,_=tri(); return tan((Cc-A)/2)-(cc-a)/(cc+a)*cot(B/2)
@c(18,'গ')
def _():
    A,B,Cc,*_=tri(); return sin(A/2)**2+sin(B/2)**2+sin(Cc/2)**2-1+2*sin(A/2)*sin(B/2)*sin(Cc/2)
@c(19,'ক')
def _(): x=R.uniform(-.7,.7); return 2*cos(x)-sqrt(2+sqrt(2+2*cos(4*x)))
@c(19,'খ')
def _():
    P,Q,Rr,*_=tri(); return 1+4*sin((Q+Rr)/4)*sin((Rr+P)/4)*sin((P+Q)/4)-(sin(P/2)+sin(Q/2)+sin(Rr/2))
@c(19,'গ')
def _():
    P,Q,Rr,p,q,r,_=tri(); return p**3*cos(Q-Rr)+q**3*cos(Rr-P)+r**3*cos(P-Q)-3*p*q*r
@c(20,'ক')
def _(): return (sin(d(75))+sin(d(15)))/(sin(d(75))-sin(d(15)))-sqrt(3)
@c(20,'খ')
def _():
    a,b,g,*_=tri(); return sin(a)**2-sin(b)**2+sin(g)**2-2*sin(a)*cos(b)*sin(g)
@c(20,'গ')
def _():
    # right angle at R or P satisfies cosP = sinQ - cosR
    P=R.uniform(.2,1.3); Rr=pi/2; Q=pi-P-Rr; return cos(P)-(sin(Q)-cos(Rr))
@c(21,'ক')
def _(): return sin(d(29))+cos(d(29))-sqrt(2)*cos(d(16))
@c(21,'খ')
def _():
    out=0
    for B in (d(45),d(135)):
        A=R.uniform(.1,pi-B-.1); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); out+=abs(a**4+b**4+cc**4-2*b*b*(a*a+cc*cc))
    return out
@c(21,'গ')
def _():
    al,be=R.uniform(-1,1),R.uniform(-1,1); Q=sin(2*al)+sin(2*be); P=cos(2*al)+cos(2*be)
    return abs(cos(al+be))-abs(P)/sqrt(P*P+Q*Q)
@c(22,'ক')
def _(): t=R.uniform(-2,2); return cos(5*t)-(16*cos(t)**5-20*cos(t)**3+5*cos(t))
@c(22,'খ')
def _():
    A,B,Cc=tri_hp()
    return cos(B+Cc)+cos(Cc+A)+cos(A+B)-(1+4*sin((pi-2*A)/4)*sin((pi-2*B)/4)*sin((pi-2*Cc)/4))
@c(22,'গ')
def _():
    A=B=Cc=pi/6; return (tan(A)+tan(B)+tan(Cc)-sqrt(3))
@c(23,'ক')
def _(): return acos((9+25-49)/30)-d(120)
@c(23,'খ')
def _(): x=pi/15; return cos(2*x)*cos(4*x)*cos(8*x)*cos(14*x)-1/16
@c(23,'গ')
def _():
    x,y=R.uniform(0,1.5),R.uniform(0,1.5); q=1.0; p=q*(sin(y)-cos(y))/(cos(x)-sin(x)); r=p*cos(x)+q*cos(y)
    return cos((x-y)/2)**2-(2*r*r-(p-q)**2)/(4*p*q)
@c(24,'ক')
def _(): th=pi+atan(3/4); return cosec(-th)+sec(-th)-5/12
@c(24,'খ')
def _():
    a_,b_=R.uniform(-1,1),R.uniform(-1,1); a=cos(a_)+cos(b_); b=cos(pi/2-a_)+cos(pi/2-b_)
    return abs(sin((a_+b_)/2))-abs(b)/sqrt(a*a+b*b)
@c(24,'গ')
def _():
    A=acos((9+16-13)/24); return .5*3*4*sin(A)-3*sqrt(3)
@c(25,'ক')
def _(): return sin(pi/16)-.5*sqrt(2-sqrt(2+sqrt(2)))
@c(25,'খ')
def _():
    B=pi/3; A=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); return 2*cos((Cc-A)/2)-(cc+a)/b
@c(25,'গ')
def _():
    A,B,Cc,*_=tri(); return sin(A)**2+sin(B)**2+sin(Cc)**2-2*cos(A)*cos(B)*cos(Cc)-2
@c(26,'ক')
def _(): return cos(d(75))-.25*(sqrt(6)-sqrt(2))
@c(26,'খ')
def _(): t=pi-asin(3/5); return (cot(t)+cos(-t))/(cosec(-t)+tan(t))-128/145
@c(26,'গ')
def _(): A=pi/12; return tan(A)*tan(3*A)*tan(5*A)*tan(7*A)*tan(11*A)-1
@c(27,'ক')
def _():
    A,B,Cc,a,b,cc,_=tri(); return (b+cc)/(b-cc)-(sin(B)+sin(Cc))/(sin(B)-sin(Cc))
@c(27,'খ')
def _():
    A,B,Cc,*_=tri(); return cos(A)/(sin(B)*sin(Cc))+cos(B)/(sin(Cc)*sin(A))+cos(Cc)/(sin(A)*sin(B))-2
@c(27,'গ')
def _():
    a=sqrt(3)+1; A=d(75); b=a*sin(d(45))/sin(A); return .5*a*b*sin(d(60))-(3+sqrt(3))/2
@c(28,'ক')
def _(): a,b=sqrt(3)+1,sqrt(3)-1; return sqrt(a*a+b*b-2*a*b*cos(d(60)))-sqrt(6)
@c(28,'খ')
def _(): th=d(60); al=R.uniform(-2,2); return sin(th+al)**2+sin(th-al)**2-cos(al)**2-.5
@c(28,'গ')
def _():
    A,B,Cc,*_=tri(); th=(A+B)/2; return sin(2*A)-sin(2*B)+sin(2*Cc)+4*cos(A)*sin(B)*cos(2*th)
@c(29,'ক')
def _(): a=R.uniform(-1,1); b=2*pi-a; return sin(a)*cosec(b)+cos(a)*sec(b)
@c(29,'খ')
def _(): A=pi-d(65)-d(75); return sec(2*A)-sqrt(3)*cosec(2*A)-4
@c(29,'গ')
def _():
    A,B,Cc,a,b,cc,_=tri(); return a*a/(b*cc)*sin(B-Cc)+b*b/(cc*a)*sin(Cc-A)+cc*cc/(a*b)*sin(A-B)
@c(30,'ক')
def _(): A,B,Cc,*_=tri(); return sin(A)-(sin(B)*cos(Cc)+cos(B)*sin(Cc))
@c(30,'খ')
def _(): A,B,Cc,a,b,cc,_=tri(); return cc*(cos(B)-cos(A))-2*(a-b)*cos(Cc/2)**2
@c(30,'গ')
def _(): A,B,Cc,*_=tri(); return sin(A+B-Cc)+sin(B+Cc-A)+sin(Cc+A-B)-4*sin(A)*sin(B)*sin(Cc)
@c(31,'ক')
def _(): t=R.uniform(-3,3); return sin(t)+sin(d(120)+t)+sin(d(240)+t)
@c(31,'খ')
def _():
    P,Q=R.uniform(-2,2),R.uniform(-2,2); Rr=P+Q; x,y,z=P/3,Q/3,Rr/3
    return cos(x)**2+cos(y)**2+cos(z)**2-1-2*cos(x)*cos(y)*cos(z)
@c(31,'গ')
def _():
    a,b,cc=sqrt(2)+1,sqrt(2)-1,sqrt(5); Cc=acos((a*a+b*b-cc*cc)/(2*a*b)); return (Cc-pi/3)+(.5*a*b*sin(Cc)-sqrt(3)/4)
@c(32,'ক')
def _(): return tan(d(35))+tan(d(10))+tan(d(35))*tan(d(10))-1
@c(32,'খ')
def _(): A,B,Cc,*_=tri(); return cos(A)**2-cos(B)**2+cos(Cc)**2-(1-2*sin(A)*cos(B)*sin(Cc))
@c(32,'গ')
def _():
    B=pi/15; cc,a=3,4; b=sqrt(9+16-24*cos(B)); Cc=asin(cc*sin(B)/b)
    return abs(b-1.2347)+abs(degrees(Cc)-30.343)+abs(180-12-degrees(Cc)-137.657)-0.0003
@c(33,'ক')
def _(): return abs(degrees(asin(4*.5/3))-41.81)-0.01
@c(33,'খ')
def _():
    al=R.uniform(.2,1.5); be=R.uniform(.2,pi-al-.2); ga=pi-al-be
    return cos(5*al)**2+cos(5*be)**2-sin(5*ga)**2+2*cos(5*al)*cos(5*be)*cos(5*ga)
@c(33,'গ')
def _():
    A=pi/3; B=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); return (b-cc)/(2*a)-sin((B-Cc)/2)/sqrt(3)
@c(34,'ক')
def _(): t=R.uniform(-1.5,1.5); return (sin(t/2)+cos(t/2))/sqrt(1+sin(t))-1
@c(34,'খ')
def _(): A,B,Cc,a,b,cc,_=tri(); return a*sin(A/2+B)-(b+cc)*sin(A/2)
@c(34,'গ')
def _():
    P,Q=R.uniform(1,3),R.uniform(1,3); m,n=(P+Q)/2,(P-Q)/2; f=R.uniform(.2,1.5)
    th=acos((m*cos(f)-n)/(m-n*cos(f))); return tan(th/2)/sqrt(P)-tan(f/2)/sqrt(Q)
@c(35,'ক')
def _(): t=atan(1/3); return sin((pi-4*t)/2)-4/5
@c(35,'খ')
def _(): x=R.uniform(-1.4,1.4); return sec(x)+tan(x)-tan(pi/4+x/2)
@c(35,'গ')
def _():
    x=R.uniform(-3,3); M=cos(x)**3+cos(d(60)-x)**3+cos(d(60)+x)**3; return 4*M-(6*cos(x)-cos(3*x))
@c(36,'ক')
def _(): x=R.uniform(.1,1.0); return 1/sqrt(2-sqrt(2+2*cos(6*x)))-.5*cosec(3*x/2)
@c(36,'খ')
def _():
    A,B,Cc,*_=tri(); a,b,g=A/2,B/2,Cc/2; return sin(a)**2+sin(b)**2+sin(g)**2+2*sin(a)*sin(b)*sin(g)-1
@c(36,'গ')
def _(): A,B,Cc,a,b,cc,_=tri(); return (cc-b)*sec(A/2+B)-a*sec(A/2)
@c(37,'ক')
def _(): t=R.uniform(-3,3); return cos(3*t)-(4*cos(t)**3-3*cos(t))
@c(37,'খ')
def _(): A,B,Cc,*_=tri(); return cos(A)**2+cos(B)**2+cos(Cc)**2+2*cos(A)*cos(B)*cos(Cc)-1
@c(37,'গ')
def _():
    A=pi/3; B=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); return cos((B-Cc)/2)-(b+cc)/(2*a)
@c(38,'ক')
def _(): x=R.uniform(-.3,.3); return sec(5*x/2)-2/sqrt(2+sqrt(2+2*cos(10*x)))
@c(38,'খ')
def _(): A,B,Cc,a,b,cc,_=tri(); return b*sin(B/2+Cc)-(cc+a)*sin(B/2)
@c(38,'গ')
def _():
    al,be=R.uniform(-2,2),R.uniform(-2,2); ga=al+be
    return cos(al)**2+cos(be)**2+cos(ga)**2-1-2*cos(al)*cos(be)*cos(ga)
@c(39,'ক')
def _(): return cos(d(75))-(sqrt(6)-sqrt(2))/4
@c(39,'খ')
def _(): A=d(20); return tan(A)*tan(2*A)*tan(3*A)*tan(4*A)-3
@c(39,'গ')
def _():
    a,b=R.uniform(-2,2),R.uniform(-2,2); g=-a-b; r=4*sin(a/2)*sin(b/2)*cos(g/2)-1
    return cos(a)+cos(b)-cos(g)-(r+2)
@c(40,'ক')
def _():
    x,y=R.uniform(-1,1),R.uniform(-1,1); P=(tan((x+y)/2)+tan((x-y)/2))/2; return P-sin(x)/(cos(x)+cos(y))
@c(40,'খ')
def _():
    x=R.uniform(-1.4,1.4); y=pi/2; P=(tan((x+y)/2)+tan((x-y)/2))/2; return P-tan(x)
@c(40,'গ')
def _():
    x,y=R.uniform(-2,2),R.uniform(-2,2); a=sin(x)+sin(y); b=cos(x)+cos(y)
    return abs(sin((x-y)/2))-.5*sqrt(4-a*a-b*b)
@c(41,'ক')
def _(): return degrees(1882/6371)-16.9252
@c(41,'খ')
def _():
    A=acos((64+49-169)/112); return .5*8*7*sin(A)-14*sqrt(3)
@c(41,'গ')
def _():
    Q=d(30); P=3*Q; return (sin(P)/sin(Q)-2)+(pi-P-Q-pi/3)
@c(42,'ক')
def _():
    m=lambda D,M: d(D+M/60); return sin(m(78,19))*cos(m(18,19))-sin(m(11,41))*sin(m(18,19))-sqrt(3)/2
@c(42,'খ')
def _():
    A=d(120); B=R.uniform(.1,pi-A-.1); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); return a-sqrt(b*b+b*cc+cc*cc)
@c(42,'গ')
def _(): A,B,Cc,a,b,cc,_=tri(); return (a-b)/cc*cosec((A-B)/2)-sec(Cc/2)
@c(43,'ক')
def _():
    m=lambda D,M: d(D+M/60); return cos(m(30,32))*cos(m(29,28))-sin(m(149,28))*sin(m(29,28))-.5
@c(43,'খ')
def _(): Cc=d(45); return cos(Cc/6)-.5*sqrt(2+sqrt(2+sqrt(3)))
@c(43,'গ')
def _():
    a,b=sqrt(3)+1,sqrt(3)-1; cc=sqrt(a*a+b*b-2*a*b*.5); A=acos((b*b+cc*cc-a*a)/(2*b*cc))
    return (cc-sqrt(6))+(degrees(A)-105)
@c(44,'ক')
def _(): t=acos(1/3); return cos(3*t)+23/27
@c(44,'খ')
def _():
    al=R.uniform(-1,1); be=pi/2-al; return (sin(al)-cos(al))-(cos(be)-sin(be))
@c(44,'গ')
def _(): return cosec(d(20))+sqrt(3)*sec(d(20))-4*tan(d(50))
@c(45,'ক')
def _(): return sqrt(3)/sin(d(20))-1/cos(d(20))-4
@c(45,'খ')
def _():
    P,Q,Rr,*_=tri(); K=cos(P)+cos(Rr); return K-1+cos(Q)-4*sin(P/2)*sin(Q/2)*sin(Rr/2)
@c(45,'গ')
def _(): P=pi/2; Q=R.uniform(.2,1.3); Rr=pi-P-Q; return cos(P)+cos(Rr)-sin(Q)
@c(46,'ক')
def _(): x=R.uniform(-.5,.5); return sec(3*x/2)-2*sqrt(2)/sqrt(4+sqrt(8+8*cos(6*x)))
@c(46,'খ')
def _():
    a,b=R.uniform(-1,1),R.uniform(-1,1); cc=sin(2*a)+sin(2*b); dd=cos(2*a)+cos(2*b); return cos(2*a+2*b)-(dd*dd-cc*cc)/(dd*dd+cc*cc)
@c(46,'গ')
def _():
    a,b,g,*_=tri(); return sin(2*a)**2+sin(2*b)**2+sin(2*g)**2-(2-2*cos(2*a)*cos(2*b)*cos(2*g))
@c(47,'ক')
def _(): return tan(d(70))-tan(d(20))-2*tan(d(50))
@c(47,'খ')
def _(): A=pi/2; B=R.uniform(.2,1.3); Cc=pi-A-B; return cos(A)+cos(B)-sin(Cc)
@c(47,'গ')
def _():
    B=acos(sqrt(2/3)); ca=(cos(B)+cos(B)**3)/sqrt(2); sa=(sin(B)-sin(B)**3)/sqrt(2)
    assert abs(ca*ca+sa*sa-1)<1e-12; A=atan2(sa,ca); return abs(cosec(A-B))-3
@c(48,'ক')
def _(): return sin(d(25))+cos(d(25))-sqrt(2)*cos(d(20))
@c(48,'খ')
def _(): return abs(2*sin(d(40))/sin(d(20))-3.7588)+abs(2*sin(d(120))/sin(d(20))-5.0642)-0.0002
@c(48,'গ')
def _(): return tan(d(20))*tan(d(40))*tan(d(80))-sqrt(3)
@c(49,'ক')
def _(): p=R.uniform(-1,1); return cos(2*p)-(1-tan(p)**2)/(1+tan(p)**2)
@c(49,'খ')
def _(): A=2*pi/15; return 16*cos(A)*cos(2*A)*cos(4*A)*cos(7*A)-1
@c(49,'গ')
def _():
    b=R.uniform(.3,1.2); g=atan(2/tan(b)); a=pi-b-g; assert abs(cos(a)-cos(b)*cos(g))<1e-9
    return tan(a)-tan(b)-tan(g)
@c(50,'ক')
def _():
    Rr=pi/4; P=R.uniform(.2,2); Q=pi-P-Rr; p,q,r=sin(P),sin(Q),sin(Rr); return p*p+q*q-r*r-sqrt(2)*p*q
@c(50,'খ')
def _():
    x,y=R.uniform(-1,1),R.uniform(-1,1); a=sin(x)+sin(y); b=cos(x)+cos(y); return cos(x+y)-(b*b-a*a)/(b*b+a*a)
@c(50,'গ')
def _(): A,B,Cc,*_=tri(); return sin(A)**2-sin(B)**2+sin(Cc)**2-2*sin(A)*cos(B)*sin(Cc)
@c(51,'ক')
def _(): b=atan(1/3); return sin(2*b)-3/5
@c(51,'খ')
def _(): F=d(45); return 2*sin(pi+F/4)+sqrt(2-sqrt(2+sqrt(2)))
@c(51,'গ')
def _(): E=d(20); return tan(E)*tan(2*E)*tan(3*E)*tan(4*E)-3
@c(52,'ক')
def _(): return tan(d(75))-2-sqrt(3)
@c(52,'খ')
def _(): X=pi/2; Y=R.uniform(.2,1.3); Z=pi-X-Y; return cos(X)-(sin(Y)-cos(Z))
@c(52,'গ')
def _():
    n=R.uniform(-.8,.8); a=R.uniform(.2,2.5); b=2*atan(sqrt((1+n)/(1-n))*tan(a/2))
    return cos(b)-(cos(a)-n)/(1-n*cos(a))
@c(53,'ক')
def _(): return (cos(d(75))+cos(d(15)))/(cos(d(75))-cos(d(15)))+sqrt(3)
@c(53,'খ')
def _():
    A=R.uniform(.3,1.2); Cc=atan(2/tan(A)); B=pi-A-Cc; return sec(B)-sec(Cc)*sec(A)
@c(53,'গ')
def _():
    B=pi/3; A=R.uniform(.2,1.9); Cc=pi-A-B; a,b,cc=sin(A),sin(B),sin(Cc); s=(a+b+cc)/2; return 4*s*(s-b)-3*cc*a
@c(54,'ক')
def _():
    a,b=R.uniform(1,2),R.uniform(-.9,.9); t=atan(b/a); return (a*cos(t)+b*sin(t))/(a*cos(t)-b*sin(t))-(a*a+b*b)/(a*a-b*b)
@c(54,'খ')
def _(): return (.5*16*pi/2-.5*16)-(4*pi-8)
@c(54,'গ')
def _():
    x,y=R.uniform(-2,2),R.uniform(-2,2); p=sin(x)+sin(y); q=cos(x)+cos(y); return abs(sin((x-y)/2))-.5*sqrt(4-p*p-q*q)
@c(55,'ক')
def _(): return sin(pi-d(105))-(sqrt(6)+sqrt(2))/4
@c(55,'খ')
def _():
    A,B,Cc,a,b,cc,Rr=tri(); return a*a+b*b+cc*cc-8*Rr*Rr*(1+cos(A)*cos(B)*cos(Cc))
@c(55,'গ')
def _():
    Q=pi/3; P=R.uniform(.2,1.9); S=pi-P-Q; PQ,PS,QS=sin(S),sin(Q),sin(P)
    return 1/(PQ+PS)-(3/(PS+PQ+QS)-1/(PS+QS))

bad = []
for q in range(1, 56):
    for p in 'কখগ':
        f = C.get((q, p))
        if f is None: bad.append((q, p, 'MISSING')); continue
        for _ in range(5):
            e = f()
            if e is None or abs(e) > 1e-6: bad.append((q, p, e)); break
print('checked', len(C), 'bad', bad)
