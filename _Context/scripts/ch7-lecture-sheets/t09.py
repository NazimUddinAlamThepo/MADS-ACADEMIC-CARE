# -*- coding: utf-8 -*-
START = 9
TITLE = 'Lecture Sheet : উপগুণিতক কোণের ত্রিকোণমিতিক অনুপাত (টাইপ ৯)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-09']
OUT = 't09'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


def M(n, q, tag, lines):
    SREF[q] = 'MCQ %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৯ : উপগুণিতক কোণের ত্রিকোণমিতিক অনুপাত'),
('C', '৯.১  প্রমাণ: অর্ধকোণের সূত্র'),
('PRF', None, 0, [
 r'2A এর সূত্রে $A=\frac{θ}{2}$ বসাই:   $sinθ=2sin\frac{θ}{2}cos\frac{θ}{2}$,     $cosθ=cos^{2}\frac{θ}{2}-sin^{2}\frac{θ}{2}=2cos^{2}\frac{θ}{2}-1=1-2sin^{2}\frac{θ}{2}$',
 r'⇒   $[[1+cosθ=2cos^{2}\frac{θ}{2}]]$,      $[[1-cosθ=2sin^{2}\frac{θ}{2}]]$',
 r'$1±sinθ=sin^{2}\frac{θ}{2}+cos^{2}\frac{θ}{2}±2sin\frac{θ}{2}cos\frac{θ}{2}$   ⇒   $[[1±sinθ=(cos\frac{θ}{2}±sin\frac{θ}{2})^{2}]]$',
 r'$tan\frac{θ}{2}=\frac{2sin^{2}\frac{θ}{2}}{2sin\frac{θ}{2}cos\frac{θ}{2}}=\frac{1-cosθ}{sinθ}$;   আবার  $=\frac{2sin\frac{θ}{2}cos\frac{θ}{2}}{2cos^{2}\frac{θ}{2}}=\frac{sinθ}{1+cosθ}$',
 r'$t=tan\frac{θ}{2}$ হলে   $sinθ=\frac{2t}{1+t^{2}}$,    $cosθ=\frac{1-t^{2}}{1+t^{2}}$;      উল্টো দিকে   $tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}$']),
('BOX', 0, [
 r'$1+cosθ=2cos^{2}\frac{θ}{2}$          $1-cosθ=2sin^{2}\frac{θ}{2}$          $1±sinθ=(cos\frac{θ}{2}±sin\frac{θ}{2})^{2}$',
 r'$tan\frac{θ}{2}=\frac{1-cosθ}{sinθ}=\frac{sinθ}{1+cosθ}$          $\sqrt{2+2cosθ}=2cos\frac{θ}{2}$          $\sqrt{2-2cosθ}=2sin\frac{θ}{2}$']),
('NOTE', r'বর্গমূল নেওয়ার সময় চিহ্ন দেখো:  $\sqrt{2+2cosθ}=2|cos\frac{θ}{2}|$।   কোণ সূক্ষ্মকোণ হলে ধনাত্মক মান নেওয়া হয়।'),
('C', '৯.২  প্রমাণ: 18° ও 36° এর অনুপাত'),
]

X(1, 'sin 18°, cos 18°, cos 36° ও sin 36° এর মান নির্ণয় কর।', '', [
 r'ধরি $θ=18°$  ⇒  $5θ=90°$  ⇒  $2θ=90°-3θ$  ⇒  $sin2θ=cos3θ$',
 r'$2sinθ cosθ=4cos^{3}θ-3cosθ$;   $cosθ≠0$ দিয়ে ভাগ:   $2sinθ=4cos^{2}θ-3=4(1-sin^{2}θ)-3=1-4sin^{2}θ$',
 r'⇒  $4sin^{2}θ+2sinθ-1=0$   ⇒   $sinθ=\frac{-2±\sqrt{4+16}}{8}=\frac{-1±\sqrt{5}}{4}$;    $sin18°>0$  ⇒  $[[sin18°=\frac{\sqrt{5}-1}{4}]]$',
 r'$sin^{2}18°=\frac{6-2\sqrt{5}}{16}$   ⇒   $cos18°=\sqrt{1-\frac{6-2\sqrt{5}}{16}}=[[\frac{1}{4}\sqrt{10+2\sqrt{5}}]]$',
 r'$cos36°=1-2sin^{2}18°=1-\frac{6-2\sqrt{5}}{8}=\frac{2+2\sqrt{5}}{8}=[[\frac{\sqrt{5}+1}{4}]]$',
 r'$cos^{2}36°=\frac{6+2\sqrt{5}}{16}$   ⇒   $sin36°=\sqrt{1-\frac{6+2\sqrt{5}}{16}}=[[\frac{1}{4}\sqrt{10-2\sqrt{5}}]]$'])

D += [('C', '৯.৩  অর্ধকোণের সূত্রে প্রমাণ')]

X(6, 'প্রমাণ কর যে, $\\frac{1-cos θ}{sin θ}$ = tan $\\frac{θ}{2}$', '', [
 r'বামপক্ষ $=\frac{2sin^{2}\frac{θ}{2}}{2sin\frac{θ}{2}cos\frac{θ}{2}}=\frac{sin\frac{θ}{2}}{cos\frac{θ}{2}}=[[tan\frac{θ}{2}]]=$ ডানপক্ষ'])

X(8, 'প্রমাণ কর যে, tan $\\frac{θ}{2}$ + cot $\\frac{θ}{2}$ = 2 cosec θ', '', [
 r'বামপক্ষ $=\frac{sin^{2}\frac{θ}{2}+cos^{2}\frac{θ}{2}}{sin\frac{θ}{2}cos\frac{θ}{2}}=\frac{2}{2sin\frac{θ}{2}cos\frac{θ}{2}}=\frac{2}{sinθ}=[[2cosecθ]]$'])

X(11, 'প্রমাণ কর যে, $\\frac{1+sin α+cos α}{1+sin α-cos α}$ = cot $\\frac{α}{2}$', '', [
 r'ধরি $c=cos\frac{α}{2}$, $s=sin\frac{α}{2}$।   $1+cosα=2c^{2}$,   $1-cosα=2s^{2}$,   $sinα=2sc$',
 r'বামপক্ষ $=\frac{2c^{2}+2sc}{2s^{2}+2sc}=\frac{2c(c+s)}{2s(s+c)}=\frac{c}{s}=[[cot\frac{α}{2}]]$'])

M(4, '$\\frac{1+sin θ-cos θ}{1+sin θ+cos θ}$ = ?   (a) cot $\\frac{θ}{2}$   (b) tan $\\frac{θ}{2}$   (c) cot θ   (d) tan θ', '', [
 r'উপরের উদাহরণের উল্টো:   $\frac{2s^{2}+2sc}{2c^{2}+2sc}=\frac{s}{c}=tan\frac{θ}{2}$   ⇒   $[[(b)]]$'])

M(7, '$\\frac{2sinα}{1+sinα+cosα}=λ$ হলে $\\frac{1+sinα-cosα}{1+sinα}$ এর মান হল—   (a) $-λ$   (b) $λ$   (c) $\\frac{1}{λ}$   (d) $-\\frac{1}{λ}$   (e) None of these', "CKRUET'20-21", [
 r'$λ=\frac{4sc}{2c^{2}+2sc}=\frac{2s}{c+s}$;      নির্ণেয় রাশি $=\frac{2s^{2}+2sc}{(c+s)^{2}}=\frac{2s(s+c)}{(c+s)^{2}}=\frac{2s}{c+s}=λ$   ⇒   $[[(b)]]$'])

X(10, 'প্রমাণ কর যে, cos²$\\frac{A}{2}$(1 + tan $\\frac{A}{2}$)² = 1 + sin A', '', [
 r'বামপক্ষ $=\{cos\frac{A}{2}(1+tan\frac{A}{2})\}^{2}=(cos\frac{A}{2}+sin\frac{A}{2})^{2}$',
 r'$=cos^{2}\frac{A}{2}+sin^{2}\frac{A}{2}+2sin\frac{A}{2}cos\frac{A}{2}=[[1+sinA]]$'])

X(7, 'প্রমাণ কর যে, $\\frac{1+sin θ}{1-sin θ}$ = tan²($\\frac{π}{4}$ + $\\frac{θ}{2}$)', '', [
 r'বামপক্ষ $=\frac{(cos\frac{θ}{2}+sin\frac{θ}{2})^{2}}{(cos\frac{θ}{2}-sin\frac{θ}{2})^{2}}$;   লব ও হরকে $cos^{2}\frac{θ}{2}$ দিয়ে ভাগ',
 r'$=(\frac{1+tan\frac{θ}{2}}{1-tan\frac{θ}{2}})^{2}=(\frac{tan\frac{π}{4}+tan\frac{θ}{2}}{1-tan\frac{π}{4}tan\frac{θ}{2}})^{2}=[[tan^{2}(\frac{π}{4}+\frac{θ}{2})]]$'])

X(9, 'প্রমাণ কর যে, sec x + tan x = tan($\\frac{π}{4}$ + $\\frac{x}{2}$)', '', [
 r'বামপক্ষ $=\frac{1+sinx}{cosx}=\frac{(cos\frac{x}{2}+sin\frac{x}{2})^{2}}{(cos\frac{x}{2}+sin\frac{x}{2})(cos\frac{x}{2}-sin\frac{x}{2})}=\frac{cos\frac{x}{2}+sin\frac{x}{2}}{cos\frac{x}{2}-sin\frac{x}{2}}$',
 r'$cos\frac{x}{2}$ দিয়ে ভাগ:   $=\frac{1+tan\frac{x}{2}}{1-tan\frac{x}{2}}=[[tan(\frac{π}{4}+\frac{x}{2})]]$'])

M(2, '$sec θ+tanθ=$?   (a) $tan(\\frac{θ}{2})$   (b) $tan(\\frac{π}{4}+θ)$   (c) $tan(\\frac{π}{4}+\\frac{θ}{2})$   (d) None', '', [
 r'উপরের উদাহরণ থেকে   $[[(c)]]$'])

M(5, '$g(θ)=\\frac{1-tanθ}{1+tanθ}$ হলে $g(\\frac{π}{4}-θ)$ এর মান কোনটি?   (a) $sinθ$   (b) $cosθ$   (c) $secθ$   (d) $tanθ$', '', [
 r'$g(θ)=\frac{tan\frac{π}{4}-tanθ}{1+tan\frac{π}{4}tanθ}=tan(\frac{π}{4}-θ)$   ⇒   $g(\frac{π}{4}-θ)=tan(\frac{π}{4}-\frac{π}{4}+θ)=tanθ$   ⇒   $[[(d)]]$'])

X(12, 'প্রমাণ কর যে, $\\frac{sin \\frac{θ}{2}-\\sqrt{1+sin θ}}{cos \\frac{θ}{2}-\\sqrt{1+sin θ}}$ = cot $\\frac{θ}{2}$', '', [
 r'$\sqrt{1+sinθ}=cos\frac{θ}{2}+sin\frac{θ}{2}$   (ধনাত্মক ধরে)',
 r'লব $=sin\frac{θ}{2}-sin\frac{θ}{2}-cos\frac{θ}{2}=-cos\frac{θ}{2}$;      হর $=cos\frac{θ}{2}-cos\frac{θ}{2}-sin\frac{θ}{2}=-sin\frac{θ}{2}$',
 r'বামপক্ষ $=\frac{-cos\frac{θ}{2}}{-sin\frac{θ}{2}}=[[cot\frac{θ}{2}]]$'])

X(20, 'প্রমাণ কর যে, (1 + tan $\\frac{α}{2}$ − sec $\\frac{α}{2}$)(1 + tan $\\frac{α}{2}$ + sec $\\frac{α}{2}$) = sin α sec²$\\frac{α}{2}$', '', [
 r'$(a-b)(a+b)=a^{2}-b^{2}$:   বামপক্ষ $=(1+tan\frac{α}{2})^{2}-sec^{2}\frac{α}{2}=1+2tan\frac{α}{2}+tan^{2}\frac{α}{2}-(1+tan^{2}\frac{α}{2})=2tan\frac{α}{2}$',
 r'ডানপক্ষ $=\frac{2sin\frac{α}{2}cos\frac{α}{2}}{cos^{2}\frac{α}{2}}=2tan\frac{α}{2}$   ⇒   বামপক্ষ $=$ ডানপক্ষ'])

X(19, 'প্রমাণ কর যে, (i) (cos α + cos β)² + (sin α − sin β)² = 4cos²$\\frac{α+β}{2}$  (ii) (cos α − cos β)² + (sin α − sin β)² = 4sin²$\\frac{α-β}{2}$', 'য. বো. ১২', [
 r'(i)  বামপক্ষ $=(cos^{2}α+sin^{2}α)+(cos^{2}β+sin^{2}β)+2(cosα cosβ-sinα sinβ)=2+2cos(α+β)$',
 r'$=2\{1+cos(α+β)\}=2·2cos^{2}\frac{α+β}{2}=[[4cos^{2}\frac{α+β}{2}]]$',
 r'(ii)  বামপক্ষ $=2-2(cosα cosβ+sinα sinβ)=2\{1-cos(α-β)\}=[[4sin^{2}\frac{α-β}{2}]]$'])

D += [('C', '৯.৪  বর্গ ও চতুর্থ ঘাতের যোগফল')]

X(16, 'প্রমাণ কর যে, cos²$\\frac{θ}{2}$ + cos²($\\frac{θ}{2}$ + 60°) + cos²($\\frac{θ}{2}$ − 60°) = $\\frac{3}{2}$', '', [
 r'$2cos^{2}x=1+cos2x$:   বামপক্ষ $=\frac{1}{2}\{3+cosθ+cos(θ+120°)+cos(θ-120°)\}$',
 r'$cos(θ+120°)+cos(θ-120°)=2cosθ cos120°=-cosθ$   ⇒   বামপক্ষ $=\frac{1}{2}(3+cosθ-cosθ)=[[\frac{3}{2}]]$'])

X(17, 'প্রমাণ কর যে, sin²$\\frac{α}{2}$ + sin²($\\frac{α}{2}$ + 60°) + sin²($\\frac{α}{2}$ − 60°) = $\\frac{3}{2}$', 'য. বো. ১২', [
 r'$2sin^{2}x=1-cos2x$:   বামপক্ষ $=\frac{1}{2}\{3-cosα-cos(α+120°)-cos(α-120°)\}$',
 r'$=\frac{1}{2}\{3-cosα-(-cosα)\}=[[\frac{3}{2}]]$'])

X(18, 'প্রমাণ কর যে, sin⁴$\\frac{π}{8}$ + sin⁴$\\frac{3π}{8}$ + sin⁴$\\frac{5π}{8}$ + sin⁴$\\frac{7π}{8}$ = $\\frac{3}{2}$', '', [
 r'$sin\frac{7π}{8}=sin(π-\frac{π}{8})=sin\frac{π}{8}$;     $sin\frac{5π}{8}=sin\frac{3π}{8}=cos\frac{π}{8}$',
 r'বামপক্ষ $=2(sin^{4}\frac{π}{8}+cos^{4}\frac{π}{8})=2(1-\frac{1}{2}sin^{2}\frac{π}{4})=2(1-\frac{1}{4})=[[\frac{3}{2}]]$'])

D += [('C', '৯.৫  বর্গমূলের শিকল:  √(2 + 2cos θ) = 2cos(θ/2)')]

X(21, 'প্রমাণ কর যে, (i) 2 cos $\\frac{π}{16}$ = 2 cos 11°15′ = $\\sqrt{2+\\sqrt{2+\\sqrt{2}}}$  (ii) 2 sin $\\frac{π}{16}$ = $\\sqrt{2-\\sqrt{2+\\sqrt{2}}}$  (iii) $2sin11°15\'=\\sqrt{2-\\sqrt{2+\\sqrt{2}}}$  (iv) 2 sin $\\frac{π}{64}$ = $\\sqrt{2-\\sqrt{2+\\sqrt{2+\\sqrt{2+\\sqrt{2}}}}}$',
  "কু. বো. ১৩, ০৭; রা. বো. ১৪, ১২, ০৫; RUET'13-14; BUTEX'07-08; MIST'23-24", [
 r'$2cos\frac{π}{4}=\sqrt{2}$;    $2cos\frac{π}{8}=\sqrt{2+2cos\frac{π}{4}}=\sqrt{2+\sqrt{2}}$',
 r'(i)  $\frac{π}{16}=\frac{180°}{16}=11°15′$;    $2cos\frac{π}{16}=\sqrt{2+2cos\frac{π}{8}}=[[\sqrt{2+\sqrt{2+\sqrt{2}}}]]$',
 r'(ii)  $2sin\frac{π}{16}=\sqrt{2-2cos\frac{π}{8}}=[[\sqrt{2-\sqrt{2+\sqrt{2}}}]]$      (iii)  $11°15′=\frac{π}{16}$, তাই (ii) এর মতোই',
 r'(iv)  $2cos\frac{π}{32}=\sqrt{2+2cos\frac{π}{16}}=\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}$',
 r'$2sin\frac{π}{64}=\sqrt{2-2cos\frac{π}{32}}=[[\sqrt{2-\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}}]]$'])

X(2, '2 sin($\\frac{π}{2^{4}}$) = কত?', "RUET'13-14; ম. বো. ২৩", [
 r'$2^{4}=16$;   উদাহরণ ৯.১৮ (ii) থেকে   $2sin\frac{π}{16}=[[\sqrt{2-\sqrt{2+\sqrt{2}}}]]$'])

X(26, '∠E + ∠F = 65°, ∠F − ∠E = 25° হলে দেখাও যে, 2 sin(π + $\\frac{F}{4}$) = −$\\sqrt{2-\\sqrt{2+\\sqrt{2}}}$', 'য. বো. ১৭', [
 r'যোগ করে $2F=90°$  ⇒  $F=45°$  ⇒  $\frac{F}{4}=11°15′=\frac{π}{16}$',
 r'$2sin(π+\frac{π}{16})=-2sin\frac{π}{16}=[[-\sqrt{2-\sqrt{2+\sqrt{2}}}]]$'])

X(3, '$\\sqrt{2+\\sqrt{2+\\sqrt{2+\\sqrt{2}}}}$ = কত?', "RU'15-16", [
 r'ভেতর থেকে:  $\sqrt{2}=2cos\frac{π}{4}$  →  $\sqrt{2+\sqrt{2}}=2cos\frac{π}{8}$  →  $2cos\frac{π}{16}$  →  $[[2cos\frac{π}{32}]]$'])

X(14, 'দেখাও যে, 2 cos 7$\\frac{1}{2}$° = $\\sqrt{2+\\sqrt{2+\\sqrt{3}}}$', 'য. বো. ১৯; রা. বো. ০৩; কু. বো. ১০; চ. বো. ১০', [
 r'$2cos30°=\sqrt{3}$;    $2cos15°=\sqrt{2+2cos30°}=\sqrt{2+\sqrt{3}}$',
 r'$2cos7\frac{1}{2}°=\sqrt{2+2cos15°}=[[\sqrt{2+\sqrt{2+\sqrt{3}}}]]$'])

M(1, '$cos(7\\frac{1}{2}°)=$?   (a) $\\sqrt{2+\\sqrt{2+\\sqrt{3}}}$   (b) $\\frac{1}{2}\\sqrt{2+\\sqrt{2+\\sqrt{3}}}$   (c) $\\frac{1}{2}\\sqrt{2-\\sqrt{2+\\sqrt{3}}}$   (d) $\\sqrt{2-\\sqrt{2+\\sqrt{3}}}$', '', [
 r'উপরের উদাহরণকে $2$ দিয়ে ভাগ   ⇒   $[[(b)]]$'])

M(3, '$\\frac{2}{\\sqrt{2-\\sqrt{2+2cos 4x}}}$ = ?   (a) sec x   (b) cosec x   (c) sin x   (d) cos x', '', [
 r'$\sqrt{2+2cos4x}=2cos2x$;    $\sqrt{2-2cos2x}=2sinx$   ⇒   $\frac{2}{2sinx}=cosecx$   ⇒   $[[(b)]]$'])

M(9, '$0°<θ<180°$ হলে $\\sqrt{2+\\sqrt{2+…+\\sqrt{2(1+cosθ)}}}$ (n সংখ্যক 2) $=$?   (a) $2cos(\\frac{θ}{2^{n-1}})$   (b) $2cos(\\frac{θ}{2^{n}})$   (c) $2cos(\\frac{θ}{2^{n+1}})$   (d) $2cos(\\frac{nθ}{2})$   (e) $2cos(\\frac{θ}{2n})$', "RUET'14-15", [
 r'প্রথম 2:  $\sqrt{2+2cosθ}=2cos\frac{θ}{2}$;   প্রতিটি নতুন 2 এ কোণ অর্ধেক হয়   ⇒   n টি 2 এ $2cos\frac{θ}{2^{n}}$   ⇒   $[[(b)]]$'])

D += [('C', '৯.৬  tan 7½° ও tan 82½°')]

X(15, 'প্রমাণ কর যে, tan 7$\\frac{1}{2}$° = $\\sqrt{6}$ − $\\sqrt{3}$ + $\\sqrt{2}$ − 2', '', [
 r'$cos15°=\frac{\sqrt{6}+\sqrt{2}}{4}$,   $sin15°=\frac{\sqrt{6}-\sqrt{2}}{4}$   (টাইপ ৩)',
 r'$tan7\frac{1}{2}°=\frac{1-cos15°}{sin15°}=\frac{4-\sqrt{6}-\sqrt{2}}{\sqrt{6}-\sqrt{2}}$;   লব ও হরকে $(\sqrt{6}+\sqrt{2})$ দিয়ে গুণ, হর $=6-2=4$',
 r'লব $=4\sqrt{6}+4\sqrt{2}-6-\sqrt{12}-\sqrt{12}-2=4\sqrt{6}+4\sqrt{2}-8-4\sqrt{3}$',
 r'$tan7\frac{1}{2}°=\frac{4(\sqrt{6}-\sqrt{3}+\sqrt{2}-2)}{4}=[[\sqrt{6}-\sqrt{3}+\sqrt{2}-2]]$'])

X(13, 'প্রমাণ কর যে, $tan(82.5°)=\\sqrt{6}+\\sqrt{3}+\\sqrt{2}+2$', '', [
 r'$tan82.5°=cot7.5°=\frac{1+cos15°}{sin15°}=\frac{4+\sqrt{6}+\sqrt{2}}{\sqrt{6}-\sqrt{2}}$',
 r'লব ও হরকে $(\sqrt{6}+\sqrt{2})$ দিয়ে গুণ:   লব $=4\sqrt{6}+4\sqrt{2}+6+2\sqrt{3}+2\sqrt{3}+2=4\sqrt{6}+4\sqrt{2}+8+4\sqrt{3}$,   হর $=4$',
 r'$tan82.5°=[[\sqrt{6}+\sqrt{3}+\sqrt{2}+2]]$'])

D += [('C', '৯.৭  শর্তসাপেক্ষ প্রমাণ')]

X(23, '$2tanα=3tanβ$ হলে প্রমাণ কর যে, $tan(α-β)=\\frac{sin2β}{5-cos2β}$।', '', [
 r'ধরি $t=tanβ$  ⇒  $tanα=\frac{3t}{2}$',
 r'বামপক্ষ $=\frac{\frac{3t}{2}-t}{1+\frac{3t^{2}}{2}}=\frac{t}{2+3t^{2}}$',
 r'ডানপক্ষ $=\frac{\frac{2t}{1+t^{2}}}{5-\frac{1-t^{2}}{1+t^{2}}}=\frac{2t}{5+5t^{2}-1+t^{2}}=\frac{2t}{4+6t^{2}}=\frac{t}{2+3t^{2}}$   ⇒   বামপক্ষ $=$ ডানপক্ষ'])

X(22, '$tan(\\frac{θ}{2})=tan^{3}(\\frac{φ}{2})$ এবং $tanφ=2tanα$ হলে দেখাও যে, $θ+φ=2α$।', '', [
 r'ধরি $u=tan\frac{φ}{2}$  ⇒  $tan\frac{θ}{2}=u^{3}$',
 r'$tan\frac{θ+φ}{2}=\frac{u^{3}+u}{1-u^{4}}=\frac{u(1+u^{2})}{(1-u^{2})(1+u^{2})}=\frac{u}{1-u^{2}}=\frac{1}{2}·\frac{2u}{1-u^{2}}=\frac{1}{2}tanφ$',
 r'$=\frac{1}{2}·2tanα=tanα$   ⇒   $\frac{θ+φ}{2}=α$   ⇒   $[[θ+φ=2α]]$'])

X(24, 'sec(θ + α) + sec(θ − α) = 2 sec θ হলে প্রমাণ কর যে, cos θ = ±$\\sqrt{2}$ cos $\\frac{α}{2}$', '', [
 r'$\frac{cos(θ-α)+cos(θ+α)}{cos(θ+α)cos(θ-α)}=\frac{2}{cosθ}$   ⇒   $\frac{2cosθ cosα}{cos^{2}θ-sin^{2}α}=\frac{2}{cosθ}$',
 r'⇒  $cos^{2}θ cosα=cos^{2}θ-sin^{2}α$   ⇒   $cos^{2}θ(1-cosα)=sin^{2}α=(1-cosα)(1+cosα)$',
 r'$cosα≠1$ ধরে ভাগ:   $cos^{2}θ=1+cosα=2cos^{2}\frac{α}{2}$   ⇒   $[[cosθ=±\sqrt{2}cos\frac{α}{2}]]$'])

X(25, 'A + B ≠ 0 এবং sin A + sin B = 2 sin(A + B) হলে দেখাও যে, tan $\\frac{A}{2}$ tan $\\frac{B}{2}$ = $\\frac{1}{3}$', 'কু. বো. ২৫', [
 r'$2sin\frac{A+B}{2}cos\frac{A-B}{2}=2·2sin\frac{A+B}{2}cos\frac{A+B}{2}$;    $sin\frac{A+B}{2}≠0$ দিয়ে ভাগ',
 r'$cos\frac{A-B}{2}=2cos\frac{A+B}{2}$   ⇒   $cos\frac{A}{2}cos\frac{B}{2}+sin\frac{A}{2}sin\frac{B}{2}=2cos\frac{A}{2}cos\frac{B}{2}-2sin\frac{A}{2}sin\frac{B}{2}$',
 r'⇒  $3sin\frac{A}{2}sin\frac{B}{2}=cos\frac{A}{2}cos\frac{B}{2}$   ⇒   $[[tan\frac{A}{2}tan\frac{B}{2}=\frac{1}{3}]]$'])

X(4, '$f(x)=sinx; mf(\\frac{π}{2}±p)+nf(π-p)=mf(\\frac{π}{2}±q)+nf(2π+q)$ হলে $cos(p+q)=$?', "BUET'25-26", [
 r'$sin(\frac{π}{2}±p)=cosp$,   $sin(π-p)=sinp$,   $sin(2π+q)=sinq$   ⇒   $m cosp+n sinp=m cosq+n sinq$',
 r'$m(cosp-cosq)=n(sinq-sinp)$   ⇒   $-2m sin\frac{p+q}{2}sin\frac{p-q}{2}=-2n cos\frac{p+q}{2}sin\frac{p-q}{2}$',
 r'$p≠q$ ধরে ভাগ:   $tan\frac{p+q}{2}=\frac{n}{m}$',
 r'$cos(p+q)=\frac{1-\frac{n^{2}}{m^{2}}}{1+\frac{n^{2}}{m^{2}}}=[[\frac{m^{2}-n^{2}}{m^{2}+n^{2}}]]$'])

X(5, '$\\frac{π}{2}<x<π$ সীমার মধ্যে $cotx=-\\frac{5}{\\sqrt{11}}$ হলে $sin(\\frac{11x}{2})(sin6x-cos6x)+cos(\\frac{11x}{2})(sin6x+cos6x)$ এর মান কত?', '', [
 r'রাশি $=(cos6x cos\frac{11x}{2}+sin6x sin\frac{11x}{2})+(sin6x cos\frac{11x}{2}-cos6x sin\frac{11x}{2})$',
 r'$=cos(6x-\frac{11x}{2})+sin(6x-\frac{11x}{2})=cos\frac{x}{2}+sin\frac{x}{2}$',
 r'২য় চতুর্ভাগে $cotx=-\frac{5}{\sqrt{11}}$:  অতিভুজ $\sqrt{25+11}=6$  ⇒  $cosx=-\frac{5}{6}$;    $\frac{π}{4}<\frac{x}{2}<\frac{π}{2}$ ⇒ দুটিই ধনাত্মক',
 r'$cos\frac{x}{2}=\sqrt{\frac{1+cosx}{2}}=\sqrt{\frac{1}{12}}$;     $sin\frac{x}{2}=\sqrt{\frac{1-cosx}{2}}=\sqrt{\frac{11}{12}}$',
 r'রাশি $=\frac{1+\sqrt{11}}{\sqrt{12}}=[[\frac{\sqrt{11}+1}{\sqrt{12}}]]$'])

X(27, 'sin θ = $\\frac{a-b}{a+b}$ হলে প্রমাণ কর যে, tan($\\frac{π}{4}$ − $\\frac{θ}{2}$) = ±$\\sqrt{\\frac{b}{a}}$', '', [
 r'$tan(\frac{π}{4}-\frac{θ}{2})=\frac{1-tan\frac{θ}{2}}{1+tan\frac{θ}{2}}=\frac{cos\frac{θ}{2}-sin\frac{θ}{2}}{cos\frac{θ}{2}+sin\frac{θ}{2}}$',
 r'বর্গ করে:   $tan^{2}(\frac{π}{4}-\frac{θ}{2})=\frac{1-sinθ}{1+sinθ}=\frac{\frac{2b}{a+b}}{\frac{2a}{a+b}}=\frac{b}{a}$   ⇒   $[[tan(\frac{π}{4}-\frac{θ}{2})=±\sqrt{\frac{b}{a}}]]$'])

M(6, 'sin θ = $\\frac{a-b}{a+b}$ হলে, tan($\\frac{π}{4}$ − $\\frac{θ}{2}$) = ?   (a) $\\sqrt{\\frac{b}{a}}$   (b) −$\\sqrt{\\frac{b}{a}}$   (c) ±$\\sqrt{\\frac{a}{b}}$   (d) a ও b', '', [
 r'উপরের উদাহরণ থেকে $±\sqrt{\frac{b}{a}}$, অর্থাৎ (a) ও (b) দুটিই   ⇒   $[[(d)]]$'])

X(28, '$sinα+sinβ=a$ এবং $cosα+cosβ=b$ হলে প্রমাণ কর যে, $tan(\\frac{α-β}{2})=±\\sqrt{\\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}}$।', "MIST'22-23", [
 r'টাইপ ৮ এর মতো বর্গ করে যোগ:   $a^{2}+b^{2}=4cos^{2}\frac{α-β}{2}$   ⇒   $sin^{2}\frac{α-β}{2}=\frac{4-a^{2}-b^{2}}{4}$',
 r'$tan^{2}\frac{α-β}{2}=\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}$   ⇒   $[[tan\frac{α-β}{2}=±\sqrt{\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}}]]$'])

X(30, 'tan $\\frac{θ}{2}$ = $\\sqrt{\\frac{1-e}{1+e}}$ tan $\\frac{φ}{2}$ হলে প্রমাণ কর যে, cos φ = $\\frac{cos θ-e}{1-e cos θ}$', "BUET'14-15, 01-02; য. বো. ১৭; ঢা. বো. ১৫, ১৪; ব. বো. ১৫; সি. বো. ১৬, ১২; রা. বো. ১৫, ০৯; চ. বো. ০৮; কু. বো. ১৫", [
 r'ধরি $T=tan\frac{θ}{2}$:   $tan^{2}\frac{φ}{2}=\frac{1+e}{1-e}T^{2}$',
 r'$cosφ=\frac{1-tan^{2}\frac{φ}{2}}{1+tan^{2}\frac{φ}{2}}=\frac{(1-e)-(1+e)T^{2}}{(1-e)+(1+e)T^{2}}=\frac{(1-T^{2})-e(1+T^{2})}{(1+T^{2})-e(1-T^{2})}$',
 r'লব ও হরকে $(1+T^{2})$ দিয়ে ভাগ, $\frac{1-T^{2}}{1+T^{2}}=cosθ$:   $[[cosφ=\frac{cosθ-e}{1-e cosθ}]]$'])

X(29, '$tan(\\frac{θ}{2})=\\sqrt{\\frac{1-p}{1+p}} tan(\\frac{α}{2})$ হলে Show that,  $cosα=\\frac{cosθ-p}{1-pcosθ}$।', "BUET'14-15", [
 r'আগের উদাহরণে $φ$ এর জায়গায় $α$ এবং $e$ এর জায়গায় $p$ বসালেই একই প্রমাণ',
 r'$cosα=\frac{(1-p)-(1+p)T^{2}}{(1-p)+(1+p)T^{2}}=[[\frac{cosθ-p}{1-p cosθ}]]$,   যেখানে $T=tan\frac{θ}{2}$'])

X(31, 'cos θ = $\\frac{cos α-cos β}{1-cos α cos β}$ হলে প্রমাণ কর যে, tan $\\frac{θ}{2}$ অনুপাতের একটি মান হবে tan $\\frac{α}{2}$ cot $\\frac{β}{2}$', "BIT'97-98", [
 r'$tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}=\frac{1-cosα cosβ-cosα+cosβ}{1-cosα cosβ+cosα-cosβ}$',
 r'লব $=(1-cosα)(1+cosβ)$;     হর $=(1+cosα)(1-cosβ)$   [গুণ করে মিলিয়ে দেখো]',
 r'$tan^{2}\frac{θ}{2}=\frac{1-cosα}{1+cosα}·\frac{1+cosβ}{1-cosβ}=tan^{2}\frac{α}{2}cot^{2}\frac{β}{2}$   ⇒   একটি মান $[[tan\frac{α}{2}cot\frac{β}{2}]]$'])

X(32, 'cos θ = $\\frac{a cos φ-b}{a-b cos φ}$ হলে দেখাও যে, $\\frac{tan \\frac{θ}{2}}{\\sqrt{a+b}}$ = $\\frac{tan \\frac{φ}{2}}{\\sqrt{a-b}}$', "KUET'13-14; সি. বো. ২২", [
 r'$tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}=\frac{a-b cosφ-a cosφ+b}{a-b cosφ+a cosφ-b}=\frac{(a+b)(1-cosφ)}{(a-b)(1+cosφ)}=\frac{a+b}{a-b}tan^{2}\frac{φ}{2}$',
 r'⇒   $\frac{tan^{2}\frac{θ}{2}}{a+b}=\frac{tan^{2}\frac{φ}{2}}{a-b}$   ⇒   $[[\frac{tan\frac{θ}{2}}{\sqrt{a+b}}=\frac{tan\frac{φ}{2}}{\sqrt{a-b}}]]$'])

M(8, '$cosθ=\\frac{acosφ-b}{a-bcosφ}$ হলে $\\frac{tan(\\frac{θ}{2})}{tan(\\frac{φ}{2})}$ এর মান কোনটি?   (a) $\\frac{a+bsinφ}{b-asinφ}$   (b) $\\sqrt{\\frac{a+bcosφ}{a-bsinφ}}$   (c) $\\sqrt{\\frac{a+b}{a-b}}$   (d) $\\frac{\\sqrt{a}+b}{b}$   (e) $\\frac{(a+b)^{2}}{a-b}$', "KUET'13-14", [
 r'উপরের উদাহরণ থেকে  $\frac{tan^{2}\frac{θ}{2}}{tan^{2}\frac{φ}{2}}=\frac{a+b}{a-b}$   ⇒   $[[(c)]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['অঙ্কের ধরন', 'সূত্র বা কৌশল'],
 ['$1±cosθ$, $1±sinθ$', '$2cos^{2}\\frac{θ}{2}$, $2sin^{2}\\frac{θ}{2}$, $(cos\\frac{θ}{2}±sin\\frac{θ}{2})^{2}$'],
 ['$secx+tanx$ ধরন', '$\\frac{1+tan\\frac{x}{2}}{1-tan\\frac{x}{2}}=tan(\\frac{π}{4}+\\frac{x}{2})$'],
 ['বর্গমূলের শিকল', '$\\sqrt{2+2cosθ}=2cos\\frac{θ}{2}$,  $\\sqrt{2-2cosθ}=2sin\\frac{θ}{2}$'],
 ['$18°$, $36°$', '$2θ=90°-3θ$ থেকে দ্বিঘাত সমীকরণ'],
 ['$tan\\frac{θ}{2}$ ও $cosθ$ এর সম্পর্ক', '$tan^{2}\\frac{θ}{2}=\\frac{1-cosθ}{1+cosθ}$,  $cosθ=\\frac{1-t^{2}}{1+t^{2}}$']]),
]
