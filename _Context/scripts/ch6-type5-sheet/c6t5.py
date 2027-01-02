# -*- coding: utf-8 -*-
# Chapter 6 Type 5 solutions: one step per line.  (group title, strategy, [(old example no, text)])
# line rules: no "$" = whole line is math; "##" = reason; "[[ ]]" = red result; "@" = bold sub-heading
G = [
('একটি অনুপাত দেওয়া থাকলে অন্যগুলো বের করা',
 r'$sin^{2}θ+cos^{2}θ=1$ থেকে বাকি অনুপাত বের করো; $±$ চিহ্ন ঠিক করো চতুর্ভাগ দেখে', [
(1, r'''
@(i) $sinθ$ কে $tanθ$ এর মাধ্যমে
$cosθ$ দিয়ে ভাগ ও গুণ করি:
sinθ=\frac{sinθ}{cosθ}×cosθ
=tanθ×cosθ
=tanθ×\frac{1}{secθ}
=\frac{tanθ}{secθ} … (1)
আমরা জানি, $sec^{2}θ=1+tan^{2}θ$
⇒secθ=\sqrt{1+tan^{2}θ} ## θ সূক্ষ্মকোণ, তাই $secθ>0$
(1) এ $secθ$ এর মান বসাই:
∴sinθ=[[\frac{tanθ}{\sqrt{1+tan^{2}θ}}]]
@(ii) $cosθ$ কে $cotθ$ এর মাধ্যমে
$sinθ$ দিয়ে ভাগ ও গুণ করি:
cosθ=\frac{cosθ}{sinθ}×sinθ
=cotθ×sinθ
=cotθ×\frac{1}{cosecθ}
=\frac{cotθ}{cosecθ} … (2)
আমরা জানি, $cosec^{2}θ=1+cot^{2}θ$
⇒cosecθ=\sqrt{1+cot^{2}θ} ## θ সূক্ষ্মকোণ, তাই $cosecθ>0$
(2) এ $cosecθ$ এর মান বসাই:
∴cosθ=[[\frac{cotθ}{\sqrt{1+cot^{2}θ}}]]
'''),
(3, r'''
দেওয়া আছে, $tanθ=\frac{a}{b}$
প্রদত্ত রাশি $=\frac{a sinθ-b cosθ}{a sinθ+b cosθ}$
লব ও হরকে $cosθ$ দিয়ে ভাগ করি:
=\frac{a tanθ-b}{a tanθ+b} ## $\frac{sinθ}{cosθ}=tanθ$
$tanθ=\frac{a}{b}$ বসাই:
=\frac{a×\frac{a}{b}-b}{a×\frac{a}{b}+b}
=\frac{\frac{a^{2}}{b}-b}{\frac{a^{2}}{b}+b}
লব ও হরকে $b$ দিয়ে গুণ করি:
=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]
'''),
(2, r'''
দেওয়া আছে, $cosθ=\frac{3}{\sqrt{13}}$
⇒cos^{2}θ=\frac{9}{13}
sin^{2}θ=1-cos^{2}θ
=1-\frac{9}{13}
=\frac{4}{13}
cot^{2}θ=\frac{cos^{2}θ}{sin^{2}θ}
=\frac{9}{13}×\frac{13}{4}
=\frac{9}{4}
প্রদত্ত রাশি $=\frac{2-cot^{2}θ}{2+cot^{2}θ}$
=\frac{2-\frac{9}{4}}{2+\frac{9}{4}}
লব ও হরকে $4$ দিয়ে গুণ করি:
=\frac{8-9}{8+9}
=[[-\frac{1}{17}]]
'''),
(29, r'''
দেওয়া আছে, $secx=-2$
⇒cosx=-\frac{1}{2}
sin^{2}x=1-cos^{2}x
=1-\frac{1}{4}
=\frac{3}{4}
$π<x<\frac{3π}{2}$, তাই $x$ তৃতীয় চতুর্ভাগে।
তৃতীয় চতুর্ভাগে $sinx$ ঋণাত্মক:
⇒sinx=-\frac{\sqrt{3}}{2}
tanx=\frac{sinx}{cosx}
=\frac{-\frac{\sqrt{3}}{2}}{-\frac{1}{2}}
=\sqrt{3}
L.H.S =cosx+tanx
=-\frac{1}{2}+\sqrt{3}
=[[\frac{2\sqrt{3}-1}{2}]] = R.H.S (প্রমাণিত)
'''),
(37, r'''
দেওয়া আছে, $cosecα=\frac{a}{b}$
⇒sinα=\frac{b}{a}
cos^{2}α=1-sin^{2}α
=1-\frac{b^{2}}{a^{2}}
=\frac{a^{2}-b^{2}}{a^{2}}
⇒cosα=±\frac{\sqrt{a^{2}-b^{2}}}{a} ## চতুর্ভাগ বলা নেই, তাই $±$
L.H.S =tanα
=\frac{sinα}{cosα}
=\frac{b}{a}×(±\frac{a}{\sqrt{a^{2}-b^{2}}})
=[[±\frac{b}{\sqrt{a^{2}-b^{2}}}]] = R.H.S (প্রমাণিত)
'''),
(4, r'''
দেওয়া আছে, $cosθ=\frac{2x}{x^{2}+1}$
sin^{2}θ=1-cos^{2}θ
=1-\frac{4x^{2}}{(x^{2}+1)^{2}}
=\frac{(x^{2}+1)^{2}-4x^{2}}{(x^{2}+1)^{2}}
=\frac{x^{4}+2x^{2}+1-4x^{2}}{(x^{2}+1)^{2}}
=\frac{x^{4}-2x^{2}+1}{(x^{2}+1)^{2}}
=\frac{(x^{2}-1)^{2}}{(x^{2}+1)^{2}}
⇒sinθ=\frac{x^{2}-1}{x^{2}+1} ## θ সূক্ষ্মকোণ ও $x>1$, তাই ধনাত্মক
tanθ=\frac{sinθ}{cosθ}
=\frac{x^{2}-1}{x^{2}+1}×\frac{x^{2}+1}{2x}
=\frac{x^{2}-1}{2x}
secθ=\frac{1}{cosθ}
=\frac{x^{2}+1}{2x}
∴tanθ+secθ=\frac{x^{2}-1}{2x}+\frac{x^{2}+1}{2x}
=\frac{2x^{2}}{2x}
=[[x]]
'''),
]),
('sin ও cos এ রূপান্তর করে প্রমাণ',
 r'$tan, cot, sec, cosec$ কে $sin, cos$ এ লিখে লসাগু নাও, তারপর $sin^{2}θ+cos^{2}θ=1$ বসাও', [
(9, r'''
L.H.S =\frac{sinA-2sin^{3}A}{2cos^{3}A-cosA}
লব থেকে $sinA$, হর থেকে $cosA$ সাধারণ নিই:
=\frac{sinA(1-2sin^{2}A)}{cosA(2cos^{2}A-1)}
হরে $cos^{2}A=1-sin^{2}A$ বসাই:
=\frac{sinA(1-2sin^{2}A)}{cosA\{2(1-sin^{2}A)-1\}}
=\frac{sinA(1-2sin^{2}A)}{cosA(2-2sin^{2}A-1)}
=\frac{sinA(1-2sin^{2}A)}{cosA(1-2sin^{2}A)}
=\frac{sinA}{cosA} ## $(1-2sin^{2}A)$ কেটে
=[[tanA]] = R.H.S (প্রমাণিত)
'''),
(30, r'''
তিনটি বন্ধনী আলাদা করে সরল করি।
@১ম বন্ধনী
secα-cosα=\frac{1}{cosα}-cosα
=\frac{1-cos^{2}α}{cosα}
=\frac{sin^{2}α}{cosα}
@২য় বন্ধনী
cosecα-sinα=\frac{1}{sinα}-sinα
=\frac{1-sin^{2}α}{sinα}
=\frac{cos^{2}α}{sinα}
@৩য় বন্ধনী
tanα+cotα=\frac{sinα}{cosα}+\frac{cosα}{sinα}
=\frac{sin^{2}α+cos^{2}α}{sinα cosα}
=\frac{1}{sinα cosα}
তিনটি মান বসাই:
L.H.S =\frac{sin^{2}α}{cosα}×\frac{cos^{2}α}{sinα}×\frac{1}{sinα cosα}
=\frac{sin^{2}α cos^{2}α}{sin^{2}α cos^{2}α}
=[[1]] = R.H.S (প্রমাণিত)
'''),
(5, r'''
L.H.S =sin^{2}α tanα+cos^{2}α cotα+2sinα cosα
=sin^{2}α×\frac{sinα}{cosα}+cos^{2}α×\frac{cosα}{sinα}+2sinα cosα
=\frac{sin^{3}α}{cosα}+\frac{cos^{3}α}{sinα}+2sinα cosα
লসাগু $sinα cosα$ নিই:
=\frac{sin^{4}α+cos^{4}α+2sin^{2}α cos^{2}α}{sinα cosα}
=\frac{(sin^{2}α+cos^{2}α)^{2}}{sinα cosα} ## $a^{2}+b^{2}+2ab=(a+b)^{2}$
=\frac{1}{sinα cosα} ## $sin^{2}α+cos^{2}α=1$
R.H.S =tanα+cotα
=\frac{sinα}{cosα}+\frac{cosα}{sinα}
=\frac{sin^{2}α+cos^{2}α}{sinα cosα}
=\frac{1}{sinα cosα}
∴ L.H.S = R.H.S (প্রমাণিত)
'''),
(33, r'''
@১ম পদ
\frac{tan^{3}α}{1+tan^{2}α}=\frac{tan^{3}α}{sec^{2}α} ## $1+tan^{2}α=sec^{2}α$
=\frac{sin^{3}α}{cos^{3}α}×cos^{2}α
=\frac{sin^{3}α}{cosα}
@২য় পদ
\frac{cot^{3}α}{1+cot^{2}α}=\frac{cot^{3}α}{cosec^{2}α} ## $1+cot^{2}α=cosec^{2}α$
=\frac{cos^{3}α}{sin^{3}α}×sin^{2}α
=\frac{cos^{3}α}{sinα}
দুটি পদ যোগ করি:
L.H.S =\frac{sin^{3}α}{cosα}+\frac{cos^{3}α}{sinα}
=\frac{sin^{4}α+cos^{4}α}{sinα cosα}
সূত্র: $a^{2}+b^{2}=(a+b)^{2}-2ab$
এখানে $a=sin^{2}α$ এবং $b=cos^{2}α$:
=\frac{(sin^{2}α+cos^{2}α)^{2}-2sin^{2}α cos^{2}α}{sinα cosα}
=[[\frac{1-2sin^{2}α cos^{2}α}{sinα cosα}]] = R.H.S (প্রমাণিত)
'''),
]),
('বীজগণিতের সূত্র বসিয়ে প্রমাণ',
 r'$a^{2}-b^{2}=(a+b)(a-b)$ এবং $a^{3}±b^{3}=(a±b)^{3}∓3ab(a±b)$', [
(6, r'''
L.H.S $=(tanθ+cotθ+secθ)(tanθ+cotθ-secθ)$
সূত্র: $(a+b)(a-b)=a^{2}-b^{2}$
এখানে $a=tanθ+cotθ$ এবং $b=secθ$:
=(tanθ+cotθ)^{2}-sec^{2}θ
=tan^{2}θ+2tanθ cotθ+cot^{2}θ-sec^{2}θ
=tan^{2}θ+2+cot^{2}θ-sec^{2}θ ## $tanθ cotθ=1$
$2$ কে $1+1$ লিখি:
=(1+tan^{2}θ)+(1+cot^{2}θ)-sec^{2}θ
=sec^{2}θ+cosec^{2}θ-sec^{2}θ
=[[cosec^{2}θ]] = R.H.S (প্রমাণিত)
'''),
(32, r'''
@১ম পদ: $a^{3}+b^{3}=(a+b)(a^{2}-ab+b^{2})$
\frac{sin^{3}α+cos^{3}α}{sinα+cosα}
=\frac{(sinα+cosα)(sin^{2}α-sinα cosα+cos^{2}α)}{sinα+cosα}
=sin^{2}α-sinα cosα+cos^{2}α
=1-sinα cosα
@২য় পদ: $a^{3}-b^{3}=(a-b)(a^{2}+ab+b^{2})$
\frac{sin^{3}α-cos^{3}α}{sinα-cosα}
=\frac{(sinα-cosα)(sin^{2}α+sinα cosα+cos^{2}α)}{sinα-cosα}
=sin^{2}α+sinα cosα+cos^{2}α
=1+sinα cosα
দুটি পদ যোগ করি:
L.H.S =(1-sinα cosα)+(1+sinα cosα)
=[[2]] = R.H.S (প্রমাণিত)
'''),
(7, r'''
L.H.S =cos^{6}α+sin^{6}α
=(cos^{2}α)^{3}+(sin^{2}α)^{3}
সূত্র: $a^{3}+b^{3}=(a+b)^{3}-3ab(a+b)$
এখানে $a=cos^{2}α$ এবং $b=sin^{2}α$:
=(cos^{2}α+sin^{2}α)^{3}-3cos^{2}α sin^{2}α(cos^{2}α+sin^{2}α)
=1^{3}-3cos^{2}α sin^{2}α×1
=[[1-3sin^{2}α cos^{2}α]] = R.H.S (প্রমাণিত)
@একই পদ্ধতি (লিখিত ২১): প্রমাণ কর, $cosec^{6}α-cot^{6}α=1+3cosec^{2}α cot^{2}α$
L.H.S =cosec^{6}α-cot^{6}α
=(cosec^{2}α)^{3}-(cot^{2}α)^{3}
সূত্র: $a^{3}-b^{3}=(a-b)^{3}+3ab(a-b)$
এখানে $a=cosec^{2}α$ এবং $b=cot^{2}α$:
=(cosec^{2}α-cot^{2}α)^{3}+3cosec^{2}α cot^{2}α(cosec^{2}α-cot^{2}α)
=1^{3}+3cosec^{2}α cot^{2}α×1 ## $cosec^{2}α-cot^{2}α=1$
=[[1+3cosec^{2}α cot^{2}α]] = R.H.S (প্রমাণিত)
'''),
(31, r'''
ধরি, $s=sinθ+cosθ$ এবং $p=sinθ cosθ$
s^{2}=sin^{2}θ+cos^{2}θ+2sinθ cosθ
⇒s^{2}=1+2p
⇒2p=s^{2}-1 … (1)
সূত্র: $a^{3}+b^{3}=(a+b)^{3}-3ab(a+b)$
sin^{3}θ+cos^{3}θ=s^{3}-3ps
L.H.S $=3(sinθ+cosθ)-2(sin^{3}θ+cos^{3}θ)$
=3s-2(s^{3}-3ps)
=3s-2s^{3}+6ps
=3s-2s^{3}+3s×2p
(1) থেকে $2p=s^{2}-1$ বসাই:
=3s-2s^{3}+3s(s^{2}-1)
=3s-2s^{3}+3s^{3}-3s
=s^{3}
=[[(sinθ+cosθ)^{3}]] = R.H.S (প্রমাণিত)
'''),
(11, r'''
ধরি, $k=sin^{2}x cos^{2}x$
@$sin^{4}x+cos^{4}x$ এর মান
সূত্র: $a^{2}+b^{2}=(a+b)^{2}-2ab$
এখানে $a=sin^{2}x$ এবং $b=cos^{2}x$:
sin^{4}x+cos^{4}x=(sin^{2}x+cos^{2}x)^{2}-2sin^{2}x cos^{2}x
=1^{2}-2k
=1-2k … (1)
@$sin^{6}x+cos^{6}x$ এর মান
সূত্র: $a^{3}+b^{3}=(a+b)^{3}-3ab(a+b)$
sin^{6}x+cos^{6}x=(sin^{2}x+cos^{2}x)^{3}-3k(sin^{2}x+cos^{2}x)
=1^{3}-3k×1
=1-3k … (2)
@(1) ও (2) বসাই
প্রদত্ত রাশি $=16(1-3k)-24(1-2k)+9$
=16-48k-24+48k+9
=[[1]]
মানে $x$ নেই, তাই $x$ এর যেকোনো মানের জন্য রাশিটির মান ধ্রুবক (প্রমাণিত)
'''),
]),
('লব ও হরকে একই রাশি দিয়ে গুণ',
 r'$(1-sinθ)$ থাকলে $(1+sinθ)$ দিয়ে গুণ করো, উল্টোটা থাকলে উল্টোটা; তাহলে $1-sin^{2}θ=cos^{2}θ$ হয়', [
(8, r'''
L.H.S =\frac{secA-secB}{tanA+tanB}
লব ও হরকে $(secA+secB)$ দিয়ে গুণ করি:
=\frac{(secA-secB)(secA+secB)}{(tanA+tanB)(secA+secB)}
=\frac{sec^{2}A-sec^{2}B}{(tanA+tanB)(secA+secB)}
লবে $sec^{2}θ=1+tan^{2}θ$ বসাই:
=\frac{(1+tan^{2}A)-(1+tan^{2}B)}{(tanA+tanB)(secA+secB)}
=\frac{tan^{2}A-tan^{2}B}{(tanA+tanB)(secA+secB)}
=\frac{(tanA+tanB)(tanA-tanB)}{(tanA+tanB)(secA+secB)}
=[[\frac{tanA-tanB}{secA+secB}]] = R.H.S (প্রমাণিত)
'''),
(10, r'''
L.H.S =\sqrt{\frac{1-sinθ}{1+sinθ}}
লব ও হরকে $(1-sinθ)$ দিয়ে গুণ করি:
=\sqrt{\frac{(1-sinθ)(1-sinθ)}{(1+sinθ)(1-sinθ)}}
=\sqrt{\frac{(1-sinθ)^{2}}{1-sin^{2}θ}}
=\sqrt{\frac{(1-sinθ)^{2}}{cos^{2}θ}}
=|\frac{1-sinθ}{cosθ}| ## $\sqrt{x^{2}}=|x|$
=|\frac{1}{cosθ}-\frac{sinθ}{cosθ}|
=[[|secθ-tanθ|]] = R.H.S (প্রমাণিত)
নোট: θ সূক্ষ্মকোণ হলে $secθ-tanθ>0$, তখন মডুলাস লাগে না।
'''),
(34, r'''
L.H.S =\sqrt{\frac{1+sinα}{1-sinα}}
লব ও হরকে $(1+sinα)$ দিয়ে গুণ করি:
=\sqrt{\frac{(1+sinα)^{2}}{1-sin^{2}α}}
=\sqrt{\frac{(1+sinα)^{2}}{cos^{2}α}}
=\frac{1+sinα}{cosα} ## α সূক্ষ্মকোণ, তাই $cosα>0$
R.H.S =2secα-\sqrt{\frac{1-sinα}{1+sinα}}
মূলের ভেতরে লব ও হরকে $(1-sinα)$ দিয়ে গুণ করি:
=2secα-\sqrt{\frac{(1-sinα)^{2}}{1-sin^{2}α}}
=2secα-\sqrt{\frac{(1-sinα)^{2}}{cos^{2}α}}
=\frac{2}{cosα}-\frac{1-sinα}{cosα}
=\frac{2-1+sinα}{cosα}
=\frac{1+sinα}{cosα}
∴ L.H.S = R.H.S (প্রমাণিত)
'''),
(35, r'''
@১ম রাশি = ২য় রাশি
\sqrt{\frac{1+cosα}{1-cosα}}
লব ও হরকে $(1+cosα)$ দিয়ে গুণ করি:
=\sqrt{\frac{(1+cosα)^{2}}{1-cos^{2}α}}
=\sqrt{\frac{(1+cosα)^{2}}{sin^{2}α}}
=\frac{1+cosα}{sinα} ## α সূক্ষ্মকোণ, তাই $sinα>0$
=\frac{1}{sinα}+\frac{cosα}{sinα}
=cosecα+cotα
@৩য় রাশি = ১ম রাশি
\sqrt{\frac{secα+1}{secα-1}}
লব ও হরকে $cosα$ দিয়ে গুণ করি:
=\sqrt{\frac{secα cosα+cosα}{secα cosα-cosα}}
=\sqrt{\frac{1+cosα}{1-cosα}} ## $secα cosα=1$
∴ তিনটি রাশিই সমান (প্রমাণিত)
'''),
]),
('a cos²x + b sin²x = c আকারের শর্ত',
 r'ডানপক্ষের ধ্রুবকের সাথে $sin^{2}x+cos^{2}x$ গুণ করো (এর মান $1$), তারপর $cos^{2}x$ দিয়ে ভাগ করে $tan^{2}x$ আনো', [
(36, r'''
শর্ত: $7sin^{2}α+3cos^{2}α=4$
ডানপক্ষে $4=4(sin^{2}α+cos^{2}α)$ লিখি:
7sin^{2}α+3cos^{2}α=4(sin^{2}α+cos^{2}α)
⇒7sin^{2}α+3cos^{2}α=4sin^{2}α+4cos^{2}α
⇒7sin^{2}α-4sin^{2}α=4cos^{2}α-3cos^{2}α
⇒3sin^{2}α=cos^{2}α
উভয়পক্ষকে $3cos^{2}α$ দিয়ে ভাগ করি:
\frac{sin^{2}α}{cos^{2}α}=\frac{1}{3}
⇒tan^{2}α=\frac{1}{3}
∴tanα=[[±\frac{1}{\sqrt{3}}]] (দেখানো হলো)
'''),
(17, r'''
শর্ত: $a cos^{2}x+b sin^{2}x=c$
ডানপক্ষে $c=c(cos^{2}x+sin^{2}x)$ লিখি:
a cos^{2}x+b sin^{2}x=c(cos^{2}x+sin^{2}x)
⇒a cos^{2}x+b sin^{2}x=c cos^{2}x+c sin^{2}x
⇒b sin^{2}x-c sin^{2}x=c cos^{2}x-a cos^{2}x
⇒(b-c)sin^{2}x=(c-a)cos^{2}x
উভয়পক্ষকে $(b-c)cos^{2}x$ দিয়ে ভাগ করি:
\frac{sin^{2}x}{cos^{2}x}=\frac{c-a}{b-c}
⇒tan^{2}x=\frac{c-a}{b-c}
∴tanx=[[±\sqrt{\frac{c-a}{b-c}}]] (দেখানো হলো)
'''),
]),
('দ্বিঘাত সমীকরণ বানিয়ে সমাধান',
 r'সব পদ একটিমাত্র অনুপাতে আনো, উৎপাদকে ভাঙো, তারপর অসম্ভব মান বাদ দাও ($-1≤sinθ, cosθ≤1$)', [
(38, r'''
শর্ত: $cosθ+secθ=2$
⇒cosθ+\frac{1}{cosθ}=2
উভয়পক্ষকে $cosθ$ দিয়ে গুণ করি:
cos^{2}θ+1=2cosθ
⇒cos^{2}θ-2cosθ+1=0
⇒(cosθ-1)^{2}=0
⇒cosθ=1
secθ=\frac{1}{cosθ}
=1
∴cos^{n}θ+sec^{n}θ=1^{n}+1^{n}
=[[2]]
উত্তর: **(c)**
'''),
(20, r'''
শর্ত: $cosα+secα=\frac{5}{2}$
⇒cosα+\frac{1}{cosα}=\frac{5}{2}
উভয়পক্ষকে $2cosα$ দিয়ে গুণ করি:
2cos^{2}α+2=5cosα
⇒2cos^{2}α-5cosα+2=0
⇒2cos^{2}α-4cosα-cosα+2=0
⇒2cosα(cosα-2)-1(cosα-2)=0
⇒(cosα-2)(2cosα-1)=0
∴ $cosα=2$ অথবা $cosα=\frac{1}{2}$
$-1≤cosα≤1$, তাই $cosα=2$ অসম্ভব।
∴cosα=\frac{1}{2}
secα=\frac{1}{cosα}
=2
L.H.S =cos^{n}α+sec^{n}α
=(\frac{1}{2})^{n}+2^{n}
=2^{-n}+2^{n}
=[[2^{n}+2^{-n}]] = R.H.S (প্রমাণিত)
@একই পদ্ধতি (লিখিত ৪৭): $sinα+cosecα=2$ হলে দেখাও যে, $sin^{n}α+cosec^{n}α=2$
শর্ত: $sinα+\frac{1}{sinα}=2$
উভয়পক্ষকে $sinα$ দিয়ে গুণ করি:
sin^{2}α+1=2sinα
⇒sin^{2}α-2sinα+1=0
⇒(sinα-1)^{2}=0
⇒sinα=1
cosecα=\frac{1}{sinα}
=1
L.H.S =sin^{n}α+cosec^{n}α
=1^{n}+1^{n}
=[[2]] = R.H.S (দেখানো হলো)
'''),
(12, r'''
শর্ত: $3sec^{4}θ+8=10sec^{2}θ$
⇒3sec^{4}θ-10sec^{2}θ+8=0
⇒3sec^{4}θ-6sec^{2}θ-4sec^{2}θ+8=0
⇒3sec^{2}θ(sec^{2}θ-2)-4(sec^{2}θ-2)=0
⇒(sec^{2}θ-2)(3sec^{2}θ-4)=0
∴ $sec^{2}θ=2$ অথবা $sec^{2}θ=\frac{4}{3}$
@$sec^{2}θ=2$ হলে
tan^{2}θ=sec^{2}θ-1
=2-1
=1
⇒tanθ=±1
@$sec^{2}θ=\frac{4}{3}$ হলে
tan^{2}θ=sec^{2}θ-1
=\frac{4}{3}-1
=\frac{1}{3}
⇒tanθ=±\frac{1}{\sqrt{3}}
∴ নির্ণেয় $tanθ=$ [[$±1, ±\frac{1}{\sqrt{3}}$]]
'''),
(13, r'''
শর্ত: $2sinA+15cos^{2}A=7$
$cos^{2}A=1-sin^{2}A$ বসাই:
2sinA+15(1-sin^{2}A)=7
⇒2sinA+15-15sin^{2}A=7
⇒15sin^{2}A-2sinA-8=0
⇒15sin^{2}A-12sinA+10sinA-8=0
⇒3sinA(5sinA-4)+2(5sinA-4)=0
⇒(5sinA-4)(3sinA+2)=0
∴ $sinA=\frac{4}{5}$ অথবা $sinA=-\frac{2}{3}$
$-90°<A<90°$ হলে $A$ ১ম বা ৪র্থ চতুর্ভাগে, দুটিতেই $cosA>0$।
@$sinA=\frac{4}{5}$ হলে ($A$ ১ম চতুর্ভাগে)
cos^{2}A=1-sin^{2}A
=1-\frac{16}{25}
=\frac{9}{25}
⇒cosA=\frac{3}{5} ## $cosA>0$
cotA=\frac{cosA}{sinA}
=\frac{3}{5}×\frac{5}{4}
=\frac{3}{4}
@$sinA=-\frac{2}{3}$ হলে ($A$ ৪র্থ চতুর্ভাগে)
cos^{2}A=1-sin^{2}A
=1-\frac{4}{9}
=\frac{5}{9}
⇒cosA=\frac{\sqrt{5}}{3} ## $cosA>0$
cotA=\frac{cosA}{sinA}
=\frac{\sqrt{5}}{3}×(-\frac{3}{2})
=-\frac{\sqrt{5}}{2}
∴ $cotA=$ [[$\frac{3}{4}$]] অথবা [[$-\frac{\sqrt{5}}{2}$]]
'''),
]),
('sec ± tan বা cosec ± cot দেওয়া থাকলে',
 r'$sec^{2}α-tan^{2}α=1$ বা $cosec^{2}α-cot^{2}α=1$ উৎপাদকে ভাঙো; যোগ দেওয়া থাকলে বিয়োগটা পাবে, তারপর (1) ও (2) যোগ-বিয়োগ করো', [
(14, r'''
শর্ত: $cosecα+cotα=3$ … (1)
আমরা জানি, $cosec^{2}α-cot^{2}α=1$
⇒(cosecα+cotα)(cosecα-cotα)=1
⇒3(cosecα-cotα)=1
⇒cosecα-cotα=\frac{1}{3} … (2)
(1) + (2) করি:
2cosecα=3+\frac{1}{3}
=\frac{10}{3}
⇒cosecα=\frac{5}{3}
(1) − (2) করি:
2cotα=3-\frac{1}{3}
=\frac{8}{3}
⇒cotα=\frac{4}{3}
$cosα$ কে $cotα$ ও $cosecα$ এ লিখি:
cosα=\frac{cosα}{sinα}×sinα
=\frac{cotα}{cosecα}
=\frac{4}{3}×\frac{3}{5}
=[[\frac{4}{5}]]
'''),
(15, r'''
শর্ত: $secα+tanα=x$ … (1)
আমরা জানি, $sec^{2}α-tan^{2}α=1$
⇒(secα+tanα)(secα-tanα)=1
⇒x(secα-tanα)=1
⇒secα-tanα=\frac{1}{x} … (2)
(1) + (2) করি:
2secα=x+\frac{1}{x}
=\frac{x^{2}+1}{x}
(1) − (2) করি:
2tanα=x-\frac{1}{x}
=\frac{x^{2}-1}{x}
$sinα$ কে $tanα$ ও $secα$ এ লিখি:
L.H.S =sinα
=\frac{sinα}{cosα}×cosα
=\frac{tanα}{secα}
=\frac{2tanα}{2secα}
=\frac{x^{2}-1}{x}×\frac{x}{x^{2}+1}
=[[\frac{x^{2}-1}{x^{2}+1}]] = R.H.S (দেখানো হলো)
'''),
]),
('শর্ত সাজিয়ে প্রমাণ্য রাশিতে বসানো',
 r'আগে শর্ত থেকে একটি ছোট সম্পর্ক বের করো, তারপর সেটি L.H.S এ বসাও', [
(19, r'''
শর্ত: $cosα-sinα=\sqrt{2}sinα$
⇒cosα=\sqrt{2}sinα+sinα
⇒cosα=(\sqrt{2}+1)sinα
উভয়পক্ষকে $(\sqrt{2}-1)$ দিয়ে গুণ করি:
(\sqrt{2}-1)cosα=(\sqrt{2}-1)(\sqrt{2}+1)sinα
⇒(\sqrt{2}-1)cosα=(2-1)sinα
⇒\sqrt{2}cosα-cosα=sinα
∴[[cosα+sinα=\sqrt{2}cosα]] (দেখানো হলো)
'''),
(16, r'''
শর্ত: $sin^{2}A+sin^{4}A=1$
⇒sin^{4}A=1-sin^{2}A
⇒sin^{4}A=cos^{2}A
উভয়পক্ষকে $cos^{4}A$ দিয়ে ভাগ করি:
\frac{sin^{4}A}{cos^{4}A}=\frac{cos^{2}A}{cos^{4}A}
⇒tan^{4}A=\frac{1}{cos^{2}A}
⇒tan^{4}A=sec^{2}A
⇒tan^{4}A=1+tan^{2}A
∴[[tan^{4}A-tan^{2}A=1]] (প্রমাণিত)
'''),
(24, r'''
শর্ত: $tan^{2}θ=1-e^{2}$
L.H.S =secθ+tan^{3}θ cosecθ
=secθ+tan^{2}θ×tanθ cosecθ
=secθ+tan^{2}θ×\frac{sinθ}{cosθ}×\frac{1}{sinθ}
=secθ+tan^{2}θ×\frac{1}{cosθ}
=secθ+tan^{2}θ secθ
=secθ(1+tan^{2}θ)
=secθ×sec^{2}θ
=sec^{3}θ
=(sec^{2}θ)^{\frac{3}{2}} ## $secθ>0$ ধরে
=(1+tan^{2}θ)^{\frac{3}{2}}
শর্ত থেকে $tan^{2}θ=1-e^{2}$ বসাই:
=(1+1-e^{2})^{\frac{3}{2}}
=[[(2-e^{2})^{\frac{3}{2}}]] = R.H.S (দেখানো হলো)
'''),
(25, r'''
শর্ত: $cosecA+cosecB+cosecC=0$
⇒\frac{1}{sinA}+\frac{1}{sinB}+\frac{1}{sinC}=0
উভয়পক্ষকে $sinA sinB sinC$ দিয়ে গুণ করি:
sinB sinC+sinC sinA+sinA sinB=0 … (1)
L.H.S =(sinA+sinB+sinC)^{2}
=sin^{2}A+sin^{2}B+sin^{2}C+2(sinA sinB+sinB sinC+sinC sinA)
(1) থেকে বন্ধনীর মান $0$:
=sin^{2}A+sin^{2}B+sin^{2}C+2×0
=[[Σsin^{2}A]] = R.H.S (দেখানো হলো)
@একই পদ্ধতি (লিখিত ৫৪): $cotA+cotB+cotC=0$ হলে দেখাও যে, $(Σ tanA)^{2}=Σtan^{2}A$
শর্ত: $\frac{1}{tanA}+\frac{1}{tanB}+\frac{1}{tanC}=0$
উভয়পক্ষকে $tanA tanB tanC$ দিয়ে গুণ করি:
tanB tanC+tanC tanA+tanA tanB=0 … (2)
L.H.S =(tanA+tanB+tanC)^{2}
=tan^{2}A+tan^{2}B+tan^{2}C+2(tanA tanB+tanB tanC+tanC tanA)
(2) থেকে বন্ধনীর মান $0$:
=tan^{2}A+tan^{2}B+tan^{2}C+2×0
=[[Σtan^{2}A]] = R.H.S (দেখানো হলো)
'''),
(23, r'''
২য় শর্ত: $x sinθ-y cosθ=0$
⇒x sinθ=y cosθ … (1)
১ম শর্ত: $x sin^{3}θ+y cos^{3}θ=sinθ cosθ$
⇒(x sinθ)sin^{2}θ+(y cosθ)cos^{2}θ=sinθ cosθ
(1) থেকে $y cosθ$ এর জায়গায় $x sinθ$ বসাই:
(x sinθ)sin^{2}θ+(x sinθ)cos^{2}θ=sinθ cosθ
⇒x sinθ(sin^{2}θ+cos^{2}θ)=sinθ cosθ
⇒x sinθ=sinθ cosθ
⇒x=cosθ ## $sinθ≠0$
(1) এ $x=cosθ$ বসাই:
cosθ sinθ=y cosθ
⇒y=sinθ ## $cosθ≠0$
L.H.S =x^{2}+y^{2}
=cos^{2}θ+sin^{2}θ
=[[1]] = R.H.S (দেখানো হলো)
'''),
(28, r'''
শর্ত: $tankθ=k tanθ$
$sin^{2}kθ$ কে $tan^{2}kθ$ এ লিখি:
sin^{2}kθ=\frac{sin^{2}kθ}{sin^{2}kθ+cos^{2}kθ} ## হরের মান $1$
লব ও হরকে $cos^{2}kθ$ দিয়ে ভাগ করি:
=\frac{tan^{2}kθ}{tan^{2}kθ+1}
শর্ত থেকে $tankθ=k tanθ$ বসাই:
=\frac{k^{2}tan^{2}θ}{k^{2}tan^{2}θ+1}
লব ও হরকে $cos^{2}θ$ দিয়ে গুণ করি:
=\frac{k^{2}sin^{2}θ}{k^{2}sin^{2}θ+cos^{2}θ}
=\frac{k^{2}sin^{2}θ}{k^{2}sin^{2}θ+1-sin^{2}θ}
=\frac{k^{2}sin^{2}θ}{1+(k^{2}-1)sin^{2}θ}
উভয়পক্ষকে $sin^{2}θ$ দিয়ে ভাগ করি:
∴[[\frac{sin^{2}kθ}{sin^{2}θ}=\frac{k^{2}}{1+(k^{2}-1)sin^{2}θ}]] (দেখানো হলো)
'''),
]),
('বর্গ করে যোগ বা বিয়োগ',
 r'$a cosα-b sinα$ এর জোড়া হলো $a sinα+b cosα$; দুটির বর্গ যোগ করলে $sinα cosα$ এর পদ কেটে যায়', [
(21, r'''
শর্ত: $m=tanθ+sinθ$ এবং $n=tanθ-sinθ$
L.H.S =m^{2}-n^{2}
=(tanθ+sinθ)^{2}-(tanθ-sinθ)^{2}
=4tanθ sinθ ## $(a+b)^{2}-(a-b)^{2}=4ab$
R.H.S =4\sqrt{mn}
=4\sqrt{(tanθ+sinθ)(tanθ-sinθ)}
=4\sqrt{tan^{2}θ-sin^{2}θ}
=4\sqrt{\frac{sin^{2}θ}{cos^{2}θ}-sin^{2}θ}
=4\sqrt{sin^{2}θ(\frac{1}{cos^{2}θ}-1)}
=4\sqrt{sin^{2}θ(sec^{2}θ-1)}
=4\sqrt{sin^{2}θ tan^{2}θ}
=4tanθ sinθ ## $tanθ sinθ≥0$ ধরে
∴ L.H.S = R.H.S (প্রমাণিত)
'''),
(18, r'''
শর্ত: $a cosα-b sinα=c$
ধরি, $a sinα+b cosα=p$; $p$ এর মান বের করতে হবে।
@শর্তের বর্গ
c^{2}=(a cosα-b sinα)^{2}
=a^{2}cos^{2}α-2ab sinα cosα+b^{2}sin^{2}α … (1)
@$p$ এর বর্গ
p^{2}=(a sinα+b cosα)^{2}
=a^{2}sin^{2}α+2ab sinα cosα+b^{2}cos^{2}α … (2)
@(1) + (2)
c^{2}+p^{2}=a^{2}(cos^{2}α+sin^{2}α)+b^{2}(sin^{2}α+cos^{2}α)
⇒c^{2}+p^{2}=a^{2}+b^{2}
⇒p^{2}=a^{2}+b^{2}-c^{2}
⇒p=±\sqrt{a^{2}+b^{2}-c^{2}}
∴a sinα+b cosα=[[±\sqrt{a^{2}+b^{2}-c^{2}}]] (প্রমাণিত)
@একই পদ্ধতি (লিখিত ৪০): $sinα+cosα=1$ হলে প্রমাণ কর যে, $sinα-cosα=±1$
ধরি, $sinα-cosα=q$
শর্তের বর্গ: $1=sin^{2}α+2sinα cosα+cos^{2}α$
$q$ এর বর্গ: $q^{2}=sin^{2}α-2sinα cosα+cos^{2}α$
যোগ করি:
1+q^{2}=2(sin^{2}α+cos^{2}α)
⇒1+q^{2}=2
⇒q^{2}=1
⇒q=±1
∴sinα-cosα=[[±1]] (প্রমাণিত)
'''),
(22, r'''
শর্ত: $(a^{2}-b^{2})sinθ+2ab cosθ=a^{2}+b^{2}$ … (1)
ধরি, জোড়া রাশি $p=(a^{2}-b^{2})cosθ-2ab sinθ$ … (2)
(1) ও (2) বর্গ করে যোগ করি; $sinθ cosθ$ এর পদ কেটে যায়:
(a^{2}+b^{2})^{2}+p^{2}=(a^{2}-b^{2})^{2}(sin^{2}θ+cos^{2}θ)+4a^{2}b^{2}(cos^{2}θ+sin^{2}θ)
⇒(a^{2}+b^{2})^{2}+p^{2}=(a^{2}-b^{2})^{2}+4a^{2}b^{2}
⇒(a^{2}+b^{2})^{2}+p^{2}=(a^{2}+b^{2})^{2} ## $(x-y)^{2}+4xy=(x+y)^{2}$
⇒p^{2}=0
⇒p=0
@$tanθ$ নির্ণয়
(2) এ $p=0$ বসাই:
(a^{2}-b^{2})cosθ-2ab sinθ=0
⇒2ab sinθ=(a^{2}-b^{2})cosθ … (3)
∴tanθ=[[\frac{a^{2}-b^{2}}{2ab}]]
@$cosecθ$ নির্ণয়
(3) থেকে $cosθ=\frac{2ab sinθ}{a^{2}-b^{2}}$, এটি (1) এ বসাই:
(a^{2}-b^{2})sinθ+\frac{4a^{2}b^{2}sinθ}{a^{2}-b^{2}}=a^{2}+b^{2}
উভয়পক্ষকে $(a^{2}-b^{2})$ দিয়ে গুণ করি:
\{(a^{2}-b^{2})^{2}+4a^{2}b^{2}\}sinθ=(a^{2}+b^{2})(a^{2}-b^{2})
⇒(a^{2}+b^{2})^{2}sinθ=(a^{2}+b^{2})(a^{2}-b^{2})
⇒sinθ=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}
∴cosecθ=[[\frac{a^{2}+b^{2}}{a^{2}-b^{2}}]]
'''),
]),
('সীমা বিচার, অপনয়ন ও চলক ধরে সমাধান',
 r'অপনয়নে $sinθ$ ও $cosθ$ আলাদা করে বের করে $sin^{2}θ+cos^{2}θ=1$ এ বসাও', [
(39, r'''
$n$ স্বাভাবিক সংখ্যা ধরি।
$cosθ$ ও $sinθ$ এর মান $-1$ থেকে $1$ এর মধ্যে:
⇒ $cos^{n}θ≤1$ এবং $sin^{n}θ≤1$
যোগফল $2$ হতে হলে দুটিকেই $1$ হতে হবে:
⇒ $cos^{n}θ=1$ এবং $sin^{n}θ=1$
⇒ $|cosθ|=1$ এবং $|sinθ|=1$
তাহলে $cos^{2}θ+sin^{2}θ=1+1$
কিন্তু $cos^{2}θ+sin^{2}θ$ সবসময় $1$, কখনো $2$ নয়।
∴ এমন কোনো θ নেই
উত্তর: [[**(d)** None]]
'''),
(27, r'''
a_{1}sinθ+b_{1}cosθ+c_{1}=0 … (1)
a_{2}sinθ+b_{2}cosθ+c_{2}=0 … (2)
@$sinθ$ নির্ণয় ($cosθ$ বাদ দিই)
$(1)×b_{2}-(2)×b_{1}$ করি:
(a_{1}b_{2}-a_{2}b_{1})sinθ+b_{2}c_{1}-b_{1}c_{2}=0
⇒sinθ=\frac{b_{1}c_{2}-b_{2}c_{1}}{a_{1}b_{2}-a_{2}b_{1}}
@$cosθ$ নির্ণয় ($sinθ$ বাদ দিই)
$(2)×a_{1}-(1)×a_{2}$ করি:
(a_{1}b_{2}-a_{2}b_{1})cosθ+a_{1}c_{2}-a_{2}c_{1}=0
⇒cosθ=\frac{a_{2}c_{1}-a_{1}c_{2}}{a_{1}b_{2}-a_{2}b_{1}}
@θ অপসারণ
$sin^{2}θ+cos^{2}θ=1$ এ দুটি মান বসাই:
\frac{(b_{1}c_{2}-b_{2}c_{1})^{2}}{(a_{1}b_{2}-a_{2}b_{1})^{2}}+\frac{(a_{2}c_{1}-a_{1}c_{2})^{2}}{(a_{1}b_{2}-a_{2}b_{1})^{2}}=1
উভয়পক্ষকে $(a_{1}b_{2}-a_{2}b_{1})^{2}$ দিয়ে গুণ করি:
∴[[(b_{1}c_{2}-b_{2}c_{1})^{2}+(a_{2}c_{1}-a_{1}c_{2})^{2}=(a_{1}b_{2}-a_{2}b_{1})^{2}]]
'''),
(26, r'''
ধরি, $cos^{2}x=p$ এবং $cos^{2}y=q$
তাহলে $sin^{2}x=1-p$ এবং $sin^{2}y=1-q$
শর্ত: $\frac{cos^{4}x}{cos^{2}y}+\frac{sin^{4}x}{sin^{2}y}=1$
⇒\frac{p^{2}}{q}+\frac{(1-p)^{2}}{1-q}=1
উভয়পক্ষকে $q(1-q)$ দিয়ে গুণ করি:
p^{2}(1-q)+q(1-p)^{2}=q(1-q)
⇒p^{2}-p^{2}q+q(1-2p+p^{2})=q-q^{2}
⇒p^{2}-p^{2}q+q-2pq+p^{2}q=q-q^{2}
⇒p^{2}-2pq+q^{2}=0
⇒(p-q)^{2}=0
⇒p=q
∴ $cos^{2}x=cos^{2}y$ এবং $sin^{2}x=sin^{2}y$
L.H.S =\frac{cos^{4}y}{cos^{2}x}+\frac{sin^{4}y}{sin^{2}x}
=\frac{cos^{4}y}{cos^{2}y}+\frac{sin^{4}y}{sin^{2}y}
=cos^{2}y+sin^{2}y
=[[1]] = R.H.S (প্রমাণিত)
'''),
]),
]
