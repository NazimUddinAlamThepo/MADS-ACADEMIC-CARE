# -*- coding: utf-8 -*-
START = 8
TITLE = 'Lecture Sheet : গুণিতক কোণ — শর্তসাপেক্ষ প্রমাণ (টাইপ ৮)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-08']
OUT = 't08'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


def M(n, q, tag, lines):
    SREF[q] = 'MCQ %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৮ : গুণিতক কোণ — শর্তসাপেক্ষ প্রমাণ'),
('C', '৮.১  যে সূত্রগুলো বারবার লাগবে'),
('BOX', 0, [
 r'$tanθ=t$ দেওয়া থাকলে:     $sin2θ=\frac{2t}{1+t^{2}}$          $cos2θ=\frac{1-t^{2}}{1+t^{2}}$          $tan2θ=\frac{2t}{1-t^{2}}$',
 r'$cos2θ$ দেওয়া থাকলে:     $tan^{2}θ=\frac{1-cos2θ}{1+cos2θ}$',
 r'$sinx+siny=a$,  $cosx+cosy=b$:     $a=2sin\frac{x+y}{2}cos\frac{x-y}{2}$,    $b=2cos\frac{x+y}{2}cos\frac{x-y}{2}$',
 r'$a+b+c=0$ হলে   $a^{3}+b^{3}+c^{3}=3abc$']),
('C', '৮.২  দ্রুত অভেদ (MCQ)'),
]

M(1, 'cosec 2A − cot 2A = ?   (a) tan A   (b) tan 2A   (c) cot A   (d) cot 2A', '', [
 r'$\frac{1-cos2A}{sin2A}=\frac{2sin^{2}A}{2sinA cosA}=tanA$   ⇒   উত্তর $[[(a)]]$'])

M(2, '$tan2θ-tanθ$ এর মান কোনটি?   (a) $cosec2θ$   (b) $tanθ cosθ$   (c) $sin2θ$   (d) $tanθ sec2θ$', '', [
 r'$\frac{sin2θ cosθ-cos2θ sinθ}{cos2θ cosθ}=\frac{sin(2θ-θ)}{cos2θ cosθ}=\frac{sinθ}{cosθ}·\frac{1}{cos2θ}=tanθ sec2θ$   ⇒   $[[(d)]]$'])

M(5, 'tan(45° + A) + tan(45° − A) = ?   (a) sec 2A   (b) cos 2A   (c) 2 cos 2A   (d) 2 sec 2A', '', [
 r'$t=tanA$:   $\frac{1+t}{1-t}+\frac{1-t}{1+t}=\frac{(1+t)^{2}+(1-t)^{2}}{1-t^{2}}=\frac{2(1+t^{2})}{1-t^{2}}=\frac{2}{cos2A}=2sec2A$   ⇒   $[[(d)]]$'])

M(6, '$\\frac{4tan ^{2} x}{1+tan ^{2} x}$ = ?   (a) sin² 2x   (b) tan² 2x   (c) 2 tan x sin 2x   (d) None', '', [
 r'$=2tanx·\frac{2tanx}{1+tan^{2}x}=2tanx sin2x$   ⇒   $[[(c)]]$'])

M(7, '(1 + sec 2A)$\\sqrt{sec ^{2} A-1}$ = ?   (a) cos A   (b) sec A   (c) tan A   (d) tan 2A', '', [
 r'$\sqrt{sec^{2}A-1}=tanA$  ($tanA>0$ ধরে);    $(1+sec2A)tanA=\frac{2cos^{2}A}{cos2A}·\frac{sinA}{cosA}=\frac{sin2A}{cos2A}=tan2A$   ⇒   $[[(d)]]$'])

M(8, '$sinθ sin(60°-θ) sin(60°+θ)=$?   (a) $sin3θ$   (b) $\\frac{1}{4} sinθ$   (c) $\\frac{1}{4} sin3θ$   (d) $\\frac{1}{4} cos3θ$', '', [
 r'$sinθ(sin^{2}60°-sin^{2}θ)=sinθ(\frac{3}{4}-sin^{2}θ)=\frac{1}{4}(3sinθ-4sin^{3}θ)=\frac{1}{4}sin3θ$   ⇒   $[[(c)]]$'])

M(11, '$sin^{3}x+sin^{3}(120°+x)+sin^{3}(240°+x)=$?   (a) $-3 sin3x$   (b) $-\\frac{1}{4} sin3x$   (c) $\\frac{3}{4} sin3x$   (d) $-\\frac{3}{4} sin3x$   (e) $-\\frac{1}{3} sin3x$', "RUET'11-12", [
 r'$4sin^{3}y=3siny-sin3y$;   তিনটি sin এর যোগফল $0$,   তিনটি $sin3y$ সবই $sin3x$',
 r'যোগফল $=\frac{1}{4}(0-3sin3x)=-\frac{3}{4}sin3x$   ⇒   $[[(d)]]$'])

M(12, '$sin^{2}(60°+A)+sin^{2}A+sin^{2}(60°-A)$ এর মান কত হবে?   (a) $-\\frac{3}{2}$   (b) $\\frac{3}{2}$   (c) $-\\frac{1}{2}$   (d) $\\frac{1}{2}$   (e) $\\frac{3}{4}$', "CUET'25-26", [
 r'$=\frac{1}{2}\{3-cos(120°+2A)-cos2A-cos(120°-2A)\}=\frac{1}{2}\{3-(-cos2A)-cos2A\}=\frac{3}{2}$   ⇒   $[[(b)]]$'])

M(17, '$cos^{2}A+cos^{2}(A+\\frac{π}{3})+cos^{2}(A-\\frac{π}{3})$ এর মান কোনটি?   (a) $\\frac{3}{2}$   (b) $\\frac{3}{2}+1$   (c) $\\frac{1}{2}+5$   (d) $\\frac{5}{7}$   (e) $\\frac{7}{9}$', "KUET'17-18; IUT'17-18", [
 r'$cos^{2}y=\frac{1}{2}(1+cos2y)$:   $=\frac{3}{2}+\frac{1}{2}\{cos2A+cos(2A+120°)+cos(2A-120°)\}$',
 r'$cos(2A+120°)+cos(2A-120°)=2cos2A cos120°=-cos2A$   ⇒   বন্ধনী $=0$   ⇒   $\frac{3}{2}$,   $[[(a)]]$'])

M(13, 'যদি fₖ(x) = $\\frac{1}{k}$(sinᵏx + cosᵏx), যেখানে x ∈ ℝ এবং k ≥ 1, তাহলে f₄(x) − f₆(x) = ?   (a) $\\frac{1}{6}$   (b) $\\frac{1}{3}$   (c) $\\frac{1}{4}$   (d) $\\frac{1}{12}$', '', [
 r'ধরি $p=sin^{2}x cos^{2}x$:   $sin^{4}x+cos^{4}x=1-2p$;    $sin^{6}x+cos^{6}x=(sin^{2}x+cos^{2}x)^{3}-3p(sin^{2}x+cos^{2}x)=1-3p$',
 r'$f_{4}-f_{6}=\frac{1-2p}{4}-\frac{1-3p}{6}=\frac{1}{4}-\frac{p}{2}-\frac{1}{6}+\frac{p}{2}=\frac{1}{12}$   ⇒   $[[(d)]]$'])

D += [('C', '৮.৩  tan এর মান বা সম্পর্ক দেওয়া')]

X(9, 'tan θ = $\\frac{1}{2}$ হলে প্রমাণ কর যে, 10 sin 2θ − 6 tan 2θ + 5 cos 2θ = 3', "BIT'01-02", [
 r'$sin2θ=\frac{2·\frac{1}{2}}{1+\frac{1}{4}}=\frac{4}{5}$;     $tan2θ=\frac{1}{1-\frac{1}{4}}=\frac{4}{3}$;     $cos2θ=\frac{1-\frac{1}{4}}{1+\frac{1}{4}}=\frac{3}{5}$',
 r'বামপক্ষ $=10·\frac{4}{5}-6·\frac{4}{3}+5·\frac{3}{5}=8-8+3=[[3]]$'])

M(9, '$cotθ=2$ হলে $10sin2θ-6tan2θ$ এর মান হবে—   (a) $1$   (b) $3$   (c) $2$   (d) $0$', "BUET'11-12", [
 r'$tanθ=\frac{1}{2}$;   উপরের উদাহরণ থেকে  $10·\frac{4}{5}-6·\frac{4}{3}=8-8=0$   ⇒   $[[(d)]]$'])

X(1, 'tan θ = $\\frac{1}{7}$ এবং tan φ = $\\frac{1}{3}$ হলে দেখাও যে, cos 2θ = sin 4φ', '', [
 r'$cos2θ=\frac{1-\frac{1}{49}}{1+\frac{1}{49}}=\frac{48}{50}=\frac{24}{25}$',
 r'$tan2φ=\frac{\frac{2}{3}}{1-\frac{1}{9}}=\frac{\frac{2}{3}}{\frac{8}{9}}=\frac{3}{4}$;     $sin4φ=\frac{2tan2φ}{1+tan^{2}2φ}=\frac{\frac{3}{2}}{1+\frac{9}{16}}=\frac{3}{2}·\frac{16}{25}=\frac{24}{25}$',
 r'⇒   $[[cos2θ=sin4φ=\frac{24}{25}]]$'])

X(2, 'tan θ = $\\frac{y}{x}$ হলে প্রমাণ কর যে, x cos 2θ + y sin 2θ = x', '', [
 r'$cos2θ=\frac{1-\frac{y^{2}}{x^{2}}}{1+\frac{y^{2}}{x^{2}}}=\frac{x^{2}-y^{2}}{x^{2}+y^{2}}$;     $sin2θ=\frac{2\frac{y}{x}}{1+\frac{y^{2}}{x^{2}}}=\frac{2xy}{x^{2}+y^{2}}$',
 r'বামপক্ষ $=\frac{x^{3}-xy^{2}+2xy^{2}}{x^{2}+y^{2}}=\frac{x(x^{2}+y^{2})}{x^{2}+y^{2}}=[[x]]=$ ডানপক্ষ'])

M(16, '$tanx=\\frac{b}{a}$ হলে $(a^{2}+b^{2}) sin2x$ এর মান—   (a) $2ab$   (b) $\\frac{ab}{a^{2}+b^{2}}$   (c) $\\frac{2ab}{a^{2}+b^{2}}$   (d) $\\frac{1}{2ab}$', "IUT'19-20", [
 r'$sin2x=\frac{2\frac{b}{a}}{1+\frac{b^{2}}{a^{2}}}=\frac{2ab}{a^{2}+b^{2}}$   ⇒   $(a^{2}+b^{2})sin2x=2ab$   ⇒   $[[(a)]]$'])

M(18, '$tanA=\\frac{p}{q}$ হলে $p cos2A+q sin2A=$?   (a) $\\frac{3pq^{2}-p^{3}}{q^{2}+p^{2}}$   (b) $\\frac{3p^{2}q-p^{3}}{q^{2}+p^{2}}$   (c) $\\frac{3pq}{(p+q)^{2}}$   (d) $\\frac{3pq^{2}-p^{3}}{(p+q)^{2}}$', "BUET'24-25", [
 r'$cos2A=\frac{q^{2}-p^{2}}{q^{2}+p^{2}}$,   $sin2A=\frac{2pq}{q^{2}+p^{2}}$   ⇒   $\frac{pq^{2}-p^{3}+2pq^{2}}{q^{2}+p^{2}}=\frac{3pq^{2}-p^{3}}{q^{2}+p^{2}}$   ⇒   $[[(a)]]$'])

X(14, 'tan θ = $\\frac{a}{b}$ হলে প্রমাণ কর যে, sin 4θ = $\\frac{4ab(b^{2}-a^{2})}{(b^{2}+a^{2})^{2}}$', "BIT'96-97", [
 r'$sin2θ=\frac{2\frac{a}{b}}{1+\frac{a^{2}}{b^{2}}}=\frac{2ab}{a^{2}+b^{2}}$;     $cos2θ=\frac{1-\frac{a^{2}}{b^{2}}}{1+\frac{a^{2}}{b^{2}}}=\frac{b^{2}-a^{2}}{b^{2}+a^{2}}$',
 r'$sin4θ=2sin2θ cos2θ=2·\frac{2ab}{a^{2}+b^{2}}·\frac{b^{2}-a^{2}}{b^{2}+a^{2}}=[[\frac{4ab(b^{2}-a^{2})}{(b^{2}+a^{2})^{2}}]]$'])

X(5, 'tan α = 2 tan β হলে প্রমাণ কর যে, tan(α + β) = $\\frac{3 sin 2α}{1+3 cos 2α}$', '', [
 r'ধরি $t=tanα$  ⇒  $tanβ=\frac{t}{2}$',
 r'বামপক্ষ $=\frac{t+\frac{t}{2}}{1-t·\frac{t}{2}}=\frac{\frac{3t}{2}}{\frac{2-t^{2}}{2}}=\frac{3t}{2-t^{2}}$',
 r'ডানপক্ষ $=\frac{3·\frac{2t}{1+t^{2}}}{1+3·\frac{1-t^{2}}{1+t^{2}}}=\frac{6t}{1+t^{2}+3-3t^{2}}=\frac{6t}{4-2t^{2}}=\frac{3t}{2-t^{2}}$',
 r'⇒   বামপক্ষ $=$ ডানপক্ষ $=[[\frac{3t}{2-t^{2}}]]$'])

X(3, 'tan²θ = 1 + 2tan²φ হলে প্রমাণ কর যে, cos 2φ = 1 + 2 cos 2θ', '', [
 r'$tan^{2}φ=\frac{tan^{2}θ-1}{2}$   ⇒   $1-tan^{2}φ=\frac{3-tan^{2}θ}{2}$,    $1+tan^{2}φ=\frac{1+tan^{2}θ}{2}$',
 r'বামপক্ষ $=cos2φ=\frac{1-tan^{2}φ}{1+tan^{2}φ}=\frac{3-tan^{2}θ}{1+tan^{2}θ}$',
 r'ডানপক্ষ $=1+2·\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{1+tan^{2}θ+2-2tan^{2}θ}{1+tan^{2}θ}=\frac{3-tan^{2}θ}{1+tan^{2}θ}$',
 r'⇒   $[[cos2φ=1+2cos2θ]]$'])

M(14, '$cos2θ=\\frac{24}{25}$ হলে $tanθ$ এর মান কত?   (a) $±7$   (b) $±\\frac{5}{7}$   (c) $±\\frac{1}{7}$   (d) $±\\frac{7}{5}$', "BUET'13-14", [
 r'$tan^{2}θ=\frac{1-cos2θ}{1+cos2θ}=\frac{\frac{1}{25}}{\frac{49}{25}}=\frac{1}{49}$   ⇒   $tanθ=±\frac{1}{7}$   ⇒   $[[(c)]]$'])

X(17, 'α এবং β ধনাত্মক সূক্ষ্মকোণ এবং cos 2α = $\\frac{3 cos 2β-1}{3-cos 2β}$ হলে দেখাও যে, tan α = ±$\\sqrt{2}$ tan β', "BUET'01-02; CUET'09-10", [
 r'$tan^{2}α=\frac{1-cos2α}{1+cos2α}$',
 r'$1-cos2α=\frac{3-cos2β-3cos2β+1}{3-cos2β}=\frac{4(1-cos2β)}{3-cos2β}$;     $1+cos2α=\frac{3-cos2β+3cos2β-1}{3-cos2β}=\frac{2(1+cos2β)}{3-cos2β}$',
 r'$tan^{2}α=\frac{4(1-cos2β)}{2(1+cos2β)}=2·\frac{2sin^{2}β}{2cos^{2}β}=2tan^{2}β$   ⇒   $[[tanα=±\sqrt{2}tanβ]]$'])

M(15, '$cos2α=\\frac{3cos2β-1}{3-cos2β}$ হলে নিচের কোন সম্পর্কটি সঠিক?   (a) $tanα=±tan2β$   (b) $tanα=\\sqrt{3} tanβ$   (c) $tanα=±\\sqrt{3} cotβ$   (d) $tanα=±\\sqrt{2} tanβ$', "BUET'01-02; IUT'20-21; CUET'09-10", [
 r'উপরের উদাহরণ থেকে $tan^{2}α=2tan^{2}β$   ⇒   $[[(d)]]$'])

X(15, '$tanθ tanφ=\\sqrt{\\frac{a-b}{a+b}}$ হলে প্রমাণ কর যে, $(a-bcos2θ)(a-bcos2φ)=a^{2}-b^{2}$।', "BUTEX'08-09", [
 r'ধরি $t=tanθ$, $u=tanφ$;    $t^{2}u^{2}=\frac{a-b}{a+b}$',
 r'$a-bcos2θ=a-b·\frac{1-t^{2}}{1+t^{2}}=\frac{(a-b)+(a+b)t^{2}}{1+t^{2}}$;    একইভাবে  $a-bcos2φ=\frac{(a-b)+(a+b)u^{2}}{1+u^{2}}$',
 r'লবের গুণফল $=(a-b)^{2}+(a-b)(a+b)(t^{2}+u^{2})+(a+b)^{2}t^{2}u^{2}$',
 r'$(a+b)^{2}t^{2}u^{2}=(a+b)^{2}·\frac{a-b}{a+b}=a^{2}-b^{2}$;      $(a-b)^{2}=(a^{2}-b^{2})·\frac{a-b}{a+b}=(a^{2}-b^{2})t^{2}u^{2}$',
 r'লবের গুণফল $=(a^{2}-b^{2})(t^{2}u^{2}+t^{2}+u^{2}+1)=(a^{2}-b^{2})(1+t^{2})(1+u^{2})$',
 r'বামপক্ষ $=\frac{(a^{2}-b^{2})(1+t^{2})(1+u^{2})}{(1+t^{2})(1+u^{2})}=[[a^{2}-b^{2}]]=$ ডানপক্ষ'])

D += [('C', '৮.৪  sin ও cos এর যোগফল দেওয়া')]

X(10, 'sin x + sin y = a এবং cos x + cos y = b হলে প্রমাণ কর যে, cos $\\frac{1}{2}$(x − y) = ±$\\frac{1}{2}\\sqrt{a^{2}+b^{2}}$', '', [
 r'$a=2sin\frac{x+y}{2}cos\frac{x-y}{2}$;     $b=2cos\frac{x+y}{2}cos\frac{x-y}{2}$',
 r'বর্গ করে যোগ:   $a^{2}+b^{2}=4cos^{2}\frac{x-y}{2}(sin^{2}\frac{x+y}{2}+cos^{2}\frac{x+y}{2})=4cos^{2}\frac{x-y}{2}$',
 r'⇒   $[[cos\frac{1}{2}(x-y)=±\frac{1}{2}\sqrt{a^{2}+b^{2}}]]$'])

X(11, 'sin x + sin y = a এবং cos x + cos y = b হলে প্রমাণ কর যে, cosec $\\frac{1}{2}$(x − y) = ±$\\frac{2}{\\sqrt{4-a^{2}-b^{2}}}$', '', [
 r'আগের উদাহরণ থেকে  $cos^{2}\frac{x-y}{2}=\frac{a^{2}+b^{2}}{4}$',
 r'$sin^{2}\frac{x-y}{2}=1-\frac{a^{2}+b^{2}}{4}=\frac{4-a^{2}-b^{2}}{4}$   ⇒   $sin\frac{x-y}{2}=±\frac{\sqrt{4-a^{2}-b^{2}}}{2}$',
 r'⇒   $[[cosec\frac{1}{2}(x-y)=±\frac{2}{\sqrt{4-a^{2}-b^{2}}}]]$'])

X(13, 'sin α + sin β = a এবং cos α + cos β = b হলে প্রমাণ কর যে, cos(α + β) = $\\frac{b^{2}-a^{2}}{b^{2}+a^{2}}$', "BUET'19-20; KUET'11-12, 09-10; সকল বোর্ড ১৮; কু. বো. ১৪; সি. বো. ১৬, ১১; রা. বো. ০৮; দি. বো. ২৩", [
 r'$a=2sin\frac{α+β}{2}cos\frac{α-β}{2}$,   $b=2cos\frac{α+β}{2}cos\frac{α-β}{2}$   ⇒   ভাগ করে  $tan\frac{α+β}{2}=\frac{a}{b}$',
 r'$cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}=\frac{1-\frac{a^{2}}{b^{2}}}{1+\frac{a^{2}}{b^{2}}}=[[\frac{b^{2}-a^{2}}{b^{2}+a^{2}}]]$'])

X(16, 'p = sin 2α, q = sin 2β, r = cos 2α, s = cos 2β, t = sin 2γ.  (i) p + q = c, r + s = d হলে দেখাও যে, cos(2α + 2β) = $\\frac{d^{2}-c^{2}}{d^{2}+c^{2}}$  (ii) α + β + γ = π হলে দেখাও যে, p² + q² + t² = 2 − 2 cos 2α cos 2β cos 2γ', 'সকল বোর্ড ১৮', [
 r'(i)  $c=sin2α+sin2β=2sin(α+β)cos(α-β)$,   $d=cos2α+cos2β=2cos(α+β)cos(α-β)$   ⇒   $tan(α+β)=\frac{c}{d}$',
 r'$cos(2α+2β)=\frac{1-tan^{2}(α+β)}{1+tan^{2}(α+β)}=[[\frac{d^{2}-c^{2}}{d^{2}+c^{2}}]]$',
 r'(ii)  ধরি $A=2α$, $B=2β$, $C=2γ$  ⇒  $A+B+C=2π$।    $p^{2}+q^{2}+t^{2}=3-(cos^{2}A+cos^{2}B+cos^{2}C)$',
 r'$cos^{2}A+cos^{2}B=1+\frac{1}{2}(cos2A+cos2B)=1+cos(A+B)cos(A-B)$;     $cos(A+B)=cos(2π-C)=cosC$',
 r'$cos^{2}C=cosC·cos(A+B)$   ⇒   যোগফল $=1+cosC\{cos(A-B)+cos(A+B)\}=1+2cosA cosB cosC$',
 r'$p^{2}+q^{2}+t^{2}=3-1-2cosA cosB cosC=[[2-2cos2α cos2β cos2γ]]$'])

X(12, 'a sin x + b sin y = c = a cos x + b cos y হলে দেখাও যে, cos $\\frac{1}{2}$(x − y) = ±$\\sqrt{\\frac{2c^{2}-(a-b)^{2}}{4ab}}$', 'কু. বো. ২৫; সি. বো. ২৩', [
 r'দুটি সমীকরণ বর্গ করে যোগ:   $a^{2}(sin^{2}x+cos^{2}x)+b^{2}(sin^{2}y+cos^{2}y)+2ab(sinx siny+cosx cosy)=2c^{2}$',
 r'⇒   $a^{2}+b^{2}+2ab cos(x-y)=2c^{2}$;     $cos(x-y)=2cos^{2}\frac{x-y}{2}-1$',
 r'⇒   $a^{2}+b^{2}-2ab+4ab cos^{2}\frac{x-y}{2}=2c^{2}$   ⇒   $cos^{2}\frac{x-y}{2}=\frac{2c^{2}-(a-b)^{2}}{4ab}$',
 r'⇒   $[[cos\frac{1}{2}(x-y)=±\sqrt{\frac{2c^{2}-(a-b)^{2}}{4ab}}]]$'])

D += [('C', '৮.৫  বীজগাণিতিক শর্ত ও বিশেষ কোণ')]

X(18, 'cos θ = $\\frac{1}{2}$(x + $\\frac{1}{x}$) হলে প্রমাণ কর যে, (i) cos 2θ = $\\frac{1}{2}$(x² + $\\frac{1}{x^{2}}$)  (ii) cos 3θ = $\\frac{1}{2}$(x³ + $\\frac{1}{x^{3}}$)  (iii) cos 4θ = $\\frac{1}{2}$(x⁴ + $\\frac{1}{x^{4}}$)', "সি. বো. ২২; RUET'12-13", [
 r'(i)  $cos2θ=2cos^{2}θ-1=\frac{1}{2}(x^{2}+2+\frac{1}{x^{2}})-1=[[\frac{1}{2}(x^{2}+\frac{1}{x^{2}})]]$',
 r'(ii)  $(x+\frac{1}{x})^{3}=x^{3}+\frac{1}{x^{3}}+3(x+\frac{1}{x})$   ⇒   $4cos^{3}θ=\frac{1}{2}(x^{3}+\frac{1}{x^{3}})+\frac{3}{2}(x+\frac{1}{x})$',
 r'$cos3θ=4cos^{3}θ-3cosθ=\frac{1}{2}(x^{3}+\frac{1}{x^{3}})+\frac{3}{2}(x+\frac{1}{x})-\frac{3}{2}(x+\frac{1}{x})=[[\frac{1}{2}(x^{3}+\frac{1}{x^{3}})]]$',
 r'(iii)  $cos4θ=2cos^{2}2θ-1=\frac{1}{2}(x^{4}+2+\frac{1}{x^{4}})-1=[[\frac{1}{2}(x^{4}+\frac{1}{x^{4}})]]$'])

X(4, '$x=sin(\\frac{π}{18})$ হলে দেখাও যে, $8x^{4}+4x^{3}-6x^{2}-2x+\\frac{1}{2}=0$', '', [
 r'$\frac{π}{18}=10°$;   $sin30°=3sin10°-4sin^{3}10°$   ⇒   $3x-4x^{3}=\frac{1}{2}$   ⇒   $8x^{3}-6x+1=0$',
 r'$(8x^{3}-6x+1)(x+\frac{1}{2})=8x^{4}+4x^{3}-6x^{2}-3x+x+\frac{1}{2}=8x^{4}+4x^{3}-6x^{2}-2x+\frac{1}{2}$',
 r'প্রথম উৎপাদক $0$   ⇒   $[[8x^{4}+4x^{3}-6x^{2}-2x+\frac{1}{2}=0]]$'])

M(3, '$4(sin^{3}10°+cos^{3}20°)=$?   (a) $sin30°$   (b) $4sin30°$   (c) $3(sin10°+cos20°)$   (d) None', '', [
 r'$(3sin10°-sin30°)+(3cos20°+cos60°)=3(sin10°+cos20°)-\frac{1}{2}+\frac{1}{2}$   ⇒   $[[(c)]]$'])

M(4, '$\\frac{1}{sin10°}-\\frac{\\sqrt{3}}{cos10°}=$?   (a) $4$   (b) $\\frac{1}{4}$   (c) $0$   (d) $\\sqrt{3}$', "BUTEX'16-17", [
 r'$=\frac{2(sin30°cos10°-cos30°sin10°)}{\frac{1}{2}sin20°}=\frac{2sin20°}{\frac{1}{2}sin20°}=4$   ⇒   $[[(a)]]$'])

X(7, 'cos α + cos β + cos γ = 0 হলে প্রমাণ কর যে, cos 3α + cos 3β + cos 3γ = 12 cos α cos β cos γ', '', [
 r'ধরি $a=cosα$, $b=cosβ$, $c=cosγ$;   $a+b+c=0$   ⇒   $a^{3}+b^{3}+c^{3}=3abc$',
 r'বামপক্ষ $=(4a^{3}-3a)+(4b^{3}-3b)+(4c^{3}-3c)=4(a^{3}+b^{3}+c^{3})-3(a+b+c)$',
 r'$=4·3abc-0=[[12cosα cosβ cosγ]]=$ ডানপক্ষ'])

X(8, 'cosec 2A + cosec 2B + cosec 2C = 0 হলে প্রমাণ কর যে, tan A + tan B + tan C + cot A + cot B + cot C = 0', '', [
 r'$tanx+cotx=\frac{sin^{2}x+cos^{2}x}{sinx cosx}=\frac{2}{sin2x}=2cosec2x$',
 r'বামপক্ষ $=2cosec2A+2cosec2B+2cosec2C=2·0=[[0]]$'])

X(6, '13θ = π হলে দেখাও যে, cos θ cos 2θ cos 3θ cos 4θ cos 5θ cos 6θ = $\\frac{1}{2^{6}}$', '', [
 r'**কৌশল:** দ্বিগুণের শিকল $θ, 2θ, 4θ, 8θ, 16θ, 32θ$ বানাই।   $13θ=π$ ব্যবহার করে:',
 r'$cos8θ=cos(π-5θ)=-cos5θ$;    $cos16θ=cos(π+3θ)=-cos3θ$;    $cos32θ=cos(2π+6θ)=cos6θ$',
 r'⇒   $cosθ cos2θ cos4θ cos8θ cos16θ cos32θ=cosθ cos2θ cos4θ·cos5θ cos3θ cos6θ$ = বামপক্ষ',
 r'শিকলের সূত্র:   $=\frac{sin64θ}{2^{6}sinθ}$;     $64θ=5π-θ$  ⇒  $sin64θ=sin(5π-θ)=sinθ$',
 r'বামপক্ষ $=\frac{sinθ}{2^{6}sinθ}=[[\frac{1}{2^{6}}]]$'])

M(19, 'x এর সর্বনিম্ন ধনাত্মক মান কত হলে, $\\frac{sin ^{2}2x+4sin ^{4}x-4sin ^{2}x cos ^{2}x}{4-sin ^{2}2x-4sin ^{2}x}$ = $\\frac{1}{9}$ হবে?   (a) $\\frac{π}{6}$   (b) $\\frac{π}{3}$   (c) $\\frac{π}{2}$   (d) $\\frac{2π}{3}$', '', [
 r'$sin^{2}2x=4s^{2}c^{2}$:   লব $=4s^{2}c^{2}+4s^{4}-4s^{2}c^{2}=4s^{4}$;    হর $=4(1-s^{2})-4s^{2}c^{2}=4c^{2}-4s^{2}c^{2}=4c^{4}$',
 r'$tan^{4}x=\frac{1}{9}$   ⇒   $tanx=\frac{1}{\sqrt{3}}$   ⇒   $x=\frac{π}{6}$   ⇒   $[[(a)]]$'])

M(10, 'k, l এর কোন মানের জন্য 5 sin(kθ) = (10l + 9) sin θ + (15l + 6) cos θ একটি অভেদ হবে?   (a) 1, −$\\frac{2}{5}$   (b) −1, −$\\frac{2}{5}$   (c) −1, $\\frac{2}{5}$   (d) 1, −$\\frac{5}{2}$', '', [
 r'বামপক্ষে cos নেই ⇒ $15l+6=0$ ⇒ $l=-\frac{2}{5}$;    তখন $10l+9=5$  ⇒  $5sin kθ=5sinθ$  ⇒  $k=1$   ⇒   $[[(a)]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['শর্তের ধরন', 'কৌশল'],
 ['$tanθ$ এর মান', 'sin2θ, cos2θ, tan2θ কে $t$ দিয়ে লেখো'],
 ['$cos2θ$ এর সম্পর্ক', '$tan^{2}θ=\\frac{1-cos2θ}{1+cos2θ}$'],
 ['sin ও cos এর যোগফল $a, b$', 'যোগফল → গুণফল;  ভাগ করলে $tan\\frac{x+y}{2}$,  বর্গ করে যোগ করলে $cos^{2}\\frac{x-y}{2}$'],
 ['$cosθ=\\frac{1}{2}(x+\\frac{1}{x})$', '$cos nθ=\\frac{1}{2}(x^{n}+\\frac{1}{x^{n}})$'],
 ['$a+b+c=0$', '$a^{3}+b^{3}+c^{3}=3abc$'],
 ['$13θ=π$ ধরন', '$π±$ দিয়ে কোণ বদলে দ্বিগুণের শিকল']]),
]
