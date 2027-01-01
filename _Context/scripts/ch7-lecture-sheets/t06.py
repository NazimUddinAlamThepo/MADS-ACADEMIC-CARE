# -*- coding: utf-8 -*-
START = 6
TITLE = 'Lecture Sheet : গুণিতক কোণ: 2A ও 3A সূত্রের প্রয়োগ (টাইপ ৬)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-06']
OUT = 't06'
D = []
SREF = {}
Q = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৬ : গুণিতক কোণ: 2A ও 3A সূত্রের প্রয়োগ'),
('C', '৬.১  প্রমাণ: 2A এর সূত্র'),
]

X(11, 'প্রমাণ কর যে, sin 2A = 2 sin A cos A এবং cos 2A = 2cos²A − 1 = 1 − 2sin²A', '', [
 r'$sin(A+B)=sinA cosB+cosA sinB$  এ  $B=A$  বসাই:   $sin2A=sinA cosA+cosA sinA=[[2sinA cosA]]$',
 r'$cos(A+B)=cosA cosB-sinA sinB$  এ  $B=A$:   $cos2A=cos^{2}A-sin^{2}A$',
 r'$sin^{2}A=1-cos^{2}A$ বসিয়ে:   $cos2A=cos^{2}A-1+cos^{2}A=[[2cos^{2}A-1]]$',
 r'$cos^{2}A=1-sin^{2}A$ বসিয়ে:   $cos2A=1-sin^{2}A-sin^{2}A=[[1-2sin^{2}A]]$'])

D += [
('PRF', None, 0, [
 r'**tan2A:**   $tan(A+B)=\frac{tanA+tanB}{1-tanA tanB}$  এ  $B=A$  ⇒   $[[tan2A=\frac{2tanA}{1-tan^{2}A}]]$',
 r'**tanA এর মাধ্যমে sin2A:**   $sin2A=\frac{2sinA cosA}{sin^{2}A+cos^{2}A}$;   লব ও হরকে $cos^{2}A$ দিয়ে ভাগ করে   $[[sin2A=\frac{2tanA}{1+tan^{2}A}]]$',
 r'**tanA এর মাধ্যমে cos2A:**   $cos2A=\frac{cos^{2}A-sin^{2}A}{cos^{2}A+sin^{2}A}$;   একইভাবে   $[[cos2A=\frac{1-tan^{2}A}{1+tan^{2}A}]]$',
 r'**ঘাত কমানোর সূত্র:**   $cos2A=2cos^{2}A-1$ থেকে  $[[2cos^{2}A=1+cos2A]]$;     $cos2A=1-2sin^{2}A$ থেকে  $[[2sin^{2}A=1-cos2A]]$']),
('C', '৬.২  প্রমাণ: 3A এর সূত্র'),
]

X(7, 'প্রমাণ কর যে, cos 3A = 4cos³A − 3 cos A', 'ম. বো. ২২', [
 r'$cos3A=cos(2A+A)=cos2A cosA-sin2A sinA$',
 r'$=(2cos^{2}A-1)cosA-2sinA cosA·sinA=2cos^{3}A-cosA-2sin^{2}A cosA$',
 r'$=2cos^{3}A-cosA-2(1-cos^{2}A)cosA=2cos^{3}A-cosA-2cosA+2cos^{3}A$',
 r'$=[[4cos^{3}A-3cosA]]=$ ডানপক্ষ'])

X(12, 'প্রমাণ কর যে, sin 3A = 3 sin A − 4 sin³A', "BUTEX'10-11", [
 r'$sin3A=sin(2A+A)=sin2A cosA+cos2A sinA$',
 r'$=2sinA cosA·cosA+(1-2sin^{2}A)sinA=2sinA cos^{2}A+sinA-2sin^{3}A$',
 r'$=2sinA(1-sin^{2}A)+sinA-2sin^{3}A=2sinA-2sin^{3}A+sinA-2sin^{3}A$',
 r'$=[[3sinA-4sin^{3}A]]=$ ডানপক্ষ'])

X(9, 'প্রমাণ কর যে, tan 3A = $\\frac{3 tan A-tan ^{3}A}{1-3 tan ^{2}A}$', 'ঢা. বো. ২৩', [
 r'ধরি $t=tanA$;   $tan2A=\frac{2t}{1-t^{2}}$',
 r'$tan3A=tan(2A+A)=\frac{tan2A+tanA}{1-tan2A tanA}=\frac{\frac{2t}{1-t^{2}}+t}{1-\frac{2t}{1-t^{2}}·t}$',
 r'লব ও হরকে $(1-t^{2})$ দিয়ে গুণ করে   $=\frac{2t+t-t^{3}}{1-t^{2}-2t^{2}}=\frac{3t-t^{3}}{1-3t^{2}}$',
 r'$=[[\frac{3tanA-tan^{3}A}{1-3tan^{2}A}]]=$ ডানপক্ষ'])

X(16, 'প্রমাণ কর যে, cot 3A = $\\frac{cot ^{3}A-3 cot A}{3 cot ^{2}A-1}$', "BUET'04-05", [
 r'$cot3A=\frac{1}{tan3A}=\frac{1-3tan^{2}A}{3tanA-tan^{3}A}$   (উদাহরণ ৬.৪ থেকে)',
 r'লব ও হরকে $cot^{3}A$ দিয়ে গুণ করি  ($tanA cotA=1$):',
 r'লব: $(1-3tan^{2}A)cot^{3}A=cot^{3}A-3cotA$;      হর: $(3tanA-tan^{3}A)cot^{3}A=3cot^{2}A-1$',
 r'⇒  $cot3A=[[\frac{cot^{3}A-3cotA}{3cot^{2}A-1}]]=$ ডানপক্ষ'])

D += [
('BOX', 0, [
 r'$sin2A=2sinA cosA=\frac{2tanA}{1+tan^{2}A}$                    $tan2A=\frac{2tanA}{1-tan^{2}A}$',
 r'$cos2A=cos^{2}A-sin^{2}A=2cos^{2}A-1=1-2sin^{2}A=\frac{1-tan^{2}A}{1+tan^{2}A}$',
 r'$2cos^{2}A=1+cos2A$                    $2sin^{2}A=1-cos2A$',
 r'$sin3A=3sinA-4sin^{3}A$          $cos3A=4cos^{3}A-3cosA$          $tan3A=\frac{3tanA-tan^{3}A}{1-3tan^{2}A}$']),
('NOTE', r'cos2A এর তিনটি রূপের মধ্যে সেটিই নাও যা অঙ্কে লাগে:  $1+cos2A$ থাকলে $2cos^{2}A$,   $1-cos2A$ থাকলে $2sin^{2}A$।'),
('C', '৬.৩  উচ্চতর গুণিতক: 4θ ও 5θ'),
]

X(8, 'প্রমাণ কর যে, cos 4θ = 8cos⁴θ − 8cos²θ + 1', '', [
 r'$cos4θ=cos(2·2θ)=2cos^{2}2θ-1$',
 r'$=2(2cos^{2}θ-1)^{2}-1=2(4cos^{4}θ-4cos^{2}θ+1)-1$',
 r'$=[[8cos^{4}θ-8cos^{2}θ+1]]=$ ডানপক্ষ'])

X(1, 'cos 5θ কে cos θ এর মাধ্যমে প্রকাশ কর।', '', [
 r'ধরি $c=cosθ$, $s=sinθ$।    $cos5θ=cos(3θ+2θ)=cos3θ cos2θ-sin3θ sin2θ$',
 r'$cos3θ cos2θ=(4c^{3}-3c)(2c^{2}-1)=8c^{5}-4c^{3}-6c^{3}+3c=8c^{5}-10c^{3}+3c$',
 r'$sin3θ sin2θ=(3s-4s^{3})·2sc=2s^{2}c(3-4s^{2})$;    $s^{2}=1-c^{2}$ বসিয়ে',
 r'$=2c(1-c^{2})(3-4+4c^{2})=2c(1-c^{2})(4c^{2}-1)=2c(-4c^{4}+5c^{2}-1)=-8c^{5}+10c^{3}-2c$',
 r'$cos5θ=(8c^{5}-10c^{3}+3c)-(-8c^{5}+10c^{3}-2c)=[[16cos^{5}θ-20cos^{3}θ+5cosθ]]$'])

X(13, 'প্রমাণ কর যে, sin 5θ = 16sin⁵θ − 20sin³θ + 5 sin θ', 'সি. বো. ২৩', [
 r'ধরি $s=sinθ$, $c=cosθ$।    $sin5θ=sin(3θ+2θ)=sin3θ cos2θ+cos3θ sin2θ$',
 r'$sin3θ cos2θ=(3s-4s^{3})(1-2s^{2})=3s-6s^{3}-4s^{3}+8s^{5}=8s^{5}-10s^{3}+3s$',
 r'$cos3θ sin2θ=(4c^{3}-3c)·2sc=2sc^{2}(4c^{2}-3)$;    $c^{2}=1-s^{2}$ বসিয়ে',
 r'$=2s(1-s^{2})(4-4s^{2}-3)=2s(1-s^{2})(1-4s^{2})=2s(1-5s^{2}+4s^{4})=8s^{5}-10s^{3}+2s$',
 r'$sin5θ=(8s^{5}-10s^{3}+3s)+(8s^{5}-10s^{3}+2s)=[[16sin^{5}θ-20sin^{3}θ+5sinθ]]$'])

D += [('C', '৬.৪  2A সূত্রে সরলীকরণ')]

X(17, 'প্রমাণ কর যে, tan A + cot A = 2 cosec 2A', '', [
 r'বামপক্ষ $=\frac{sinA}{cosA}+\frac{cosA}{sinA}=\frac{sin^{2}A+cos^{2}A}{sinA cosA}=\frac{1}{sinA cosA}$',
 r'$=\frac{2}{2sinA cosA}=\frac{2}{sin2A}=[[2cosec2A]]=$ ডানপক্ষ'])

X(18, 'প্রমাণ কর যে, cosec 2A − cot 2A = tan A', '', [
 r'বামপক্ষ $=\frac{1}{sin2A}-\frac{cos2A}{sin2A}=\frac{1-cos2A}{sin2A}$',
 r'$=\frac{2sin^{2}A}{2sinA cosA}=\frac{sinA}{cosA}=[[tanA]]=$ ডানপক্ষ'])

X(20, 'প্রমাণ কর যে, $\\frac{sin 2A}{1+cos 2A}$ = tan A', '', [
 r'বামপক্ষ $=\frac{2sinA cosA}{2cos^{2}A}=\frac{sinA}{cosA}=[[tanA]]=$ ডানপক্ষ'])

X(19, 'প্রমাণ কর যে, tan θ(1 + sec 2θ) = tan 2θ', '', [
 r'বামপক্ষ $=\frac{sinθ}{cosθ}·(1+\frac{1}{cos2θ})=\frac{sinθ}{cosθ}·\frac{cos2θ+1}{cos2θ}=\frac{sinθ}{cosθ}·\frac{2cos^{2}θ}{cos2θ}$',
 r'$=\frac{2sinθ cosθ}{cos2θ}=\frac{sin2θ}{cos2θ}=[[tan2θ]]=$ ডানপক্ষ'])

X(36, 'প্রমাণ কর যে, 1 + tan 2A tan A = sec 2A', "BIT'97-98", [
 r'বামপক্ষ $=1+\frac{sin2A sinA}{cos2A cosA}=\frac{cos2A cosA+sin2A sinA}{cos2A cosA}$',
 r'লব $=cos(2A-A)=cosA$   ⇒   বামপক্ষ $=\frac{cosA}{cos2A cosA}=\frac{1}{cos2A}=[[sec2A]]=$ ডানপক্ষ'])

X(33, 'প্রমাণ কর যে, sin 2x tan 2x = $\\frac{4 tan ^{2}x}{1-tan ^{4}x}$', '', [
 r'ধরি $t=tanx$:    $sin2x=\frac{2t}{1+t^{2}}$,    $tan2x=\frac{2t}{1-t^{2}}$',
 r'বামপক্ষ $=\frac{2t}{1+t^{2}}·\frac{2t}{1-t^{2}}=\frac{4t^{2}}{(1+t^{2})(1-t^{2})}=\frac{4t^{2}}{1-t^{4}}=[[\frac{4tan^{2}x}{1-tan^{4}x}]]$'])

X(29, 'প্রমাণ কর যে, $\\frac{cos x-cos 2x}{1-cos x}$ = 2 cos x + 1', '', [
 r'$cos2x=2cos^{2}x-1$  ⇒  লব $=cosx-2cos^{2}x+1=1+cosx-2cos^{2}x$',
 r'উৎপাদকে:  $1+cosx-2cos^{2}x=(1-cosx)(1+2cosx)$   [গুণ করে মিলিয়ে দেখো: $1+2cosx-cosx-2cos^{2}x$]',
 r'বামপক্ষ $=\frac{(1-cosx)(1+2cosx)}{1-cosx}=[[2cosx+1]]=$ ডানপক্ষ'])

X(21, 'প্রমাণ কর যে, $\\frac{sin A+sin 2A}{1+cos A+cos 2A}$ = tan A', '', [
 r'লব $=sinA+2sinA cosA=sinA(1+2cosA)$',
 r'হর $=1+cosA+2cos^{2}A-1=cosA+2cos^{2}A=cosA(1+2cosA)$',
 r'বামপক্ষ $=\frac{sinA(1+2cosA)}{cosA(1+2cosA)}=[[tanA]]=$ ডানপক্ষ'])

X(23, 'প্রমাণ কর যে, $\\frac{1-cos 2θ+sin 2θ}{1+cos 2θ+sin 2θ}$ = tan θ', '', [
 r'লব $=2sin^{2}θ+2sinθ cosθ=2sinθ(sinθ+cosθ)$      ($1-cos2θ=2sin^{2}θ$)',
 r'হর $=2cos^{2}θ+2sinθ cosθ=2cosθ(cosθ+sinθ)$      ($1+cos2θ=2cos^{2}θ$)',
 r'বামপক্ষ $=\frac{2sinθ(sinθ+cosθ)}{2cosθ(sinθ+cosθ)}=[[tanθ]]=$ ডানপক্ষ'])

X(24, 'প্রমাণ কর যে, $\\frac{cos ^{3}θ+sin ^{3}θ}{cos θ+sin θ}$ = 1 − $\\frac{1}{2}$ sin 2θ', '', [
 r'$a^{3}+b^{3}=(a+b)(a^{2}-ab+b^{2})$   ⇒   বামপক্ষ $=cos^{2}θ-sinθ cosθ+sin^{2}θ$',
 r'$=1-sinθ cosθ=1-\frac{1}{2}·2sinθ cosθ=[[1-\frac{1}{2}sin2θ]]=$ ডানপক্ষ'])

X(22, 'প্রমাণ কর যে, $\\frac{sin θ+cos θ}{\\sqrt{1+sin 2θ}}$ = 1', 'সি. বো. ২২', [
 r'$1+sin2θ=sin^{2}θ+cos^{2}θ+2sinθ cosθ=(sinθ+cosθ)^{2}$',
 r'$\sqrt{1+sin2θ}=sinθ+cosθ$   (ধরে নিচ্ছি $sinθ+cosθ>0$, যেমন $θ$ সূক্ষ্মকোণ)',
 r'বামপক্ষ $=\frac{sinθ+cosθ}{sinθ+cosθ}=[[1]]=$ ডানপক্ষ'])

X(40, 'প্রমাণ কর যে, $\\frac{sin α-\\sqrt{1+sin 2α}}{cos α-\\sqrt{1+sin 2α}}$ = cot α; যেখানে α ধনাত্মক সূক্ষ্মকোণ', '', [
 r'$1+sin2α=(sinα+cosα)^{2}$;    $α$ সূক্ষ্মকোণ ⇒ $sinα+cosα>0$ ⇒ $\sqrt{1+sin2α}=sinα+cosα$',
 r'লব $=sinα-sinα-cosα=-cosα$;      হর $=cosα-sinα-cosα=-sinα$',
 r'বামপক্ষ $=\frac{-cosα}{-sinα}=[[cotα]]=$ ডানপক্ষ'])

X(37, 'প্রমাণ কর যে, $\\frac{tan ^{2}(θ+\\frac{π}{4})-1}{tan ^{2}(θ+\\frac{π}{4})+1}$ = sin 2θ', 'ঢা. বো. ২৫; দি. বো. ২৩', [
 r'ধরি $X=θ+\frac{π}{4}$।   $cos2X=\frac{1-tan^{2}X}{1+tan^{2}X}$   ⇒   $\frac{tan^{2}X-1}{tan^{2}X+1}=-cos2X$',
 r'বামপক্ষ $=-cos(2θ+\frac{π}{2})=-(-sin2θ)=[[sin2θ]]=$ ডানপক্ষ      [$cos(\frac{π}{2}+x)=-sinx$]'])

D += [('C', '৬.৫  বর্গ ও চতুর্থ ঘাত: ঘাত কমাও')]

X(26, 'প্রমাণ কর যে, sin⁴x + cos⁴x = 1 − $\\frac{1}{2}$ sin²2x', '', [
 r'$a^{2}+b^{2}=(a+b)^{2}-2ab$;   $a=sin^{2}x$,  $b=cos^{2}x$',
 r'বামপক্ষ $=(sin^{2}x+cos^{2}x)^{2}-2sin^{2}x cos^{2}x=1-\frac{1}{2}(2sinx cosx)^{2}$',
 r'$=[[1-\frac{1}{2}sin^{2}2x]]=$ ডানপক্ষ'])

X(14, 'প্রমাণ কর যে, sin⁸θ + cos⁸θ = 1 − sin²2θ + $\\frac{1}{8}$ sin⁴2θ', '', [
 r'আবার $a^{2}+b^{2}=(a+b)^{2}-2ab$;   $a=sin^{4}θ$,  $b=cos^{4}θ$',
 r'বামপক্ষ $=(sin^{4}θ+cos^{4}θ)^{2}-2sin^{4}θ cos^{4}θ$',
 r'উদাহরণ ৬.২২ থেকে $sin^{4}θ+cos^{4}θ=1-\frac{1}{2}sin^{2}2θ$;    $sinθ cosθ=\frac{1}{2}sin2θ$ ⇒ $sin^{4}θ cos^{4}θ=\frac{1}{16}sin^{4}2θ$',
 r'বামপক্ষ $=(1-\frac{1}{2}sin^{2}2θ)^{2}-\frac{2}{16}sin^{4}2θ=1-sin^{2}2θ+\frac{1}{4}sin^{4}2θ-\frac{1}{8}sin^{4}2θ$',
 r'$=[[1-sin^{2}2θ+\frac{1}{8}sin^{4}2θ]]=$ ডানপক্ষ'])

X(15, 'প্রমাণ কর যে, sin²($\\frac{π}{8}$ + $\\frac{θ}{2}$) − sin²($\\frac{π}{8}$ − $\\frac{θ}{2}$) = $\\frac{1}{\\sqrt{2}}$ sin θ', 'ব. বো. ২৫; রা. বো. ১০; সি. বো. ০৫', [
 r'ধরি $X=\frac{π}{8}+\frac{θ}{2}$,  $Y=\frac{π}{8}-\frac{θ}{2}$   ⇒   $X+Y=\frac{π}{4}$,   $X-Y=θ$',
 r'$2sin^{2}X=1-cos2X$ ব্যবহার করে:   বামপক্ষ $=\frac{1}{2}\{(1-cos2X)-(1-cos2Y)\}=\frac{1}{2}(cos2Y-cos2X)$',
 r'$cos2Y-cos2X=2sin(X+Y)sin(X-Y)$   ⇒   বামপক্ষ $=sin(X+Y)sin(X-Y)=sin\frac{π}{4}sinθ$',
 r'$=[[\frac{1}{\sqrt{2}}sinθ]]=$ ডানপক্ষ'])

X(34, 'প্রমাণ কর যে, sin²(60° + A) + sin²A + sin²(60° − A) = $\\frac{3}{2}$', '', [
 r'প্রতিটি বর্গে $sin^{2}x=\frac{1}{2}(1-cos2x)$:',
 r'বামপক্ষ $=\frac{1}{2}\{3-cos(120°+2A)-cos2A-cos(120°-2A)\}$',
 r'$cos(120°+2A)+cos(120°-2A)=2cos120°cos2A=2(-\frac{1}{2})cos2A=-cos2A$',
 r'বামপক্ষ $=\frac{1}{2}\{3-(-cos2A)-cos2A\}=[[\frac{3}{2}]]=$ ডানপক্ষ'])

X(25, 'প্রমাণ কর যে, cos nA cos(n + 2)A − cos²(n + 1)A + sin²A = 0', '', [
 r'$cos nA cos(n+2)A=\frac{1}{2}\{cos(2n+2)A+cos2A\}$     ($2cosX cosY=cos(X+Y)+cos(X-Y)$)',
 r'$cos^{2}(n+1)A=\frac{1}{2}\{1+cos(2n+2)A\}$;      $sin^{2}A=\frac{1}{2}(1-cos2A)$',
 r'বামপক্ষ $=\frac{1}{2}\{cos(2n+2)A+cos2A-1-cos(2n+2)A+1-cos2A\}=[[0]]=$ ডানপক্ষ'])

D += [
('C', '৬.৬  3A সূত্রের ঘন রূপ'),
('PRF', None, 0, [
 r'$cos3A=4cos^{3}A-3cosA$  থেকে   $[[4cos^{3}A=3cosA+cos3A]]$',
 r'$sin3A=3sinA-4sin^{3}A$  থেকে   $[[4sin^{3}A=3sinA-sin3A]]$',
 r'**ব্যবহার:** $cos^{3}$ বা $sin^{3}$ দেখলেই এই রূপে ভেঙে ফেলো, তাতে ঘাত কমে গুণিতক কোণ আসে']),
]

X(28, 'প্রমাণ কর যে, 4cos³x sin 3x + 4sin³x cos 3x = 3 sin 4x', '', [
 r'বামপক্ষ $=(3cosx+cos3x)sin3x+(3sinx-sin3x)cos3x$',
 r'$=3sin3x cosx+cos3x sin3x+3cos3x sinx-sin3x cos3x$',
 r'$=3(sin3x cosx+cos3x sinx)=3sin(3x+x)=[[3sin4x]]=$ ডানপক্ষ'])

X(27, 'প্রমাণ কর যে, cos³A cos 3A + sin³A sin 3A = cos³2A', 'য. বো. ০৩', [
 r'বামপক্ষ $=\frac{1}{4}\{(3cosA+cos3A)cos3A+(3sinA-sin3A)sin3A\}$',
 r'$=\frac{1}{4}\{3(cos3A cosA+sin3A sinA)+cos^{2}3A-sin^{2}3A\}=\frac{1}{4}\{3cos(3A-A)+cos6A\}$',
 r'$=\frac{1}{4}(3cos2A+cos6A)$;     $cos6A=cos3(2A)=4cos^{3}2A-3cos2A$',
 r'$=\frac{1}{4}(3cos2A+4cos^{3}2A-3cos2A)=[[cos^{3}2A]]=$ ডানপক্ষ'])

X(30, 'প্রমাণ কর যে, cos³x + cos³(120° + x) + cos³(240° + x) = $\\frac{3}{4}$ cos 3x', '', [
 r'প্রতিটিতে $cos^{3}y=\frac{1}{4}(3cosy+cos3y)$   ⇒   বামপক্ষ $=\frac{3}{4}Σcos+\frac{1}{4}Σcos3y$',
 r'$Σcos=cosx+cos(120°+x)+cos(240°+x)=0$   (টাইপ ৪ এর প্রমাণ: $cos(120°+x)+cos(240°+x)=2cos(180°+x)cos60°=-cosx$)',
 r'$cos3(120°+x)=cos(360°+3x)=cos3x$;     $cos3(240°+x)=cos(720°+3x)=cos3x$   ⇒   $Σcos3y=3cos3x$',
 r'বামপক্ষ $=\frac{3}{4}·0+\frac{1}{4}·3cos3x=[[\frac{3}{4}cos3x]]=$ ডানপক্ষ'])

X(31, 'প্রমাণ কর যে, cos³x + cos³(60° − x) + cos³(60° + x) = $\\frac{1}{4}$(6 cos x − cos 3x)', 'সি. বো. ২২', [
 r'বামপক্ষ $=\frac{1}{4}\{3(cosx+cos(60°-x)+cos(60°+x))+(cos3x+cos(180°-3x)+cos(180°+3x))\}$',
 r'$cos(60°-x)+cos(60°+x)=2cos60°cosx=cosx$   ⇒   প্রথম বন্ধনী $=cosx+cosx=2cosx$',
 r'$cos(180°-3x)=-cos3x$,   $cos(180°+3x)=-cos3x$   ⇒   দ্বিতীয় বন্ধনী $=cos3x-2cos3x=-cos3x$',
 r'বামপক্ষ $=\frac{1}{4}(3·2cosx-cos3x)=[[\frac{1}{4}(6cosx-cos3x)]]=$ ডানপক্ষ'])

X(32, 'প্রমাণ কর যে, sin³x + sin³(120° + x) + sin³(240° + x) = −$\\frac{3}{4}$ sin 3x',
  "RUET'13-14; ব. বো. ১৪; রা. বো. ০৬, ০০; সি. বো. ০২, ০৪, ১০; চ. বো. ০৭; মা. বো. ০৬", [
 r'প্রতিটিতে $sin^{3}y=\frac{1}{4}(3siny-sin3y)$   ⇒   বামপক্ষ $=\frac{3}{4}Σsin-\frac{1}{4}Σsin3y$',
 r'$sin(120°+x)+sin(240°+x)=2sin(180°+x)cos60°=-sinx$   ⇒   $Σsin=sinx-sinx=0$',
 r'$sin(360°+3x)=sin3x$,   $sin(720°+3x)=sin3x$   ⇒   $Σsin3y=3sin3x$',
 r'বামপক্ষ $=0-\frac{1}{4}·3sin3x=[[-\frac{3}{4}sin3x]]=$ ডানপক্ষ'])

D += [('C', '৬.৭  ধারাবাহিক গুণফল ও কাটাকাটি (টেলিস্কোপিং)')]

X(35, 'প্রমাণ কর যে, sin 32θ = 2⁵ sin θ cos θ cos 2θ cos 2²θ cos 2³θ cos 2⁴θ', '', [
 r'**কৌশল:** বারবার $2sinx cosx=sin2x$',
 r'ডানপক্ষ $=2^{4}(2sinθ cosθ)cos2θ cos4θ cos8θ cos16θ=2^{3}(2sin2θ cos2θ)cos4θ cos8θ cos16θ$',
 r'$=2^{2}(2sin4θ cos4θ)cos8θ cos16θ=2(2sin8θ cos8θ)cos16θ=2sin16θ cos16θ$',
 r'$=[[sin32θ]]=$ বামপক্ষ'])

X(38, 'প্রমাণ কর যে, tan θ + 2 tan 2θ + 4 tan 4θ + 8 cot 8θ = cot θ', "BIT'98-99; দি. বো. ২৫; চ. বো. ১৫; সি. বো. ০৮; য. বো. ০২", [
 r'**মূল অভেদ:**   $cotx-tanx=\frac{cos^{2}x-sin^{2}x}{sinx cosx}=\frac{2cos2x}{sin2x}=2cot2x$   ⇒   $[[tanx=cotx-2cot2x]]$',
 r'$x=θ$:   $tanθ=cotθ-2cot2θ$',
 r'$x=2θ$, দুই দিয়ে গুণ:   $2tan2θ=2cot2θ-4cot4θ$',
 r'$x=4θ$, চার দিয়ে গুণ:   $4tan4θ=4cot4θ-8cot8θ$',
 r'যোগ করে:   $tanθ+2tan2θ+4tan4θ=cotθ-8cot8θ$   ⇒   বামপক্ষ $=cotθ-8cot8θ+8cot8θ=[[cotθ]]$'])

X(2, '$θ=\\frac{67π}{6}$ হলে $tanθ+2tan2θ+4tan4θ+8cot8θ$ এর মান নির্ণয় কর।', '', [
 r'উদাহরণ ৬.৩৩ থেকে রাশি $=cotθ$',
 r'$\frac{67π}{6}=11π+\frac{π}{6}$;    cot এর পর্যায় $π$   ⇒   $cot\frac{67π}{6}=cot\frac{π}{6}=[[\sqrt{3}]]$'])

X(3, '$sin(θ) sec(3θ)+sin(3θ) sec(3²θ)+sin(3²θ) sec(3³θ)+…… n$ তম পদ পর্যন্ত সমষ্টি নির্ণয় কর।', '', [
 r'**মূল অভেদ:**   $tan3x-tanx=\frac{sin3x cosx-cos3x sinx}{cos3x cosx}=\frac{sin2x}{cos3x cosx}=\frac{2sinx cosx}{cos3x cosx}=\frac{2sinx}{cos3x}$',
 r'⇒   $sinx sec3x=\frac{1}{2}(tan3x-tanx)$',
 r'$r$ তম পদ ($x=3^{r-1}θ$):   $\frac{1}{2}(tan3^{r}θ-tan3^{r-1}θ)$',
 r'যোগফল $=\frac{1}{2}\{(tan3θ-tanθ)+(tan3^{2}θ-tan3θ)+…+(tan3^{n}θ-tan3^{n-1}θ)\}$;   মাঝের সব পদ কেটে যায়',
 r'$=[[\frac{1}{2}(tan3^{n}θ-tanθ)]]$'])

X(41, 'প্রমাণ কর যে, (2 cos θ − 1)(2 cos 2θ − 1)(2 cos 2²θ − 1) ··· (2 cos 2ⁿ⁻¹θ − 1) = $\\frac{2 cos 2^{n}θ+1}{2 cos θ+1}$', '', [
 r'**মূল অভেদ:**   $(2cosx-1)(2cosx+1)=4cos^{2}x-1=2(1+cos2x)-1=2cos2x+1$',
 r'⇒   $2cosx-1=\frac{2cos2x+1}{2cosx+1}$',
 r'বামপক্ষ $=\frac{2cos2θ+1}{2cosθ+1}·\frac{2cos4θ+1}{2cos2θ+1}·\frac{2cos8θ+1}{2cos4θ+1}···\frac{2cos2^{n}θ+1}{2cos2^{n-1}θ+1}$',
 r'পরপর লব-হর কেটে যায়   ⇒   বামপক্ষ $=[[\frac{2cos2^{n}θ+1}{2cosθ+1}]]=$ ডানপক্ষ'])

X(42, 'প্রমাণ কর যে, (i) sec x = $\\frac{2}{\\sqrt{2+\\sqrt{2+2 cos 4x}}}$  (ii) sec x = $\\frac{2}{\\sqrt{2+\\sqrt{2+\\sqrt{2+\\sqrt{2+2 cos 16x}}}}}$', 'য. বো. ২৩, ০৫; ঢা. বো. ১৯, ১৪', [
 r'**মূল অভেদ:**   $2+2cos2y=2(1+cos2y)=4cos^{2}y$   ⇒   $\sqrt{2+2cos2y}=2cosy$   (cos ধনাত্মক ধরে)',
 r'(i)  ভেতর থেকে:   $\sqrt{2+2cos4x}=2cos2x$   ⇒   $\sqrt{2+2cos2x}=2cosx$',
 r'ডানপক্ষ $=\frac{2}{2cosx}=[[secx]]$',
 r'(ii)  $\sqrt{2+2cos16x}=2cos8x$ → $\sqrt{2+2cos8x}=2cos4x$ → $\sqrt{2+2cos4x}=2cos2x$ → $\sqrt{2+2cos2x}=2cosx$',
 r'ডানপক্ষ $=\frac{2}{2cosx}=[[secx]]$       (প্রতিটি cos ধনাত্মক হতে হবে, যেমন $0<x<\frac{π}{16}$)'])

X(39, 'প্রমাণ কর যে, $\\frac{cos8θ+6cos6θ+15cos4θ+10cos2θ}{cos7θ+5cos5θ+10cos3θ}=2cosθ$।', '', [
 r'**কৌশল:** হরকে $2cosθ$ দিয়ে গুণ করে লবের সাথে মেলাই   ($2cosA cosB=cos(A+B)+cos(A-B)$)',
 r'$2cosθ cos7θ=cos8θ+cos6θ$;     $2cosθ·5cos5θ=5cos6θ+5cos4θ$;     $2cosθ·10cos3θ=10cos4θ+10cos2θ$',
 r'যোগ:   $cos8θ+6cos6θ+15cos4θ+10cos2θ=$ লব   ⇒   $2cosθ×$হর $=$ লব',
 r'⇒   বামপক্ষ $=[[2cosθ]]=$ ডানপক্ষ'])

D += [('C', '৬.৮  মান নির্ণয় ও শর্তসাপেক্ষ সমস্যা')]

X(10, 'প্রমাণ কর যে, $tan7A·tan4A·tan3A=tan7A-tan4A-tan3A$।', '', [
 r'$7A=4A+3A$   ⇒   $tan7A=\frac{tan4A+tan3A}{1-tan4A tan3A}$',
 r'আড়গুণন:   $tan7A-tan7A tan4A tan3A=tan4A+tan3A$',
 r'⇒   $[[tan7A tan4A tan3A=tan7A-tan4A-tan3A]]$'])

X(4, '$cosθ=\\frac{1}{2}(x+\\frac{1}{x})$ হলে $cos4θ$ এর মান নির্ণয় কর।', "RUET'12-13", [
 r'$cos2θ=2cos^{2}θ-1=2·\frac{1}{4}(x+\frac{1}{x})^{2}-1=\frac{1}{2}(x^{2}+2+\frac{1}{x^{2}})-1=\frac{1}{2}(x^{2}+\frac{1}{x^{2}})$',
 r'$cos4θ=2cos^{2}2θ-1=2·\frac{1}{4}(x^{2}+\frac{1}{x^{2}})^{2}-1=\frac{1}{2}(x^{4}+2+\frac{1}{x^{4}})-1$',
 r'$=[[\frac{1}{2}(x^{4}+\frac{1}{x^{4}})]]$'])

X(6, '$tanθ=\\frac{1}{5}$ ও $tanφ=\\frac{1}{11}$ হলে $sin4θ+cos2φ=$?', "KUET'25-26", [
 r'$tan2θ=\frac{2·\frac{1}{5}}{1-\frac{1}{25}}=\frac{\frac{2}{5}}{\frac{24}{25}}=\frac{5}{12}$',
 r'$sin4θ=\frac{2tan2θ}{1+tan^{2}2θ}=\frac{\frac{10}{12}}{1+\frac{25}{144}}=\frac{10}{12}·\frac{144}{169}=\frac{120}{169}$',
 r'$cos2φ=\frac{1-tan^{2}φ}{1+tan^{2}φ}=\frac{1-\frac{1}{121}}{1+\frac{1}{121}}=\frac{120}{122}=\frac{60}{61}$',
 r'যোগফল $=\frac{120}{169}+\frac{60}{61}=\frac{120×61+60×169}{169×61}=\frac{7320+10140}{10309}=[[\frac{17460}{10309}]]$'])

X(5, '$x cosθ+y sinθ=x secθ+y cosecθ=z$ হলে $sin2θ$ কে $x, y, z$ এর মাধ্যমে প্রকাশ কর।', "BUET'23-24", [
 r'ধরি $s=sinθ$, $c=cosθ$।    প্রথমটি: $z=xc+ys$;     দ্বিতীয়টি: $z=\frac{x}{c}+\frac{y}{s}=\frac{xs+yc}{sc}$',
 r'দুটি গুণ করে:   $z^{2}=\frac{(xc+ys)(xs+yc)}{sc}=\frac{x^{2}sc+xyc^{2}+xys^{2}+y^{2}sc}{sc}$',
 r'$=\frac{sc(x^{2}+y^{2})+xy(s^{2}+c^{2})}{sc}=x^{2}+y^{2}+\frac{xy}{sc}$',
 r'⇒   $z^{2}-x^{2}-y^{2}=\frac{xy}{sc}=\frac{2xy}{2sc}=\frac{2xy}{sin2θ}$',
 r'⇒   $[[sin2θ=\frac{2xy}{z^{2}-x^{2}-y^{2}}]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['অঙ্কের ধরন', 'সূত্র বা কৌশল'],
 ['$1±cos2A$ আছে', '$1+cos2A=2cos^{2}A$,   $1-cos2A=2sin^{2}A$'],
 ['শুধু tan দেওয়া', '$sin2A=\\frac{2tanA}{1+tan^{2}A}$,   $cos2A=\\frac{1-tan^{2}A}{1+tan^{2}A}$'],
 ['$sin^{4}+cos^{4}$ ধরন', '$a^{2}+b^{2}=(a+b)^{2}-2ab$'],
 ['$cos^{3}$, $sin^{3}$', '$4cos^{3}A=3cosA+cos3A$,   $4sin^{3}A=3sinA-sin3A$'],
 ['$cosθcos2θcos4θ…$', 'আগে $sinθ$ দিয়ে গুণ, বারবার $2sinx cosx=sin2x$'],
 ['$tanθ+2tan2θ+…$', '$tanx=cotx-2cot2x$'],
 ['গুণফল বা যোগফলের শিকল', 'এক পদকে দুটি পদের ভাগফল বা বিয়োগফল বানাও, কাটাকাটি']]),
]
