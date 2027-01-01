# -*- coding: utf-8 -*-
START = 10
TITLE = 'Lecture Sheet : A+B+C=π : sin ও cos সম্বলিত অভেদ (টাইপ ১০)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-10']
OUT = 't10'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ১০ : A+B+C=π : sin ও cos সম্বলিত অভেদ'),
('C', '১০.১  শর্ত থেকে পাওয়া সম্পর্ক'),
('PRF', None, 0, [
 r'$A+B+C=π$  ⇒  $A+B=π-C$   ⇒   $[[sin(A+B)=sinC]]$,      $[[cos(A+B)=-cosC]]$',
 r'অর্ধেক করে:  $\frac{A+B}{2}=\frac{π}{2}-\frac{C}{2}$   ⇒   $[[sin\frac{A+B}{2}=cos\frac{C}{2}]]$,      $[[cos\frac{A+B}{2}=sin\frac{C}{2}]]$',
 r'দ্বিগুণ করে:  $2A+2B=2π-2C$   ⇒   $sin(2A+2B)=-sin2C$,    $cos(2A+2B)=cos2C$',
 r'$A+B+C=\frac{π}{2}$ হলে:   $sin(A+B)=cosC$,    $cos(A+B)=sinC$']),
('BOX', 0, [
 r'**১.**  প্রথম দুটি পদে যোগফল → গুণফল (বা $cos^{2}$ হলে $1+cos2x$ সূত্র)',
 r'**২.**  শর্ত দিয়ে $A+B$ কে $C$ এর অনুপাতে বদলাও',
 r'**৩.**  তৃতীয় পদকে এমনভাবে লেখো যাতে একই উৎপাদক বের হয়, তারপর বন্ধনীতে আবার যোগফল → গুণফল']),
('C', '১০.২  প্রথম ঘাতের যোগফল'),
]

X(16, 'A + B + C = π হলে প্রমাণ কর যে, sin A + sin B + sin C = 4 cos $\\frac{A}{2}$ cos $\\frac{B}{2}$ cos $\\frac{C}{2}$', 'রা. বো. ০২', [
 r'$sinA+sinB=2sin\frac{A+B}{2}cos\frac{A-B}{2}=2cos\frac{C}{2}cos\frac{A-B}{2}$',
 r'$sinC=2sin\frac{C}{2}cos\frac{C}{2}=2cos\frac{C}{2}cos\frac{A+B}{2}$      ($sin\frac{C}{2}=cos\frac{A+B}{2}$)',
 r'বামপক্ষ $=2cos\frac{C}{2}\{cos\frac{A-B}{2}+cos\frac{A+B}{2}\}=2cos\frac{C}{2}·2cos\frac{A}{2}cos\frac{B}{2}$',
 r'$=[[4cos\frac{A}{2}cos\frac{B}{2}cos\frac{C}{2}]]=$ ডানপক্ষ'])

X(15, 'A + B + C = π হলে প্রমাণ কর যে, sin A + sin B − sin C = 4 sin $\\frac{A}{2}$ sin $\\frac{B}{2}$ cos $\\frac{C}{2}$', 'য. বো. ০৮', [
 r'আগের মতো:   বামপক্ষ $=2cos\frac{C}{2}cos\frac{A-B}{2}-2cos\frac{C}{2}cos\frac{A+B}{2}=2cos\frac{C}{2}\{cos\frac{A-B}{2}-cos\frac{A+B}{2}\}$',
 r'$cosD-cosC=2sin\frac{C+D}{2}sin\frac{C-D}{2}$:    বন্ধনী $=2sin\frac{A}{2}sin\frac{B}{2}$',
 r'বামপক্ষ $=[[4sin\frac{A}{2}sin\frac{B}{2}cos\frac{C}{2}]]=$ ডানপক্ষ'])

X(17, 'A + B + C = π হলে প্রমাণ কর যে, cos A + cos B + cos C = 1 + 4 sin $\\frac{A}{2}$ sin $\\frac{B}{2}$ sin $\\frac{C}{2}$', 'সি. বো. ১৯, ১৩; ঢা. বো. ১২, ০১; কু. বো. ০৬; চ. বো. ০৬; ব. বো. ১২', [
 r'$cosA+cosB=2cos\frac{A+B}{2}cos\frac{A-B}{2}=2sin\frac{C}{2}cos\frac{A-B}{2}$;      $cosC=1-2sin^{2}\frac{C}{2}$',
 r'বামপক্ষ $=1+2sin\frac{C}{2}\{cos\frac{A-B}{2}-sin\frac{C}{2}\}=1+2sin\frac{C}{2}\{cos\frac{A-B}{2}-cos\frac{A+B}{2}\}$',
 r'$=1+2sin\frac{C}{2}·2sin\frac{A}{2}sin\frac{B}{2}=[[1+4sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]=$ ডানপক্ষ'])

X(18, 'A + B + C = π হলে প্রমাণ কর যে, cos A − cos B + cos C = 4 cos $\\frac{A}{2}$ sin $\\frac{B}{2}$ cos $\\frac{C}{2}$ − 1', '', [
 r'$cosA-cosB=-2sin\frac{A+B}{2}sin\frac{A-B}{2}=-2cos\frac{C}{2}sin\frac{A-B}{2}$;      $cosC=2cos^{2}\frac{C}{2}-1$',
 r'বামপক্ষ $=2cos\frac{C}{2}\{cos\frac{C}{2}-sin\frac{A-B}{2}\}-1=2cos\frac{C}{2}\{sin\frac{A+B}{2}-sin\frac{A-B}{2}\}-1$',
 r'$sin\frac{A+B}{2}-sin\frac{A-B}{2}=2cos\frac{A}{2}sin\frac{B}{2}$   ⇒   বামপক্ষ $=[[4cos\frac{A}{2}sin\frac{B}{2}cos\frac{C}{2}-1]]$'])

X(19, 'α + β + γ = 0 হলে প্রমাণ কর যে, cos α + cos β + cos γ = 4 cos $\\frac{α}{2}$ cos $\\frac{β}{2}$ cos $\\frac{γ}{2}$ − 1', 'রা. বো. ১৯', [
 r'$\frac{α+β}{2}=-\frac{γ}{2}$  ⇒  $cos\frac{α+β}{2}=cos\frac{γ}{2}$',
 r'$cosα+cosβ=2cos\frac{γ}{2}cos\frac{α-β}{2}$;      $cosγ=2cos^{2}\frac{γ}{2}-1=2cos\frac{γ}{2}cos\frac{α+β}{2}-1$',
 r'বামপক্ষ $=2cos\frac{γ}{2}\{cos\frac{α-β}{2}+cos\frac{α+β}{2}\}-1=2cos\frac{γ}{2}·2cos\frac{α}{2}cos\frac{β}{2}-1$',
 r'$=[[4cos\frac{α}{2}cos\frac{β}{2}cos\frac{γ}{2}-1]]$'])

D += [('PRF', None, 0, [
 r'**রূপান্তরের কৌশল:**  নতুন কোণ $x, y, z$ এমনভাবে নাও যাতে $x+y+z=π$ হয়, তাহলে উপরের প্রমাণিত সূত্রগুলো সরাসরি খাটে',
 r'যেমন $x=\frac{π-A}{2}=\frac{B+C}{2}$  ⇒  $x+y+z=\frac{3π-π}{2}=π$;    তখন  $sin\frac{A}{2}=sin(\frac{π}{2}-x)=cosx$,   $cos\frac{A}{2}=sinx$'])]

X(2, '$ΔABC$ তে প্রমাণ কর যে, $cos(\\frac{A}{2})+cos(\\frac{B}{2})+cos(\\frac{C}{2})=4cos(\\frac{π-A}{4}) cos(\\frac{π-B}{4}) cos(\\frac{π-C}{4})$।', '', [
 r'ধরি $x=\frac{π-A}{2}$, $y=\frac{π-B}{2}$, $z=\frac{π-C}{2}$   ⇒   $x+y+z=π$;    $cos\frac{A}{2}=cos(\frac{π}{2}-x)=sinx$',
 r'বামপক্ষ $=sinx+siny+sinz=4cos\frac{x}{2}cos\frac{y}{2}cos\frac{z}{2}$   (উদাহরণ ১০.১)',
 r'$\frac{x}{2}=\frac{π-A}{4}$   ⇒   বামপক্ষ $=[[4cos\frac{π-A}{4}cos\frac{π-B}{4}cos\frac{π-C}{4}]]$'])

X(25, '$A+B+C=π$ হলে প্রমাণ কর যে, $sin(\\frac{A}{2})+sin(\\frac{B}{2})+sin(\\frac{C}{2})=1+4sin(\\frac{B+C}{4}) sin(\\frac{C+A}{4}) sin(\\frac{A+B}{4})$।', '', [
 r'ধরি $x=\frac{B+C}{2}$, $y=\frac{C+A}{2}$, $z=\frac{A+B}{2}$   ⇒   $x+y+z=A+B+C=π$',
 r'$\frac{A}{2}=\frac{π}{2}-x$   ⇒   $sin\frac{A}{2}=cosx$',
 r'বামপক্ষ $=cosx+cosy+cosz=1+4sin\frac{x}{2}sin\frac{y}{2}sin\frac{z}{2}$   (উদাহরণ ১০.৩)',
 r'$=[[1+4sin\frac{B+C}{4}sin\frac{C+A}{4}sin\frac{A+B}{4}]]$'])

X(22, 'A + B + C = $\\frac{π}{2}$ হলে প্রমাণ কর যে, sin A + sin B + sin C = 1 + 4 sin $\\frac{π-2A}{4}$ sin $\\frac{π-2B}{4}$ sin $\\frac{π-2C}{4}$', 'সি. বো. ২২', [
 r'ধরি $x=\frac{π}{2}-A$, $y=\frac{π}{2}-B$, $z=\frac{π}{2}-C$   ⇒   $x+y+z=\frac{3π}{2}-\frac{π}{2}=π$;    $sinA=cosx$',
 r'বামপক্ষ $=cosx+cosy+cosz=1+4sin\frac{x}{2}sin\frac{y}{2}sin\frac{z}{2}$   (উদাহরণ ১০.৩)',
 r'$\frac{x}{2}=\frac{π-2A}{4}$   ⇒   বামপক্ষ $=[[1+4sin\frac{π-2A}{4}sin\frac{π-2B}{4}sin\frac{π-2C}{4}]]$'])

D += [('C', '১০.৩  দ্বিগুণ কোণের যোগফল')]

X(20, '$A+B+C=π$ হলে প্রমাণ কর যে, $sin2A+sin2B+sin2C=4 sinA sinB sinC$।', "BUET'09-10", [
 r'$sin2A+sin2B=2sin(A+B)cos(A-B)=2sinC cos(A-B)$;      $sin2C=2sinC cosC=-2sinC cos(A+B)$',
 r'বামপক্ষ $=2sinC\{cos(A-B)-cos(A+B)\}=2sinC·2sinA sinB=[[4sinA sinB sinC]]$'])

X(4, 'A + B + C = π হলে প্রমাণ কর যে, sin 2A − sin 2B + sin 2C = 4 cos A sin B cos C', 'কু. বো. ০১; রা. বো. ২২, ০৮', [
 r'$sin2A-sin2B=2cos(A+B)sin(A-B)=-2cosC sin(A-B)$;      $sin2C=2sinC cosC=2cosC sin(A+B)$',
 r'বামপক্ষ $=2cosC\{sin(A+B)-sin(A-B)\}=2cosC·2cosA sinB=[[4cosA sinB cosC]]$'])

X(8, 'A + B + C = π হলে প্রমাণ কর যে, cos 2A − cos 2B + cos 2C = 1 − 4 sin A cos B sin C', '', [
 r'$cos2A-cos2B=-2sin(A+B)sin(A-B)=-2sinC sin(A-B)$;      $cos2C=1-2sin^{2}C=1-2sinC sin(A+B)$',
 r'বামপক্ষ $=1-2sinC\{sin(A-B)+sin(A+B)\}=1-2sinC·2sinA cosB=[[1-4sinA cosB sinC]]$'])

X(11, 'A + B + C = π হলে প্রমাণ কর যে, sin(B + C − A) + sin(C + A − B) + sin(A + B − C) = 4 sin A sin B sin C', 'য. বো. ০৬; কু. বো. ২২', [
 r'$B+C-A=π-2A$  ⇒  $sin(B+C-A)=sin2A$;   একইভাবে বাকি দুটি $sin2B$, $sin2C$',
 r'বামপক্ষ $=sin2A+sin2B+sin2C=[[4sinA sinB sinC]]$   (উদাহরণ ১০.৯)'])

X(21, 'A + B + C = π হলে প্রমাণ কর যে, $\\frac{cos A}{sin B sin C}$ + $\\frac{cos B}{sin C sin A}$ + $\\frac{cos C}{sin A sin B}$ = 2', 'ঢা. বো. ২২; চ. বো. ১১', [
 r'লসাগু $sinA sinB sinC$:   বামপক্ষ $=\frac{sinA cosA+sinB cosB+sinC cosC}{sinA sinB sinC}=\frac{\frac{1}{2}(sin2A+sin2B+sin2C)}{sinA sinB sinC}$',
 r'$=\frac{\frac{1}{2}·4sinA sinB sinC}{sinA sinB sinC}=[[2]]$'])

D += [('C', '১০.৪  বর্গের যোগফল')]

X(1, 'প্রমাণ কর যে, $cos^{2}(A-120°)+cos^{2}A+cos^{2}(A+120°)=\\frac{3}{2}$।', '', [
 r'$2cos^{2}x=1+cos2x$:   বামপক্ষ $=\frac{1}{2}\{3+cos(2A-240°)+cos2A+cos(2A+240°)\}$',
 r'$cos(2A+240°)+cos(2A-240°)=2cos2A cos240°=2cos2A(-\frac{1}{2})=-cos2A$',
 r'বামপক্ষ $=\frac{1}{2}(3-cos2A+cos2A)=[[\frac{3}{2}]]$'])

X(3, 'A + B + C = π হলে প্রমাণ কর যে, cos²A + cos²B + 2 cos A cos B cos C = sin²C', 'ব. বো. ২২, ০৭; দি. বো. ০৯; ঢা. বো. ১১, ০৭; কু. বো. ০৪; চ. বো. ১৫, ০৩', [
 r'$cos^{2}A+cos^{2}B=1+\frac{1}{2}(cos2A+cos2B)=1+cos(A+B)cos(A-B)=1-cosC cos(A-B)$',
 r'$2cosA cosB cosC=cosC\{cos(A+B)+cos(A-B)\}=-cos^{2}C+cosC cos(A-B)$',
 r'বামপক্ষ $=1-cosC cos(A-B)-cos^{2}C+cosC cos(A-B)=1-cos^{2}C=[[sin^{2}C]]$'])

X(7, 'A + B + C = π হলে প্রমাণ কর যে, cos²A + cos²B + cos²C + 2 cos A cos B cos C = 1', 'ম. বো. ২৫, ২২; রা. বো. ১৬, ১৩; কু. বো. ২৫, ১৫, ০৪; চ. বো. ২২; দি. বো. ০৯; ঢা. বো. ১৩, ০৭; য. বো. ০৭', [
 r'আগের উদাহরণ থেকে  $cos^{2}A+cos^{2}B+2cosA cosB cosC=sin^{2}C$',
 r'বামপক্ষ $=sin^{2}C+cos^{2}C=[[1]]$'])

X(5, 'A + B + C = π হলে প্রমাণ কর যে, sin²A − sin²B + sin²C = 2 sin A cos B sin C', 'কু. বো. ১৯; রা. বো. ১১, ০৫; সি. বো. ০৭; ঢা. বো. ০২; চ. বো. ১৩, ০২, ২৩', [
 r'$sin^{2}A-sin^{2}B=sin(A+B)sin(A-B)=sinC sin(A-B)$;      $sin^{2}C=sinC sin(A+B)$',
 r'বামপক্ষ $=sinC\{sin(A-B)+sin(A+B)\}=sinC·2sinA cosB=[[2sinA cosB sinC]]$'])

X(6, 'α + β = γ হলে প্রমাণ কর যে, cos²α + cos²β + cos²γ = 1 + 2 cos α cos β cos γ', 'ঢা. বো. ১৯', [
 r'$cos^{2}α+cos^{2}β=1+cos(α+β)cos(α-β)=1+cosγ cos(α-β)$;      $cos^{2}γ=cosγ cos(α+β)$',
 r'বামপক্ষ $=1+cosγ\{cos(α-β)+cos(α+β)\}=1+cosγ·2cosα cosβ=[[1+2cosα cosβ cosγ]]$'])

X(9, 'α + β + γ = 2π হলে প্রমাণ কর যে, cos²α + cos²β + cos²γ − 2 cos α cos β cos γ = 1', 'রা. বো. ১৭', [
 r'$α+β=2π-γ$  ⇒  $cos(α+β)=cosγ$',
 r'$cos^{2}α+cos^{2}β+cos^{2}γ=1+cosγ cos(α-β)+cosγ cos(α+β)=1+2cosα cosβ cosγ$',
 r'বামপক্ষ $=1+2cosα cosβ cosγ-2cosα cosβ cosγ=[[1]]$'])

X(10, 'A + B + C = π হলে প্রমাণ কর যে, cos²2A + cos²2B + cos²2C = 1 + 2 cos 2A cos 2B cos 2C', 'য. বো. ২৫', [
 r'ধরি $α=2A$, $β=2B$, $γ=2C$   ⇒   $α+β+γ=2π$',
 r'আগের উদাহরণ থেকে  $cos^{2}α+cos^{2}β+cos^{2}γ=1+2cosα cosβ cosγ$   ⇒   $[[cos^{2}2A+cos^{2}2B+cos^{2}2C=1+2cos2A cos2B cos2C]]$'])

X(12, 'A + B + C = $\\frac{π}{2}$ হলে প্রমাণ কর যে, cos²A + cos²B − cos²C = 2 cos A cos B sin C', 'সি. বো. ১৫; দি. বো. ১৪; ব. বো. ১৩; কু. বো. ১১; য. বো. ১৫, ১০; চ. বো. ০৯', [
 r'$A+B=\frac{π}{2}-C$  ⇒  $cos(A+B)=sinC$',
 r'$cos^{2}A+cos^{2}B=1+cos(A+B)cos(A-B)=1+sinC cos(A-B)$;      $-cos^{2}C=-1+sin^{2}C=-1+sinC cos(A+B)$',
 r'বামপক্ষ $=sinC\{cos(A-B)+cos(A+B)\}=sinC·2cosA cosB=[[2cosA cosB sinC]]$'])

X(13, '$A+B+C=\\frac{π}{2}$ হলে প্রমাণ কর যে, $sin^{2}A+sin^{2}B+sin^{2}C+2sinA sinB sinC=1$।', '', [
 r'$sin^{2}A+sin^{2}B=1-\frac{1}{2}(cos2A+cos2B)=1-cos(A+B)cos(A-B)=1-sinC cos(A-B)$',
 r'$sin^{2}C=sinC cos(A+B)$   ⇒   $sin^{2}A+sin^{2}B+sin^{2}C=1-sinC\{cos(A-B)-cos(A+B)\}=1-2sinA sinB sinC$',
 r'বামপক্ষ $=1-2sinA sinB sinC+2sinA sinB sinC=[[1]]$'])

X(23, 'A + B + C = π হলে প্রমাণ কর যে, sin²$\\frac{A}{2}$ + sin²$\\frac{B}{2}$ + sin²$\\frac{C}{2}$ = 1 − 2 sin $\\frac{A}{2}$ sin $\\frac{B}{2}$ sin $\\frac{C}{2}$', 'কু. বো. ২৩, ১৬, ০৯; চ. বো. ০৪', [
 r'$sin^{2}\frac{A}{2}=\frac{1}{2}(1-cosA)$   ⇒   বামপক্ষ $=\frac{1}{2}\{3-(cosA+cosB+cosC)\}$',
 r'উদাহরণ ১০.৩ থেকে:   $=\frac{1}{2}\{3-1-4sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}\}=[[1-2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]$'])

X(24, 'A + B + C = π হলে প্রমাণ কর যে, cos²$\\frac{A}{2}$ + cos²$\\frac{B}{2}$ + cos²$\\frac{C}{2}$ = 2 + 2 sin $\\frac{A}{2}$ sin $\\frac{B}{2}$ sin $\\frac{C}{2}$', 'য. বো. ২২', [
 r'$cos^{2}\frac{A}{2}=\frac{1}{2}(1+cosA)$   ⇒   বামপক্ষ $=\frac{1}{2}\{3+1+4sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}\}=[[2+2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]$'])

D += [('C', '১০.৫  শর্ত থেকে কোণ নির্ণয়')]

X(14, 'A + B + C = π এবং sin²A + sin²B + sin²C = sin A sin B + sin B sin C + sin C sin A হলে দেখাও যে, A = B = C', '', [
 r'ধরি $a=sinA$, $b=sinB$, $c=sinC$:   $a^{2}+b^{2}+c^{2}-ab-bc-ca=0$',
 r'$2$ দিয়ে গুণ:   $(a-b)^{2}+(b-c)^{2}+(c-a)^{2}=0$;   বর্গের যোগফল শূন্য ⇒ প্রতিটি শূন্য   ⇒   $sinA=sinB=sinC$',
 r'$sinA=sinB$ ⇒ $A=B$ অথবা $A+B=π$;   দ্বিতীয়টিতে $C=0$, ত্রিভুজে অসম্ভব   ⇒   $[[A=B=C]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['অঙ্কের ধরন', 'ফল ($A+B+C=π$)'],
 ['$ΣsinA$', '$4Πcos\\frac{A}{2}$'],
 ['$ΣcosA$', '$1+4Πsin\\frac{A}{2}$'],
 ['$Σsin2A$', '$4ΠsinA$'],
 ['$Σcos^{2}A$', '$1-2ΠcosA$'],
 ['অর্ধকোণ বা $\\frac{π}{2}$ শর্ত', '$x=\\frac{π-A}{2}$ বা $x=\\frac{π}{2}-A$ নিয়ে $x+y+z=π$ বানাও']]),
]
