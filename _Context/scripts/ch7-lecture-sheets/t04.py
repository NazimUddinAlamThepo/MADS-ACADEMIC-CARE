# -*- coding: utf-8 -*-
START = 4
TITLE = 'Lecture Sheet : যোগফল ↔ গুণফল রূপান্তর (টাইপ ৪)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-04']
OUT = 't04'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৪ : যোগফল ↔ গুণফল রূপান্তর'),
('C', '৪.১  প্রমাণ: গুণফল → যোগফল সূত্র'),
('PRF', None, 0, [
 r'যৌগিক কোণের সূত্র:  $sin(A+B)=sinA cosB+cosA sinB$,    $sin(A-B)=sinA cosB-cosA sinB$',
 r'**যোগ করে:**   $sin(A+B)+sin(A-B)=2sinA cosB$   ⇒   $[[2sinA cosB=sin(A+B)+sin(A-B)]]$',
 r'**বিয়োগ করে:**   $sin(A+B)-sin(A-B)=2cosA sinB$   ⇒   $[[2cosA sinB=sin(A+B)-sin(A-B)]]$',
 r'আবার  $cos(A+B)=cosA cosB-sinA sinB$,    $cos(A-B)=cosA cosB+sinA sinB$',
 r'**যোগ করে:**   $[[2cosA cosB=cos(A+B)+cos(A-B)]]$',
 r'**$cos(A-B)$ থেকে $cos(A+B)$ বিয়োগ করে:**   $[[2sinA sinB=cos(A-B)-cos(A+B)]]$']),
('C', '৪.২  প্রমাণ: যোগফল → গুণফল সূত্র'),
('PRF', None, 0, [
 r'৪.১ এর সূত্রে  $A+B=C$,  $A-B=D$  বসাই।   যোগ করে $2A=C+D$,  বিয়োগ করে $2B=C-D$',
 r'⇒  $A=\frac{C+D}{2}$,    $B=\frac{C-D}{2}$',
 r'$2sinA cosB=sin(A+B)+sin(A-B)$  থেকে   $[[sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}]]$',
 r'$2cosA sinB=sin(A+B)-sin(A-B)$  থেকে   $[[sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}]]$',
 r'$2cosA cosB=cos(A+B)+cos(A-B)$  থেকে   $[[cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}]]$',
 r'$2sinA sinB=cos(A-B)-cos(A+B)=cosD-cosC$  থেকে   $[[cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}]]$',
 r'যেহেতু $sin(-x)=-sinx$,  তাই  $cosC-cosD=2sin\frac{C+D}{2}sin\frac{D-C}{2}$  লেখাও চলে']),
('BOX', 0, [
 r'$2sinA cosB=sin(A+B)+sin(A-B)$                    $sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$',
 r'$2cosA sinB=sin(A+B)-sin(A-B)$                    $sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$',
 r'$2cosA cosB=cos(A+B)+cos(A-B)$                    $cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}$',
 r'$2sinA sinB=cos(A-B)-cos(A+B)$                    $cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}$']),
('NOTE', r'$cosC-cosD$ এর সূত্রে সামনে **ঋণ চিহ্ন** আছে।   sin ও cos মিশে থাকলে আগে পূরক কোণ দিয়ে একই অনুপাতে আনো:  $cos65°=sin25°$।'),
('C', '৪.৩  গুণফল → যোগফল : প্রমাণ ও মান'),
]

X(7, 'প্রমাণ কর যে, sin(45° + A) sin(45° − A) = $\\frac{1}{2}$ cos 2A', '', [
 r'$2sinX sinY=cos(X-Y)-cos(X+Y)$  সূত্রে  $X=45°+A$,  $Y=45°-A$',
 r'$X-Y=(45°+A)-(45°-A)=2A$;    $X+Y=90°$',
 r'বামপক্ষ $=\frac{1}{2}·2sin(45°+A)sin(45°-A)=\frac{1}{2}\{cos2A-cos90°\}$',
 r'$=\frac{1}{2}(cos2A-0)=[[\frac{1}{2}cos2A]]=$ ডানপক্ষ'])

X(11, 'প্রমাণ কর যে, 2 sin(θ + $\\frac{π}{4}$) sin(θ − $\\frac{π}{4}$) = sin²θ − cos²θ', '', [
 r'$2sinX sinY=cos(X-Y)-cos(X+Y)$;    $X=θ+\frac{π}{4}$,  $Y=θ-\frac{π}{4}$',
 r'$X-Y=\frac{π}{2}$;    $X+Y=2θ$',
 r'বামপক্ষ $=cos\frac{π}{2}-cos2θ=0-cos2θ=-(cos^{2}θ-sin^{2}θ)$',
 r'$=[[sin^{2}θ-cos^{2}θ]]=$ ডানপক্ষ'])

X(10, 'প্রমাণ কর যে, sec($\\frac{π}{4}$ + θ) sec($\\frac{π}{4}$ − θ) = 2 sec 2θ', '', [
 r'আগে cos দুটির গুণফল বের করি:  $2cosX cosY=cos(X+Y)+cos(X-Y)$',
 r'$2cos(\frac{π}{4}+θ)cos(\frac{π}{4}-θ)=cos\frac{π}{2}+cos2θ=0+cos2θ=cos2θ$',
 r'⇒  $cos(\frac{π}{4}+θ)cos(\frac{π}{4}-θ)=\frac{1}{2}cos2θ$',
 r'বামপক্ষ $=\frac{1}{cos(\frac{π}{4}+θ)cos(\frac{π}{4}-θ)}=\frac{1}{\frac{1}{2}cos2θ}=\frac{2}{cos2θ}=[[2sec2θ]]=$ ডানপক্ষ'])

X(8, 'প্রমাণ কর যে, $cosA sin(30°+A) sin(30°-A)=\\frac{1}{4} cos3A$।', '', [
 r'**ধাপে ধাপে দুবার গুণফল → যোগফল**',
 r'$2sin(30°+A)sin(30°-A)=cos\{(30°+A)-(30°-A)\}-cos\{(30°+A)+(30°-A)\}=cos2A-cos60°$',
 r'⇒  $sin(30°+A)sin(30°-A)=\frac{1}{2}(cos2A-\frac{1}{2})$',
 r'বামপক্ষ $=\frac{1}{2}cosA(cos2A-\frac{1}{2})=\frac{1}{4}·2cos2A cosA-\frac{1}{4}cosA$',
 r'$2cos2A cosA=cos(2A+A)+cos(2A-A)=cos3A+cosA$',
 r'⇒  বামপক্ষ $=\frac{1}{4}(cos3A+cosA)-\frac{1}{4}cosA=[[\frac{1}{4}cos3A]]=$ ডানপক্ষ'])

X(19, 'প্রমাণ কর যে, tan($\\frac{π}{6}$ + θ) tan($\\frac{π}{6}$ − θ) = $\\frac{2 cos 2θ-1}{2 cos 2θ+1}$', '', [
 r'বামপক্ষ $=\frac{sin(\frac{π}{6}+θ)sin(\frac{π}{6}-θ)}{cos(\frac{π}{6}+θ)cos(\frac{π}{6}-θ)}$;   লব ও হরকে $2$ দিয়ে গুণ করি',
 r'লব: $2sin(\frac{π}{6}+θ)sin(\frac{π}{6}-θ)=cos2θ-cos\frac{π}{3}=cos2θ-\frac{1}{2}$',
 r'হর: $2cos(\frac{π}{6}+θ)cos(\frac{π}{6}-θ)=cos\frac{π}{3}+cos2θ=cos2θ+\frac{1}{2}$',
 r'বামপক্ষ $=\frac{cos2θ-\frac{1}{2}}{cos2θ+\frac{1}{2}}$;   লব ও হরকে $2$ দিয়ে গুণ করে  $=[[\frac{2cos2θ-1}{2cos2θ+1}]]=$ ডানপক্ষ'])

X(20, 'প্রমাণ কর যে, tan $\\frac{45°+θ}{2}$ tan $\\frac{45°-θ}{2}$ = $\\frac{\\sqrt{2}cos θ-1}{\\sqrt{2}cos θ+1}$',
  "BUET'98-99; য. বো. ১২; ব. বো. ০৯, ০২; ঢা. বো. ১৬, ০৮, ০২; কু. বো. ০৮; রা. বো. ১৬, ০১", [
 r'ধরি $X=\frac{45°+θ}{2}$,  $Y=\frac{45°-θ}{2}$   ⇒   $X+Y=45°$,    $X-Y=θ$',
 r'বামপক্ষ $=\frac{sinX sinY}{cosX cosY}=\frac{2sinX sinY}{2cosX cosY}=\frac{cos(X-Y)-cos(X+Y)}{cos(X-Y)+cos(X+Y)}$',
 r'$=\frac{cosθ-cos45°}{cosθ+cos45°}=\frac{cosθ-\frac{1}{\sqrt{2}}}{cosθ+\frac{1}{\sqrt{2}}}$',
 r'লব ও হরকে $\sqrt{2}$ দিয়ে গুণ করে  $=[[\frac{\sqrt{2}cosθ-1}{\sqrt{2}cosθ+1}]]=$ ডানপক্ষ'])

X(3, 'A সূক্ষ্মকোণ হলে A এর যে মানের জন্য cos A sin(A − $\\frac{π}{6}$) এর মান বৃহত্তম হয় তা নির্ণয় কর।', '', [
 r'$2cosX sinY=sin(X+Y)-sin(X-Y)$;    $X=A$,  $Y=A-\frac{π}{6}$',
 r'$X+Y=2A-\frac{π}{6}$;    $X-Y=\frac{π}{6}$',
 r'$cosA sin(A-\frac{π}{6})=\frac{1}{2}\{sin(2A-\frac{π}{6})-sin\frac{π}{6}\}=\frac{1}{2}sin(2A-\frac{π}{6})-\frac{1}{4}$',
 r'$-\frac{1}{4}$ ধ্রুবক, তাই রাশিটি বৃহত্তম হবে যখন $sin(2A-\frac{π}{6})$ বৃহত্তম, অর্থাৎ $=1$',
 r'$2A-\frac{π}{6}=\frac{π}{2}$   ⇒   $2A=\frac{2π}{3}$   ⇒   $[[A=\frac{π}{3}]]$   (সূক্ষ্মকোণ, গ্রহণযোগ্য)',
 r'বৃহত্তম মান $=\frac{1}{2}·1-\frac{1}{4}=\frac{1}{4}$'])

D += [('C', '৪.৪  যোগফল → গুণফল : মান ও প্রমাণ')]

X(1, 'sin65° + cos65° = ?', "RU'15-16, 12-13; DU'14-15, 02-03; JU'09-10; ঢা. বো. ২২", [
 r'পূরক কোণ:  $cos65°=sin(90°-65°)=sin25°$',
 r'$sin65°+sin25°=2sin\frac{65°+25°}{2}cos\frac{65°-25°}{2}=2sin45°cos20°$',
 r'$=2·\frac{1}{\sqrt{2}}cos20°=[[\sqrt{2}cos20°]]$'])

X(25, 'প্রমাণ কর যে, (i) sin25° + cos25° = $\\sqrt{2}$ cos20°  (ii) sin27° + cos27° = $\\sqrt{2}$ cos18°  (iii) sin18° + cos18° = $\\sqrt{2}$ cos27°  (iv) cos85° + sin85° = $\\sqrt{2}$ cos40°',
  "ঢা. বো. ১৭; সি. বো. ২৫; ব. বো. ১১; KUET'06-07; কু. বো. ২২; RUET'13-14", [
 r'প্রতিটিতে cos কে পূরক কোণের sin বানিয়ে  $sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$  প্রয়োগ করি।   $2sin45°=\sqrt{2}$',
 r'(i)  $cos25°=sin65°$  ⇒  $sin65°+sin25°=2sin45°cos20°=[[\sqrt{2}cos20°]]$',
 r'(ii)  $cos27°=sin63°$  ⇒  $sin63°+sin27°=2sin45°cos\frac{63°-27°}{2}=2sin45°cos18°=[[\sqrt{2}cos18°]]$',
 r'(iii)  $cos18°=sin72°$  ⇒  $sin72°+sin18°=2sin45°cos\frac{72°-18°}{2}=2sin45°cos27°=[[\sqrt{2}cos27°]]$',
 r'(iv)  $cos85°=sin5°$  ⇒  $sin85°+sin5°=2sin45°cos\frac{85°-5°}{2}=2sin45°cos40°=[[\sqrt{2}cos40°]]$'])

X(2, '$\\frac{sin 75°+sin 15°}{sin 75°-sin 15°}$ = কত?', "JnU'10-11; DU'04-05; CU'14-15", [
 r'লব:  $sin75°+sin15°=2sin\frac{75°+15°}{2}cos\frac{75°-15°}{2}=2sin45°cos30°$',
 r'হর:  $sin75°-sin15°=2cos\frac{75°+15°}{2}sin\frac{75°-15°}{2}=2cos45°sin30°$',
 r'রাশি $=\frac{2sin45°cos30°}{2cos45°sin30°}$;    $sin45°=cos45°$  ⇒  $=\frac{cos30°}{sin30°}=\frac{\frac{\sqrt{3}}{2}}{\frac{1}{2}}=[[\sqrt{3}]]$'])

X(6, 'প্রমাণ কর যে, $\\frac{sin 75°-sin 15°}{sin 75°+sin 15°}$ = $\\frac{1}{\\sqrt{3}}$', 'মা. বো. ০৩; চ. বো. ২৩', [
 r'লব:  $sin75°-sin15°=2cos45°sin30°$;    হর:  $sin75°+sin15°=2sin45°cos30°$  (উদাহরণ ৪.১০ এর মতো)',
 r'বামপক্ষ $=\frac{2cos45°sin30°}{2sin45°cos30°}=\frac{sin30°}{cos30°}=tan30°=[[\frac{1}{\sqrt{3}}]]=$ ডানপক্ষ'])

X(13, 'প্রমাণ কর যে, $\\frac{cos 75°+cos 15°}{cos 75°-cos 15°}$ = −$\\sqrt{3}$', '', [
 r'লব:  $cos75°+cos15°=2cos\frac{75°+15°}{2}cos\frac{75°-15°}{2}=2cos45°cos30°$',
 r'হর:  $cos75°-cos15°=-2sin\frac{75°+15°}{2}sin\frac{75°-15°}{2}=-2sin45°sin30°$',
 r'বামপক্ষ $=\frac{2cos45°cos30°}{-2sin45°sin30°}=-\frac{cos30°}{sin30°}=-cot30°=[[-\sqrt{3}]]=$ ডানপক্ষ'])

D += [('C', '৪.৫  যোগফল শূন্য প্রমাণ : দুটি পদ জোড়া লাগাও, তৃতীয়টির সাথে কাটে')]

X(5, 'প্রমাণ কর যে, cos70° − cos10° + sin40° = 0', '', [
 r'$cos70°-cos10°=-2sin\frac{70°+10°}{2}sin\frac{70°-10°}{2}=-2sin40°sin30°$',
 r'$=-2sin40°·\frac{1}{2}=-sin40°$',
 r'বামপক্ষ $=-sin40°+sin40°=[[0]]=$ ডানপক্ষ'])

X(9, 'প্রমাণ কর যে, (i) cos40° + cos80° + cos160° = 0  (ii) sin50° − sin70° + sin10° = 0', '', [
 r'(i)  $cos40°+cos80°=2cos\frac{40°+80°}{2}cos\frac{80°-40°}{2}=2cos60°cos20°=2·\frac{1}{2}cos20°=cos20°$',
 r'$cos160°=cos(180°-20°)=-cos20°$    ⇒   বামপক্ষ $=cos20°-cos20°=[[0]]$',
 r'(ii)  $sin50°+sin10°=2sin\frac{50°+10°}{2}cos\frac{50°-10°}{2}=2sin30°cos20°=cos20°$',
 r'$sin70°=sin(90°-20°)=cos20°$    ⇒   বামপক্ষ $=cos20°-cos20°=[[0]]$'])

X(17, 'প্রমাণ কর যে, (i) sin A + sin(A + 120°) + sin(A − 120°) = 0  (ii) cos θ + cos(120° − θ) + cos(120° + θ) = 0  (iii) cos(120° + θ) + cos(240° + θ) + cos θ = 0', 'য. বো. ২২', [
 r'$cos120°=cos(180°-60°)=-\frac{1}{2}$',
 r'(i)  $sin(A+120°)+sin(A-120°)=2sin\frac{2A}{2}cos\frac{240°}{2}=2sinA cos120°=2sinA(-\frac{1}{2})=-sinA$',
 r'⇒  বামপক্ষ $=sinA-sinA=[[0]]$',
 r'(ii)  $cos(120°-θ)+cos(120°+θ)=2cos\frac{240°}{2}cos\frac{-2θ}{2}=2cos120°cosθ=-cosθ$',
 r'⇒  বামপক্ষ $=cosθ-cosθ=[[0]]$',
 r'(iii)  $cos(240°+θ)+cos(120°+θ)=2cos\frac{360°+2θ}{2}cos\frac{120°}{2}=2cos(180°+θ)cos60°$',
 r'$=2(-cosθ)·\frac{1}{2}=-cosθ$    ⇒   বামপক্ষ $=-cosθ+cosθ=[[0]]$'])

X(22, 'প্রমাণ কর যে, 2 cos $\\frac{π}{13}$ cos $\\frac{9π}{13}$ + cos $\\frac{3π}{13}$ + cos $\\frac{5π}{13}$ = 0', '', [
 r'**প্রথম পদ: গুণফল → যোগফল**',
 r'$2cos\frac{9π}{13}cos\frac{π}{13}=cos\frac{10π}{13}+cos\frac{8π}{13}$',
 r'$\frac{10π}{13}=π-\frac{3π}{13}$  ⇒  $cos\frac{10π}{13}=-cos\frac{3π}{13}$;     $\frac{8π}{13}=π-\frac{5π}{13}$  ⇒  $cos\frac{8π}{13}=-cos\frac{5π}{13}$',
 r'বামপক্ষ $=-cos\frac{3π}{13}-cos\frac{5π}{13}+cos\frac{3π}{13}+cos\frac{5π}{13}=[[0]]=$ ডানপক্ষ'])

D += [('C', '৪.৬  ভগ্নাংশ আকারের প্রমাণ : লব ও হরে একই উৎপাদক বের করো')]

X(12, 'প্রমাণ কর যে, $\\frac{cos (45°+A)+cos (45°-A)}{cos (45°-A)-cos (45°+A)}$ = cot A', '', [
 r'লব:  $cos(45°+A)+cos(45°-A)=2cos\frac{90°}{2}cos\frac{2A}{2}=2cos45°cosA$',
 r'হর:  $C=45°-A$,  $D=45°+A$:   $cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}=-2sin45°sin(-A)=2sin45°sinA$',
 r'বামপক্ষ $=\frac{2cos45°cosA}{2sin45°sinA}=\frac{cosA}{sinA}=[[cotA]]=$ ডানপক্ষ   ($sin45°=cos45°$)'])

X(23, 'প্রমাণ কর যে, $\\frac{cos A+cos B}{cos A-cos B}$ = cot $\\frac{1}{2}$(A + B) cot $\\frac{1}{2}$(B − A)', '', [
 r'লব:  $cosA+cosB=2cos\frac{A+B}{2}cos\frac{A-B}{2}$',
 r'হর:  $cosA-cosB=-2sin\frac{A+B}{2}sin\frac{A-B}{2}=2sin\frac{A+B}{2}sin\frac{B-A}{2}$   ($-sinx=sin(-x)$)',
 r'একইভাবে  $cos\frac{A-B}{2}=cos\frac{B-A}{2}$   (cos জোড় অপেক্ষক)',
 r'বামপক্ষ $=\frac{cos\frac{A+B}{2}}{sin\frac{A+B}{2}}·\frac{cos\frac{B-A}{2}}{sin\frac{B-A}{2}}=[[cot\frac{1}{2}(A+B)cot\frac{1}{2}(B-A)]]=$ ডানপক্ষ'])

X(14, 'প্রমাণ কর যে, $\\frac{sin α+sin 3α+sin 5α}{cos α+cos 3α+cos 5α}$ = tan 3α', '', [
 r'**কৌশল:** প্রথম ও শেষ পদ জোড়া লাগাও, তাতে মাঝের কোণ $3α$ বের হয়',
 r'লব:  $sin5α+sinα=2sin3α cos2α$   ⇒   লব $=2sin3α cos2α+sin3α=sin3α(2cos2α+1)$',
 r'হর:  $cos5α+cosα=2cos3α cos2α$   ⇒   হর $=2cos3α cos2α+cos3α=cos3α(2cos2α+1)$',
 r'বামপক্ষ $=\frac{sin3α(2cos2α+1)}{cos3α(2cos2α+1)}=[[tan3α]]=$ ডানপক্ষ'])

X(16, 'প্রমাণ কর যে, $\\frac{sin θ+sin 5θ+sin 9θ+sin 13θ}{cos θ+cos 5θ+cos 9θ+cos 13θ}$ = tan 7θ', '', [
 r'**কৌশল:** বাইরের দুটি ও ভেতরের দুটি জোড়া লাগাও, দুটিতেই গড় কোণ $7θ$',
 r'লব:  $(sin13θ+sinθ)+(sin9θ+sin5θ)=2sin7θcos6θ+2sin7θcos2θ=2sin7θ(cos6θ+cos2θ)$',
 r'হর:  $(cos13θ+cosθ)+(cos9θ+cos5θ)=2cos7θcos6θ+2cos7θcos2θ=2cos7θ(cos6θ+cos2θ)$',
 r'বামপক্ষ $=\frac{2sin7θ(cos6θ+cos2θ)}{2cos7θ(cos6θ+cos2θ)}=[[tan7θ]]=$ ডানপক্ষ'])

X(15, 'প্রমাণ কর যে, $\\frac{sin 7θ-sin 3θ-sin 5θ+sin θ}{cos 7θ+cos 3θ-cos 5θ-cos θ}$ = tan 2θ', '', [
 r'**কৌশল:** এমনভাবে জোড়া লাগাও যাতে দুই জোড়ায় একই উৎপাদক ($sinθ$) আসে',
 r'লব $=(sin7θ-sin5θ)-(sin3θ-sinθ)=2cos6θ sinθ-2cos2θ sinθ=2sinθ(cos6θ-cos2θ)$',
 r'$cos6θ-cos2θ=-2sin4θ sin2θ$    ⇒   লব $=-4sinθ sin4θ sin2θ$',
 r'হর $=(cos7θ-cos5θ)+(cos3θ-cosθ)=-2sin6θ sinθ-2sin2θ sinθ=-2sinθ(sin6θ+sin2θ)$',
 r'$sin6θ+sin2θ=2sin4θ cos2θ$    ⇒   হর $=-4sinθ sin4θ cos2θ$',
 r'বামপক্ষ $=\frac{-4sinθ sin4θ sin2θ}{-4sinθ sin4θ cos2θ}=\frac{sin2θ}{cos2θ}=[[tan2θ]]=$ ডানপক্ষ'])

X(24, 'প্রমাণ কর যে, ($\\frac{cos A+cos B}{sin A-sin B}$)ⁿ + ($\\frac{sin A+sin B}{cos A-cos B}$)ⁿ = 2 cotⁿ$\\frac{A-B}{2}$ অথবা 0, যখন n যথাক্রমে জোড় অথবা বিজোড় সংখ্যা।', '', [
 r'প্রথম ভগ্নাংশ:  $\frac{cosA+cosB}{sinA-sinB}=\frac{2cos\frac{A+B}{2}cos\frac{A-B}{2}}{2cos\frac{A+B}{2}sin\frac{A-B}{2}}=cot\frac{A-B}{2}$',
 r'দ্বিতীয় ভগ্নাংশ:  $\frac{sinA+sinB}{cosA-cosB}=\frac{2sin\frac{A+B}{2}cos\frac{A-B}{2}}{-2sin\frac{A+B}{2}sin\frac{A-B}{2}}=-cot\frac{A-B}{2}$',
 r'ধরি $k=cot\frac{A-B}{2}$    ⇒   বামপক্ষ $=k^{n}+(-k)^{n}=k^{n}+(-1)^{n}k^{n}$',
 r'$n$ জোড় ⇒ $(-1)^{n}=1$ ⇒ বামপক্ষ $=[[2cot^{n}\frac{A-B}{2}]]$;      $n$ বিজোড় ⇒ $(-1)^{n}=-1$ ⇒ বামপক্ষ $=[[0]]$'])

D += [('C', '৪.৭  একাধিকবার সূত্র প্রয়োগ ও শর্তসাপেক্ষ সমস্যা')]

X(18, 'প্রমাণ কর যে, $sin(α+β+γ)+sin(α-β-γ)+sin(α+β-γ)+sin(α-β+γ)=4 sinα cosβ cosγ$।', '', [
 r'প্রথম জোড়া:  $sin(α+β+γ)+sin(α-β-γ)=2sin\frac{2α}{2}cos\frac{2(β+γ)}{2}=2sinα cos(β+γ)$',
 r'দ্বিতীয় জোড়া:  $sin(α+β-γ)+sin(α-β+γ)=2sin\frac{2α}{2}cos\frac{2(β-γ)}{2}=2sinα cos(β-γ)$',
 r'বামপক্ষ $=2sinα\{cos(β+γ)+cos(β-γ)\}=2sinα·2cosβ cosγ=[[4sinα cosβ cosγ]]=$ ডানপক্ষ'])

X(21, 'প্রমাণ কর: $\\frac{cos 8θ+6cos 6θ+13cos 4θ+8cos 2θ}{cos 7θ+5cos 5θ+8cos 3θ}$ = 2 cos θ', '', [
 r'**কৌশল:** হরকে $2cosθ$ দিয়ে গুণ করে দেখাই যে তা লবের সমান',
 r'$2cosθ·cos7θ=cos8θ+cos6θ$',
 r'$2cosθ·5cos5θ=5(cos6θ+cos4θ)=5cos6θ+5cos4θ$',
 r'$2cosθ·8cos3θ=8(cos4θ+cos2θ)=8cos4θ+8cos2θ$',
 r'যোগ করে:  $2cosθ×$হর $=cos8θ+(1+5)cos6θ+(5+8)cos4θ+8cos2θ=cos8θ+6cos6θ+13cos4θ+8cos2θ=$ লব',
 r'⇒  বামপক্ষ $=$ লব ÷ হর $=[[2cosθ]]=$ ডানপক্ষ'])

X(4, '$sinθ+sinφ=\\sqrt{3}(cosφ-cosθ), 0<θ-φ<90°$ হলে $sin3θ+sin3φ$ এর মান নির্ণয় কর।', '', [
 r'বামপক্ষ:  $sinθ+sinφ=2sin\frac{θ+φ}{2}cos\frac{θ-φ}{2}$',
 r'ডানপক্ষ:  $cosφ-cosθ=-2sin\frac{φ+θ}{2}sin\frac{φ-θ}{2}=2sin\frac{θ+φ}{2}sin\frac{θ-φ}{2}$',
 r'⇒  $2sin\frac{θ+φ}{2}cos\frac{θ-φ}{2}=2\sqrt{3}sin\frac{θ+φ}{2}sin\frac{θ-φ}{2}$',
 r'$sin\frac{θ+φ}{2}≠0$ হলে ভাগ করে:  $tan\frac{θ-φ}{2}=\frac{1}{\sqrt{3}}$   ⇒   $\frac{θ-φ}{2}=30°$   ⇒   $θ-φ=60°$   ($0<θ-φ<90°$ শর্ত মানে)',
 r'$sin3θ+sin3φ=2sin\frac{3(θ+φ)}{2}cos\frac{3(θ-φ)}{2}=2sin\frac{3(θ+φ)}{2}cos90°=[[0]]$',
 r'($sin\frac{θ+φ}{2}=0$ হলে $\frac{θ+φ}{2}=nπ$, তখন $sin\frac{3(θ+φ)}{2}=sin3nπ=0$, তাই মান তখনও $0$)'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['অঙ্কের ধরন', 'সূত্র বা কৌশল'],
 ['দুটি অনুপাতের গুণফল', '$2sinA cosB$, $2cosA cosB$, $2sinA sinB$ এর সূত্রে যোগফল বানাও'],
 ['tan বা sec এর গুণফল', 'sin ও cos এ ভেঙে লব ও হর আলাদা করে গুণফল → যোগফল'],
 ['$sinθ+cosθ$', 'cos কে পূরক কোণের sin বানিয়ে $sinC+sinD$'],
 ['তিন পদের যোগফল $=0$', 'দুটি পদ জোড়া লাগাও, ফল তৃতীয় পদের ঋণাত্মক'],
 ['অনেক পদের ভগ্নাংশ', 'যে জোড়ায় গড় কোণ একই, সেগুলো মেলাও; সাধারণ উৎপাদক কাটো'],
 ['সমীকরণ থেকে শর্ত', 'দুই পাশ গুণফলে এনে সাধারণ উৎপাদক কাটো, কোণের সম্পর্ক বের করো']]),
]
