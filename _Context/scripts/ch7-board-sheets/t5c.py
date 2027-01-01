import sys, copy
IN, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], IN, OUT, 'full']
exec(open(sys.path[0] + '/addtop.py', encoding='utf8').read().split('d = docx.Document(SRC)')[0])
from docx.oxml.ns import qn

def h(x): return r'\f{' + x + '}{2}'          # x/2
SP = lambda a, b: rf'2sin{h(a)}cos{h(b)}'     # used as text helpers
S = ('b', 'সমাধান :  ')
def sh(*p): return L(S, 'শর্ত:  ', *p)
BP = 'L.H.S '
DP = ' = R.H.S'
XY, xy = 'x+y', 'x-y'

SOL = {
'৫.১': [sh('$cosα cosβ-sinα sinβ=1⇒cos(α+β)=1⇒α+β=2nπ⇒α=2nπ-β'),
        L('$cotα=cot(2nπ-β)=cot(-β)=-cotβ'),
        L(BP, '$=1+cotα tanβ=1+(-cotβ)tanβ=1-1=0', DP)],
'৫.২': [sh('$cosα cosβ-sinα sinβ=1⇒cos(α+β)=1⇒α+β=2nπ⇒α=2nπ-β'),
        L('$sinα=sin(2nπ-β)=sin(-β)=-sinβ', ';   ', '$cosα=cos(2nπ-β)=cos(-β)=cosβ'),
        L(BP, r'$=sinα cosecβ+cosα secβ=(-sinβ)·\f{1}{sinβ}+cosβ·\f{1}{cosβ}=-1+1=0', DP)],
'৫.৩': [sh(r'$A+B=\f{π}{4}⇒tan(A+B)=tan\f{π}{4}=1'),
        L(r'$⇒\f{tanA+tanB}{1-tanA tanB}=1⇒tanA+tanB=1-tanA tanB⇒tanA+tanB+tanA tanB=1'),
        L(BP, '$=(1+tanA)(1+tanB)=1+(tanA+tanB+tanA tanB)=1+1=2', DP)],
'৫.৪': [sh(r'$C=\f{π}{2}⇒A+B=π-\f{π}{2}=\f{π}{2}⇒\f{A}{2}+\f{B}{2}=\f{π}{4}⇒tan\p{\f{A}{2}+\f{B}{2}}=1'),
        L(r'$⇒\f{tan\f{A}{2}+tan\f{B}{2}}{1-tan\f{A}{2}tan\f{B}{2}}=1⇒tan\f{A}{2}+tan\f{B}{2}+tan\f{A}{2}tan\f{B}{2}=1'),
        L(BP, r'$=\p{1+tan\f{A}{2}}\p{1+tan\f{B}{2}}=1+\p{tan\f{A}{2}+tan\f{B}{2}+tan\f{A}{2}tan\f{B}{2}}=1+1=2', DP)],
'৫.৫': [sh(r'$cotα+cotβ=a⇒\f{1}{tanα}+\f{1}{tanβ}=a⇒\f{tanα+tanβ}{tanα tanβ}=a⇒\f{b}{tanα tanβ}=a⇒tanα tanβ=\f{b}{a}'),
        L(r'$tanθ=tan(α+β)=\f{tanα+tanβ}{1-tanα tanβ}=\f{b}{1-\f{b}{a}}=\f{ab}{a-b}'),
        L(BP, r'$=(a-b)tanθ=(a-b)·\f{ab}{a-b}=ab', DP)],
'৫.৬': [sh(r'$cotβ-cotα=q⇒\f{1}{tanβ}-\f{1}{tanα}=q⇒\f{tanα-tanβ}{tanα tanβ}=q⇒\f{p}{tanα tanβ}=q⇒tanα tanβ=\f{p}{q}'),
        L(r'$cotθ=\f{1}{tan(α-β)}=\f{1+tanα tanβ}{tanα-tanβ}=\f{1+\f{p}{q}}{p}=\f{p+q}{pq}'),
        L(r'$∴cotθ=\f{1}{p}+\f{1}{q}')],
'৫.৭': [sh(r'$m tanx tany=n(tanx+tany)⇒tanx+tany=\f{m}{n}tanx tany', ';   ধরি ', '$tanx tany=P'),
        L(r'$tan(x+y)=p⇒\f{tanx+tany}{1-tanx tany}=p⇒\f{\f{mP}{n}}{1-P}=p'),
        L(r'$⇒mP=np(1-P)=np-npP⇒mP+npP=np⇒P(m+np)=np'),
        L(r'$∴tanx tany=\f{np}{m+np}')],
'৫.৮': [sh(r'$tanβ=4cotα=\f{4}{tanα}⇒tanα tanβ=4'),
        L(BP, r'$=\f{cos(α+β)}{cos(α-β)}=\f{cosα cosβ-sinα sinβ}{cosα cosβ+sinα sinβ}'),
        L('লব ও হরকে ', '$cosα cosβ', ' দিয়ে ভাগ করে:  ', r'$=\f{1-tanα tanβ}{1+tanα tanβ}=\f{1-4}{1+4}=-\f{3}{5}', DP)],
'৫.৯': [sh(r'$P=0⇒tanβ=\f{n sinα cosα}{1-n\u{sin}{2}α}', ';  লব ও হরকে ', r'$\u{cos}{2}α', ' দিয়ে ভাগ করে:'),
        L(r'$tanβ=\f{n tanα}{\u{sec}{2}α-n\u{tan}{2}α}=\f{n tanα}{1+\u{tan}{2}α-n\u{tan}{2}α}=\f{nt}{1+(1-n)\u{t}{2}}', '   (ধরি ', '$t=tanα', ')'),
        L('লব:  ', r'$tanα-tanβ=t-\f{nt}{1+(1-n)\u{t}{2}}=\f{t+(1-n)\u{t}{3}-nt}{1+(1-n)\u{t}{2}}=\f{(1-n)t(1+\u{t}{2})}{1+(1-n)\u{t}{2}}'),
        L('হর:  ', r'$1+tanα tanβ=1+\f{n\u{t}{2}}{1+(1-n)\u{t}{2}}=\f{1+(1-n)\u{t}{2}+n\u{t}{2}}{1+(1-n)\u{t}{2}}=\f{1+\u{t}{2}}{1+(1-n)\u{t}{2}}'),
        L(BP, r'$=tan(α-β)=\f{tanα-tanβ}{1+tanα tanβ}=\f{(1-n)t(1+\u{t}{2})}{1+\u{t}{2}}=(1-n)tanα', DP)],
'৫.১০': [sh(r'$tanθ=k tanφ⇒\f{tanθ}{tanφ}=\f{k}{1}⇒\f{sinθ cosφ}{cosθ sinφ}=\f{k}{1}'),
        L('যোজন-বিয়োজন করে:  ', r'$\f{sinθ cosφ-cosθ sinφ}{sinθ cosφ+cosθ sinφ}=\f{k-1}{k+1}⇒\f{sin(θ-φ)}{sin(θ+φ)}=\f{k-1}{k+1}'),
        L('$θ+φ=α', ' বসিয়ে:  ', r'$\f{sin(θ-φ)}{sinα}=\f{k-1}{k+1}'),
        L(r'$∴sin(θ-φ)=\f{k-1}{k+1}sinα', '  (দেখানো হলো)')],
'৫.১১': [sh(r'$sinx=m siny⇒\f{sinx}{siny}=\f{m}{1}'),
        L('যোজন-বিয়োজন করে:  ', r'$\f{sinx-siny}{sinx+siny}=\f{m-1}{m+1}'),
        L(rf'$⇒\f{{2cos{h(XY)}sin{h(xy)}}}{{2sin{h(XY)}cos{h(xy)}}}=\f{{m-1}}{{m+1}}⇒cot{h(XY)}tan{h(xy)}=\f{{m-1}}{{m+1}}'),
        L(r'$∴tan\f{1}{2}(x-y)=\f{m-1}{m+1}tan\f{1}{2}(x+y)', '  (দেখানো হলো)')],
'৫.১২': [sh(r'$a cos(x+α)=b cos(x-α)⇒\f{cos(x-α)}{cos(x+α)}=\f{a}{b}'),
        L('যোজন-বিয়োজন করে:  ', r'$\f{cos(x-α)+cos(x+α)}{cos(x-α)-cos(x+α)}=\f{a+b}{a-b}'),
        L(r'$⇒\f{2cosx cosα}{2sinx sinα}=\f{a+b}{a-b}⇒cotx cotα=\f{a+b}{a-b}'),
        L(r'$⇒(a-b)cotα=\f{a+b}{cotx}=(a+b)tanx'),
        L('$∴(a+b)tanx=(a-b)cotα', '  (প্রমাণিত)')],
'৫.১৩': [sh(r'$a sin(x+θ)=b sin(x-θ)⇒\f{sin(x+θ)}{sin(x-θ)}=\f{b}{a}'),
        L('যোজন-বিয়োজন করে:  ', r'$\f{sin(x+θ)+sin(x-θ)}{sin(x+θ)-sin(x-θ)}=\f{b+a}{b-a}'),
        L(r'$⇒\f{2sinx cosθ}{2cosx sinθ}=\f{a+b}{b-a}⇒\f{tanx}{tanθ}=\f{a+b}{b-a}⇒(a+b)tanθ=(b-a)tanx⇒(a+b)tanθ-(b-a)tanx=0'),
        L('$∴(a+b)tanθ+(a-b)tanx=0', '  (দেখানো হলো)')],
'৫.১৪': [sh('$sinθ=k cos(θ-α)'),
        L('বিস্তার করে:  ', '$sinθ=k(cosθ cosα+sinθ sinα)⇒sinθ-k sinθ sinα=k cosθ cosα'),
        L('$⇒sinθ(1-k sinα)=k cosθ cosα'),
        L('উভয়পক্ষকে ', '$k sinθ cosα', ' দিয়ে ভাগ করে:  ', r'$\f{1-k sinα}{k cosα}=\f{cosθ}{sinθ}=cotθ'),
        L(r'$∴cotθ=\f{1-k sinα}{k cosα}', '  (দেখানো হলো)')],
'৫.১৫': [sh('$a sin(θ+α)=b sin(θ+β)'),
        L('বিস্তার করে:  ', '$a(sinθ cosα+cosθ sinα)=b(sinθ cosβ+cosθ sinβ)'),
        L('$⇒a sinθ cosα-b sinθ cosβ=b cosθ sinβ-a cosθ sinα⇒sinθ(a cosα-b cosβ)=cosθ(b sinβ-a sinα)'),
        L('উভয়পক্ষকে ', '$sinθ(b sinβ-a sinα)', ' দিয়ে ভাগ করে:  ', r'$cotθ=\f{a cosα-b cosβ}{b sinβ-a sinα}', '  (প্রমাণিত)')],
'৫.১৬': [sh(r'$cos(A+B)sin(C+D)=cos(A-B)sin(C-D)⇒\f{cos(A+B)}{cos(A-B)}=\f{sin(C-D)}{sin(C+D)}'),
        L('বিস্তার করে:  ', r'$\f{cosA cosB-sinA sinB}{cosA cosB+sinA sinB}=\f{sinC cosD-cosC sinD}{sinC cosD+cosC sinD}'),
        L('বামে লব-হরকে ', '$cosA cosB', ', ডানে ', '$sinC cosD', ' দিয়ে ভাগ করে:  ', r'$\f{1-tanA tanB}{1+tanA tanB}=\f{1-cotC tanD}{1+cotC tanD}'),
        L('ধরি ', '$x=tanA tanB, y=cotC tanD', ':  ', '$(1-x)(1+y)=(1-y)(1+x)⇒1+y-x-xy=1+x-y-xy⇒2y=2x⇒y=x'),
        L(r'$⇒cotC tanD=tanA tanB⇒\f{tanD}{tanC}=tanA tanB'),
        L('$∴tanD=tanA tanB tanC')],
'৫.১৭': [sh(r'$tanβ=\f{2sinα sinγ}{sin(α+γ)}⇒cotβ=\f{sin(α+γ)}{2sinα sinγ}'),
        L(r'$⇒cotβ=\f{sinα cosγ+cosα sinγ}{2sinα sinγ}=\f{1}{2}\p{\f{cosγ}{sinγ}+\f{cosα}{sinα}}=\f{1}{2}(cotγ+cotα)'),
        L(BP, '$=cotα+cotγ=2cotβ', DP)],
'৫.১৮': [sh(r'$sinA=\f{1}{\s{2}}, sinB=\f{1}{\s{3}}'),
        L(BP, r'$=tan\f{A+B}{2}cot\f{A-B}{2}=\f{sin\f{A+B}{2}cos\f{A-B}{2}}{cos\f{A+B}{2}sin\f{A-B}{2}}=\f{2sin\f{A+B}{2}cos\f{A-B}{2}}{2cos\f{A+B}{2}sin\f{A-B}{2}}=\f{sinA+sinB}{sinA-sinB}'),
        L(r'$=\f{\f{1}{\s{2}}+\f{1}{\s{3}}}{\f{1}{\s{2}}-\f{1}{\s{3}}}=\f{\s{3}+\s{2}}{\s{3}-\s{2}}', '   (লব-হরকে ', r'$\s{6}', ' দিয়ে গুণ করে)'),
        L(r'$=\f{\u{(\s{3}+\s{2})}{2}}{3-2}=3+2+2\s{6}=5+2\s{6}', DP)],
'৫.১৯': [sh(rf'$sinx+siny=1⇒2sin{h(XY)}cos{h(xy)}=1', ' … (i)'),
        L(rf'$cosx+cosy=0⇒2cos{h(XY)}cos{h(xy)}=0', ' … (ii)'),
        L('(i) থেকে ', rf'$cos{h(xy)}≠0', ';  (ii) ÷ (i) করে:  ', rf'$cot{h(XY)}=0'),
        L(rf'$⇒{h(XY)}=\f{{π}}{{2}}', '  (মুখ্য মান)  ', '$⇒x+y=π', '  (প্রমাণিত)')],
'৫.২০': [sh(rf'$cosx+cosy=a⇒2cos{h(XY)}cos{h(xy)}=a', ' … (i)'),
        L(rf'$sinx+siny=b⇒2sin{h(XY)}cos{h(xy)}=b', ' … (ii)'),
        L('(ii) ÷ (i) করে:  ', rf'$tan{h(XY)}=\f{{b}}{{a}}'),
        L(rf'$cos(x+y)=\f{{1-\u{{tan}}{{2}}{h(XY)}}}{{1+\u{{tan}}{{2}}{h(XY)}}}=\f{{1-\f{{\u{{b}}{{2}}}}{{\u{{a}}{{2}}}}}}{{1+\f{{\u{{b}}{{2}}}}{{\u{{a}}{{2}}}}}}', '   [', r'$cos2θ=\f{1-\u{tan}{2}θ}{1+\u{tan}{2}θ}', ']'),
        L(r'$∴cos(x+y)=\f{\u{a}{2}-\u{b}{2}}{\u{a}{2}+\u{b}{2}}')],
'৫.২১': [sh(rf'$sinx+siny=a⇒2sin{h(XY)}cos{h(xy)}=a', ' … (i)'),
        L(rf'$cosx+cosy=b⇒2cos{h(XY)}cos{h(xy)}=b', ' … (ii)'),
        L('(i) ÷ (ii) করে:  ', rf'$tan{h(XY)}=\f{{a}}{{b}}'),
        L(rf'$cos(x+y)=\f{{1-\u{{tan}}{{2}}{h(XY)}}}{{1+\u{{tan}}{{2}}{h(XY)}}}=\f{{1-\f{{\u{{a}}{{2}}}}{{\u{{b}}{{2}}}}}}{{1+\f{{\u{{a}}{{2}}}}{{\u{{b}}{{2}}}}}}', '   [', r'$cos2θ=\f{1-\u{tan}{2}θ}{1+\u{tan}{2}θ}', ']'),
        L(r'$∴cos(x+y)=\f{\u{b}{2}-\u{a}{2}}{\u{b}{2}+\u{a}{2}}')],
'৫.২২': [sh('$sinα+sinβ=a', ' … (i),   ', '$cosα+cosβ=b', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$\u{(sinα+sinβ)}{2}+\u{(cosα+cosβ)}{2}=\u{a}{2}+\u{b}{2}'),
        L(r'$⇒(\u{sin}{2}α+\u{cos}{2}α)+(\u{sin}{2}β+\u{cos}{2}β)+2(cosα cosβ+sinα sinβ)=\u{a}{2}+\u{b}{2}'),
        L(r'$⇒1+1+2cos(α-β)=\u{a}{2}+\u{b}{2}'),
        L(r'$∴cos(α-β)=\f{\u{a}{2}+\u{b}{2}-2}{2}')],
'৫.২৩': [sh('$sinx+siny=a', ' … (i),   ', '$cosx+cosy=b', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$(\u{sin}{2}x+\u{cos}{2}x)+(\u{sin}{2}y+\u{cos}{2}y)+2(cosx cosy+sinx siny)=\u{a}{2}+\u{b}{2}'),
        L(r'$⇒2+2cos(x-y)=\u{a}{2}+\u{b}{2}⇒cos(x-y)=\f{\u{a}{2}+\u{b}{2}-2}{2}'),
        L(rf'$2\u{{sin}}{{2}}{h(xy)}=1-cos(x-y)=1-\f{{\u{{a}}{{2}}+\u{{b}}{{2}}-2}}{{2}}=\f{{4-\u{{a}}{{2}}-\u{{b}}{{2}}}}{{2}}'),
        L(rf'$⇒\u{{sin}}{{2}}{h(xy)}=\f{{4-\u{{a}}{{2}}-\u{{b}}{{2}}}}{{4}}'),
        L(rf'$∴sin{h(xy)}=±\f{{1}}{{2}}\s{{4-\u{{a}}{{2}}-\u{{b}}{{2}}}}', '  (দেখানো হলো)')],
'৫.২৪': [sh('$sinC+sinD=p', ' … (i),   ', '$cosC+cosD=q', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$(\u{sin}{2}C+\u{cos}{2}C)+(\u{sin}{2}D+\u{cos}{2}D)+2(cosC cosD+sinC sinD)=\u{p}{2}+\u{q}{2}'),
        L(r'$⇒2+2cos(C-D)=\u{p}{2}+\u{q}{2}⇒cos(C-D)=\f{\u{p}{2}+\u{q}{2}-2}{2}'),
        L(r'$2\u{sin}{2}\f{C-D}{2}=1-cos(C-D)=1-\f{\u{p}{2}+\u{q}{2}-2}{2}=\f{4-\u{p}{2}-\u{q}{2}}{2}'),
        L(r'$⇒\u{sin}{2}\f{C-D}{2}=\f{4-\u{p}{2}-\u{q}{2}}{4}'),
        L(r'$∴sin\f{C-D}{2}=±\f{1}{2}\s{4-\u{p}{2}-\u{q}{2}}', '  (প্রমাণিত)')],
'৫.২৫': [sh(r'$f(α)+f(β)=a⇒cosα+cosβ=a⇒2cos\f{α+β}{2}cos\f{α-β}{2}=a', ' … (i)'),
        L(r'$f\p{\f{π}{2}-α}+f\p{\f{π}{2}-β}=b⇒sinα+sinβ=b⇒2sin\f{α+β}{2}cos\f{α-β}{2}=b', ' … (ii)'),
        L('(ii) ÷ (i) করে:  ', r'$tan\f{α+β}{2}=\f{b}{a}'),
        L(r'$\u{sin}{2}\f{α+β}{2}=\f{\u{tan}{2}\f{α+β}{2}}{1+\u{tan}{2}\f{α+β}{2}}=\f{\f{\u{b}{2}}{\u{a}{2}}}{1+\f{\u{b}{2}}{\u{a}{2}}}=\f{\u{b}{2}}{\u{a}{2}+\u{b}{2}}', '   [', r'$\u{sin}{2}θ=\f{\u{tan}{2}θ}{1+\u{tan}{2}θ}', ']'),
        L(r'$∴sin\f{α+β}{2}=±\f{b}{\s{\u{a}{2}+\u{b}{2}}}', '  (দেখানো হলো)')],
'৫.২৬': [sh(r'$sinA+cosA=sinB+cosB⇒sinA-sinB=cosB-cosA'),
        L(r'$⇒2cos\f{A+B}{2}sin\f{A-B}{2}=2sin\f{A+B}{2}sin\f{A-B}{2}'),
        L('$A≠B', ' বলে ', r'$sin\f{A-B}{2}≠0', ';  উভয়পক্ষ থেকে কেটে:  ', r'$cos\f{A+B}{2}=sin\f{A+B}{2}⇒tan\f{A+B}{2}=1=tan\f{π}{4}'),
        L(r'$⇒\f{A+B}{2}=\f{π}{4}', '  (মুখ্য মান)  ', r'$⇒A+B=\f{π}{2}', '  (দেখানো হলো)')],
'৫.২৭': [sh(r'$X=Y⇒sinα-cosα=cosβ-sinβ⇒sinα+sinβ=cosα+cosβ'),
        L(r'$⇒2sin\f{α+β}{2}cos\f{α-β}{2}=2cos\f{α+β}{2}cos\f{α-β}{2}'),
        L(r'$cos\f{α-β}{2}≠0', ' ধরে কেটে:  ', r'$sin\f{α+β}{2}=cos\f{α+β}{2}⇒tan\f{α+β}{2}=1=tan\f{π}{4}'),
        L(r'$⇒\f{α+β}{2}=\f{π}{4}', '  (মুখ্য মান)  ', '$⇒2(α+β)=π', '  (দেখানো হলো)')],
'৫.২৮': [sh('$a cosα+b sinα=a cosβ+b sinβ⇒a(cosα-cosβ)=b(sinβ-sinα)'),
        L(r'$⇒a·2sin\f{α+β}{2}sin\f{β-α}{2}=b·2cos\f{α+β}{2}sin\f{β-α}{2}'),
        L('$α≠β', ' বলে ', r'$sin\f{β-α}{2}≠0', ';  উভয়পক্ষ থেকে কেটে:  ', r'$a sin\f{α+β}{2}=b cos\f{α+β}{2}⇒tan\f{α+β}{2}=\f{b}{a}'),
        L(r'$cos(α+β)=\f{1-\u{tan}{2}\f{α+β}{2}}{1+\u{tan}{2}\f{α+β}{2}}=\f{1-\f{\u{b}{2}}{\u{a}{2}}}{1+\f{\u{b}{2}}{\u{a}{2}}}=\f{\u{a}{2}-\u{b}{2}}{\u{a}{2}+\u{b}{2}}', '  (দেখানো হলো)')],
'৫.২৯': [sh(r'$φ\p{\f{π}{2}-x}=cos\p{\f{π}{2}-x}=sinx', ',  ', r'$φ\p{\f{π}{2}-y}=siny'),
        L('$p cosx+q cosy=r', ' … (i),   ', '$p sinx+q siny=r', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$\u{p}{2}(\u{cos}{2}x+\u{sin}{2}x)+\u{q}{2}(\u{cos}{2}y+\u{sin}{2}y)+2pq(cosx cosy+sinx siny)=2\u{r}{2}'),
        L(r'$⇒\u{p}{2}+\u{q}{2}+2pq cos(x-y)=2\u{r}{2}⇒cos(x-y)=\f{2\u{r}{2}-\u{p}{2}-\u{q}{2}}{2pq}'),
        L(r'$2\u{cos}{2}\f{x-y}{2}=1+cos(x-y)=\f{2pq+2\u{r}{2}-\u{p}{2}-\u{q}{2}}{2pq}=\f{2\u{r}{2}-\u{(p-q)}{2}}{2pq}'),
        L(r'$∴φ\p{\f{x-y}{2}}=cos\f{x-y}{2}=±\s{\f{2\u{r}{2}-\u{(p-q)}{2}}{4pq}}', '  (দেখানো হলো)')],
'৫.৩০': [sh('$m sinα+n sinβ=P', ' … (i),   ', '$m cosα+n cosβ=P', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$\u{m}{2}(\u{sin}{2}α+\u{cos}{2}α)+\u{n}{2}(\u{sin}{2}β+\u{cos}{2}β)+2mn(cosα cosβ+sinα sinβ)=2\u{P}{2}'),
        L(r'$⇒\u{m}{2}+\u{n}{2}+2mn cos(α-β)=2\u{P}{2}⇒cos(α-β)=\f{2\u{P}{2}-\u{m}{2}-\u{n}{2}}{2mn}'),
        L(r'$2\u{cos}{2}\f{α-β}{2}=1+cos(α-β)=\f{2mn+2\u{P}{2}-\u{m}{2}-\u{n}{2}}{2mn}=\f{2\u{P}{2}-\u{(m-n)}{2}}{2mn}'),
        L(r'$∴cos\f{α-β}{2}=±\s{\f{2\u{P}{2}-\u{(m-n)}{2}}{4mn}}', '  (দেখানো হলো)')],
'৫.৩১': [sh('$sin2α+sin2β=Q⇒2sin(α+β)cos(α-β)=Q', ' … (i)'),
        L('$cos2α+cos2β=P⇒2cos(α+β)cos(α-β)=P', ' … (ii)'),
        L('(i) ÷ (ii) করে:  ', r'$tan(α+β)=\f{Q}{P}'),
        L(r'$\u{cos}{2}(α+β)=\f{1}{1+\u{tan}{2}(α+β)}=\f{1}{1+\f{\u{Q}{2}}{\u{P}{2}}}=\f{\u{P}{2}}{\u{P}{2}+\u{Q}{2}}', '   [', r'$\u{cos}{2}θ=\f{1}{1+\u{tan}{2}θ}', ']'),
        L(r'$∴cos(α+β)=±\f{P}{\s{\u{P}{2}+\u{Q}{2}}}', '  (দেখানো হলো)')],
'৫.৩২': [sh('$p+q=c⇒sin2α+sin2β=c⇒2sin(α+β)cos(α-β)=c', ' … (i)'),
        L('$r+s=d⇒cos2α+cos2β=d⇒2cos(α+β)cos(α-β)=d', ' … (ii)'),
        L('(i) ÷ (ii) করে:  ', r'$tan(α+β)=\f{c}{d}'),
        L(r'$cos(2α+2β)=cos2(α+β)=\f{1-\u{tan}{2}(α+β)}{1+\u{tan}{2}(α+β)}=\f{1-\f{\u{c}{2}}{\u{d}{2}}}{1+\f{\u{c}{2}}{\u{d}{2}}}=\f{\u{d}{2}-\u{c}{2}}{\u{d}{2}+\u{c}{2}}', '  (দেখানো হলো)')],
'৫.৩৩': [sh(r'$\s{2}cosA=cosB+\u{cos}{3}B=cosB(1+\u{cos}{2}B)', ' … (i)'),
        L(r'$\s{2}sinA=sinB-\u{sin}{3}B=sinB(1-\u{sin}{2}B)=sinB \u{cos}{2}B', ' … (ii)'),
        L('বর্গ করে যোগ করি:  ', r'$2(\u{cos}{2}A+\u{sin}{2}A)=\u{cos}{2}B\u{(1+\u{cos}{2}B)}{2}+\u{sin}{2}B \u{cos}{4}B'),
        L('ধরি ', r'$c=\u{cos}{2}B', ':  ', r'$2=c\u{(1+c)}{2}+(1-c)\u{c}{2}=c+2\u{c}{2}+\u{c}{3}+\u{c}{2}-\u{c}{3}=c+3\u{c}{2}'),
        L(r'$⇒3\u{c}{2}+c-2=0⇒(3c-2)(c+1)=0⇒c=\f{2}{3}', '  (', '$c=-1', ' অগ্রহণযোগ্য)  ', r'$⇒\u{cos}{2}B=\f{2}{3}, \u{sin}{2}B=\f{1}{3}'),
        L(r'$\s{2}sin(A-B)=\s{2}sinA cosB-\s{2}cosA sinB=sinB \u{cos}{2}B·cosB-cosB(1+\u{cos}{2}B)sinB=-sinB cosB'),
        L(r'$⇒2\u{sin}{2}(A-B)=\u{sin}{2}B \u{cos}{2}B=\f{1}{3}·\f{2}{3}=\f{2}{9}⇒\u{sin}{2}(A-B)=\f{1}{9}⇒sin(A-B)=±\f{1}{3}'),
        L('$∴cosec(A-B)=±3', '  (প্রমাণিত)')],
'৫.৩৪': [sh(r'$sinθ+sinφ=\s{3}(cosφ-cosθ)'),
        L(r'$⇒2sin\f{θ+φ}{2}cos\f{θ-φ}{2}=\s{3}·2sin\f{θ+φ}{2}sin\f{θ-φ}{2}'),
        L(r'$sin\f{θ+φ}{2}≠0', ' ধরে কেটে:  ', r'$cos\f{θ-φ}{2}=\s{3}sin\f{θ-φ}{2}⇒tan\f{θ-φ}{2}=\f{1}{\s{3}}=tan30°'),
        L('$θ-φ', ' সূক্ষ্মকোণ বলে  ', r'$\f{θ-φ}{2}=30°⇒θ-φ=60°'),
        L(BP, r'$=sin3θ+sin3φ=2sin\f{3(θ+φ)}{2}cos\f{3(θ-φ)}{2}=2sin\f{3(θ+φ)}{2}cos90°=0', DP),
        L('(', r'$sin\f{θ+φ}{2}=0', ' হলে ', r'$\f{θ+φ}{2}=nπ⇒sin\f{3(θ+φ)}{2}=sin3nπ=0', ', তখনও ফল একই)')],
}


# ---- no step without context ----
SOL['৫.১৬']=[sh('$cos(A+B)sin(C+D)=cos(A-B)sin(C-D)'),
  L(r'$⇒\f{cos(A-B)}{cos(A+B)}=\f{sin(C+D)}{sin(C-D)}'),
  L('যোজন-বিয়োজন করে:  ',r'$\f{cos(A-B)+cos(A+B)}{cos(A-B)-cos(A+B)}=\f{sin(C+D)+sin(C-D)}{sin(C+D)-sin(C-D)}'),
  L(r'$⇒\f{2cosA cosB}{2sinA sinB}=\f{2sinC cosD}{2cosC sinD}'),
  L(r'$⇒cotA cotB=tanC cotD'),
  L(r'$⇒\f{1}{tanA tanB}=\f{tanC}{tanD}'),
  L('$∴tanD=tanA tanB tanC')]
SOL['৫.৬'][1]=L('দেওয়া আছে, ','$θ=α-β'); SOL['৫.৬'].insert(2,L(r'$∴cotθ=\f{1}{tan(α-β)}=\f{1+tanα tanβ}{tanα-tanβ}=\f{1+\f{p}{q}}{p}=\f{p+q}{pq}'))
SOL['৫.৭']=[sh(r'$m tanx tany=n(tanx+tany)⇒tanx+tany=\f{m}{n}tanx tany',' … (i)'),
  L('আবার, ','$tan(x+y)=p'),
  L(r'$⇒\f{tanx+tany}{1-tanx tany}=p⇒tanx+tany=p(1-tanx tany)'),
  L('(i) থেকে মান বসিয়ে:  ',r'$\f{m}{n}tanx tany=p-p tanx tany'),
  L('উভয়পক্ষকে ','$n',' দিয়ে গুণ করে:  ','$m tanx tany=np-np tanx tany⇒m tanx tany+np tanx tany=np⇒(m+np)tanx tany=np'),
  L(r'$∴tanx tany=\f{np}{m+np}')]
T=r'\u{tan}{2}α'; DD=r'1+(1-n)'+T
SOL['৫.৯']=[sh(r'$P=0⇒tanβ=\f{n sinα cosα}{1-n\u{sin}{2}α}'),
  L('লব ও হরকে ',r'$\u{cos}{2}α',' দিয়ে ভাগ করে:  ',rf'$tanβ=\f{{n tanα}}{{\u{{sec}}{{2}}α-n{T}}}'),
  L(rf'$⇒tanβ=\f{{n tanα}}{{1+{T}-n{T}}}','   (',rf'$\u{{sec}}{{2}}α=1+{T}',')'),
  L(rf'$⇒tanβ=\f{{n tanα}}{{{DD}}}',' … (i)'),
  L('L.H.S ',r'$=tan(α-β)=\f{tanα-tanβ}{1+tanα tanβ}'),
  L('(i) থেকে ','$tanβ',' এর মান বসিয়ে:  ',rf'$=\f{{tanα-\f{{n tanα}}{{{DD}}}}}{{1+tanα·\f{{n tanα}}{{{DD}}}}}'),
  L('লব ও হরকে ','$'+DD,' দিয়ে গুণ করে:  ',rf'$=\f{{tanα+(1-n)\u{{tan}}{{3}}α-n tanα}}{{{DD}+n{T}}}=\f{{(1-n)tanα+(1-n)\u{{tan}}{{3}}α}}{{1+{T}}}=\f{{(1-n)tanα(1+{T})}}{{1+{T}}}=(1-n)tanα',DP)]
SOL['৫.১৮'][1]=L(BP,r'$=tan\f{A+B}{2}cot\f{A-B}{2}=\f{sin\f{A+B}{2}cos\f{A-B}{2}}{cos\f{A+B}{2}sin\f{A-B}{2}}')
SOL['৫.১৮'][2:]=[L('লব ও হরকে 2 দিয়ে গুণ করে:  ',r'$=\f{2sin\f{A+B}{2}cos\f{A-B}{2}}{2cos\f{A+B}{2}sin\f{A-B}{2}}=\f{sinA+sinB}{sinA-sinB}'),
  L('মান বসিয়ে:  ',r'$=\f{\f{1}{\s{2}}+\f{1}{\s{3}}}{\f{1}{\s{2}}-\f{1}{\s{3}}}'),
  L('লব ও হরকে ',r'$\s{6}',' দিয়ে গুণ করে:  ',r'$=\f{\s{3}+\s{2}}{\s{3}-\s{2}}'),
  L('লব ও হরকে ',r'$(\s{3}+\s{2})',' দিয়ে গুণ করে:  ',r'$=\f{\u{(\s{3}+\s{2})}{2}}{3-2}=3+2+2\s{6}=5+2\s{6}',DP)]
for k in ('৫.১৯','৫.২০','৫.২১','৫.২৫','৫.৩১','৫.৩২'): SOL[k][1]=[('t','আবার, ')]+SOL[k][1]
for k,f in (('৫.২৩',r'$2\u{sin}{2}θ=1-cos2θ'),('৫.২৪',r'$2\u{sin}{2}θ=1-cos2θ'),('৫.২৯',r'$2\u{cos}{2}θ=1+cos2θ'),('৫.৩০',r'$2\u{cos}{2}θ=1+cos2θ')):
  i=[j for j,l in enumerate(SOL[k]) if isinstance(l[0],str) and l[0].startswith((r'2\u{sin}',r'2\u{cos}'))][0]
  SOL[k].insert(i,L('সূত্র:  ',f)); SOL[k][i+1]=[('t','∴ ')]+SOL[k][i+1]
q=SOL['৫.৩৩']
SOL['৫.৩৩']=[q[0],[('t','আবার, ')]+q[1],q[2],
  L('ধরি ',r'$\u{cos}{2}B=c',' ;  তাহলে ',r'$\u{sin}{2}B=1-c'),
  L(r'$\u{cos}{2}A+\u{sin}{2}A=1',' এবং ','$c',' বসিয়ে:  ',r'$2=c\u{(1+c)}{2}+(1-c)\u{c}{2}=c+2\u{c}{2}+\u{c}{3}+\u{c}{2}-\u{c}{3}=c+3\u{c}{2}'),
  L(r'$⇒3\u{c}{2}+c-2=0⇒(3c-2)(c+1)=0⇒c=\f{2}{3}','  (',r'$\u{cos}{2}B',' ঋণাত্মক হয় না, তাই ','$c≠-1',')'),
  L(r'$∴\u{cos}{2}B=\f{2}{3}, \u{sin}{2}B=1-\f{2}{3}=\f{1}{3}'),
  L('এখন, ',r'$\s{2}sin(A-B)=\s{2}sinA cosB-\s{2}cosA sinB'),
  L('(i) ও (ii) থেকে মান বসিয়ে:  ',r'$=sinB \u{cos}{2}B·cosB-cosB(1+\u{cos}{2}B)sinB=sinB cosB(\u{cos}{2}B-1-\u{cos}{2}B)=-sinB cosB'),
  L('উভয়পক্ষকে বর্গ করে:  ',r'$2\u{sin}{2}(A-B)=\u{sin}{2}B \u{cos}{2}B=\f{1}{3}·\f{2}{3}=\f{2}{9}⇒\u{sin}{2}(A-B)=\f{1}{9}⇒sin(A-B)=±\f{1}{3}'),
  q[-1]]
for k in ('৫.২৮','৫.৩২'): SOL[k].insert(-1,L('সূত্র:  ',r'$cos2θ=\f{1-\u{tan}{2}θ}{1+\u{tan}{2}θ}'))
# ---- one step per line ----
def cut(m):
    """math string -> [(kind, piece)] kind: '' start, 'n' new line, 'e' continued '=' line"""
    out=[]; buf=''; dep=0; eq=0; kind=''; i=0
    while i < len(m):
        c=m[i]
        if c=='{': dep+=1
        if c=='}': dep-=1
        if dep==0 and c=='⇒' and buf.strip():
            out.append((kind,buf)); buf=''; kind='n'; eq=0
        elif dep==0 and m.startswith(', ',i):
            out.append((kind,buf)); buf=''; kind='n'; eq=0; i+=2; continue
        elif dep==0 and c=='=':
            if eq>=1:
                out.append((kind,buf)); buf=''; kind='e'
            eq+=1
        buf+=c; i+=1
    out.append((kind,buf)); return out
ENDS=('করে:','করি:','কেটে:','বসিয়ে:')
def explode(items):
    # formula hint [ ... ] becomes its own line first
    lines=[]
    for k,it in enumerate(items):
        if isinstance(it,tuple) and it[1].strip()=='[':
            lines.append(['n',[('t','সূত্র:  '),items[k+1]]]); items=items[:k]+[x for x in items[k+3:]]; break
    cur=[]; kind='n'
    def flush(nk):
        nonlocal cur,kind
        if cur: lines.append([kind,cur])
        cur=[]; kind=nk
    for it in items:
        if isinstance(it,tuple):
            tx=it[1]; st=tx.strip()
            if st in (',',';',':'):
                flush('n'); continue
            if ';' in tx:
                a,b=tx.split(';',1)
                if a.strip(): cur.append((it[0],a))
                flush('n'); tx=b.lstrip(); st=tx.strip()
                if not st: continue
            if st.endswith('(i),'):
                cur.append((it[0],tx.rstrip().rstrip(','))); flush('n'); continue
            cur.append((it[0],tx if cur else tx.lstrip()))
            if st.endswith(ENDS): flush('n')
        else:
            for j,(k,pc) in enumerate(cut(it)):
                if k: flush(k)
                elif pc.startswith('⇒') and cur: flush('n')
                elif pc.startswith('=') and not cur: kind='e'
                cur.append(pc)
    flush('n')
    return lines
d = docx.Document(IN)
body = d.element.body
def t(e): return ''.join(x.text or '' for x in e.iter(qn('w:t')))
def is_sol(e):
    if e.tag != qn('w:p'): return False
    ind = e.find(f"{qn('w:pPr')}/{qn('w:ind')}")
    return ind is not None and ind.get(qn('w:left')) == '120'
done = 0
for p in list(body):
    if p.tag != qn('w:p'): continue
    m = re.match(r'সমস্যা (৫\.\S+) :', t(p))
    if not m: continue
    num = m.group(1)
    old = []
    nx = p.getnext()
    while nx is not None and is_sol(nx):
        old.append(nx); nx = nx.getnext()
    assert old, num
    for e in old: body.remove(e)
    lines = [x for ln in SOL[num] for x in explode(ln)]
    anchor = p; n = len(lines)
    for k, (kd, ln) in enumerate(lines):
        e = sol(ln, last=not (k < 2 or k == n - 2))
        if kd == 'e': e.find(f"{qn('w:pPr')}/{qn('w:ind')}").set(qn('w:left'), '480')
        e.append(etree.fromstring(f'<root {NS}>' + trun('\u200b') + '</root>')[0])
        anchor.addnext(e); anchor = e
    done += 1
print('type 5 solutions rewritten:', done, 'of', len(SOL))
d.save(OUT)
