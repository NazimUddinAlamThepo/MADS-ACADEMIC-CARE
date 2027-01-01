# -*- coding: utf-8 -*-
START = 7
TITLE = 'Lecture Sheet : গুণিতক কোণ: বিশেষ কোণের গুণফল ও মান (টাইপ ৭)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-07']
OUT = 't07'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৭ : গুণিতক কোণ: বিশেষ কোণের গুণফল ও মান'),
('C', '৭.১  মূল অভেদ: θ, 60° − θ, 60° + θ'),
('PRF', None, 0, [
 r'**ব্যবহৃত সূত্র (টাইপ ৩):**   $sin(A+B)sin(A-B)=sin^{2}A-sin^{2}B$,      $cos(A+B)cos(A-B)=cos^{2}A-sin^{2}B$',
 r'**cos গুণফল দ্বিগুণ হলে:**   $sinx·cosx cos2x cos4x…cos2^{n-1}x$  এ বারবার $2sinA cosA=sin2A$ লাগালে',
 r'$[[cosx cos2x cos4x…cos2^{n-1}x=\frac{sin2^{n}x}{2^{n}sinx}]]$']),
]

X(12, 'প্রমাণ কর যে, (i) sin θ sin(60° − θ) sin(60° + θ) = $\\frac{1}{4}$ sin 3θ  (ii) cos θ cos(60° − θ) cos(60° + θ) = $\\frac{1}{4}$ cos 3θ  (iii) 4 cos θ cos($\\frac{2π}{3}$ + θ) cos($\\frac{4π}{3}$ + θ) = cos 3θ', "KUET'09-10", [
 r'(i)  $sin(60°+θ)sin(60°-θ)=sin^{2}60°-sin^{2}θ=\frac{3}{4}-sin^{2}θ$',
 r'বামপক্ষ $=sinθ(\frac{3}{4}-sin^{2}θ)=\frac{1}{4}(3sinθ-4sin^{3}θ)=[[\frac{1}{4}sin3θ]]$',
 r'(ii)  $cos(60°+θ)cos(60°-θ)=cos^{2}60°-sin^{2}θ=\frac{1}{4}-(1-cos^{2}θ)=cos^{2}θ-\frac{3}{4}$',
 r'বামপক্ষ $=cosθ(cos^{2}θ-\frac{3}{4})=\frac{1}{4}(4cos^{3}θ-3cosθ)=[[\frac{1}{4}cos3θ]]$',
 r'(iii)  $cos(\frac{2π}{3}+θ)=cos\{π-(\frac{π}{3}-θ)\}=-cos(\frac{π}{3}-θ)$;     $cos(\frac{4π}{3}+θ)=cos\{π+(\frac{π}{3}+θ)\}=-cos(\frac{π}{3}+θ)$',
 r'বামপক্ষ $=4cosθ cos(60°-θ)cos(60°+θ)=4·\frac{1}{4}cos3θ=[[cos3θ]]$   [(ii) থেকে]']),

X(5, 'প্রমাণ কর যে, (i) tan A tan(60° − A) tan(240° + A) = tan 3A  (ii) tan A tan(60° + A) tan(120° + A) = −tan 3A', '', [
 r'উদাহরণ ৭.১ এর (i) কে (ii) দিয়ে ভাগ করে:   $[[tanθ tan(60°-θ)tan(60°+θ)=tan3θ]]$',
 r'(i)  $tan(240°+A)=tan(180°+60°+A)=tan(60°+A)$   (tan এর পর্যায় $180°$)',
 r'বামপক্ষ $=tanA tan(60°-A)tan(60°+A)=[[tan3A]]$',
 r'(ii)  $tan(120°+A)=tan\{180°-(60°-A)\}=-tan(60°-A)$',
 r'বামপক্ষ $=-tanA tan(60°+A)tan(60°-A)=[[-tan3A]]$'])

X(10, 'প্রমাণ কর যে, tan θ + tan($\\frac{π}{3}$ + θ) + tan($\\frac{2π}{3}$ + θ) = 3 tan 3θ', "BUET'16-17", [
 r'$tan(\frac{2π}{3}+θ)=tan(\frac{2π}{3}+θ-π)=tan(θ-\frac{π}{3})$।   ধরি $t=tanθ$,  $tan\frac{π}{3}=\sqrt{3}$',
 r'$tan(\frac{π}{3}+θ)=\frac{\sqrt{3}+t}{1-\sqrt{3}t}$;      $tan(θ-\frac{π}{3})=\frac{t-\sqrt{3}}{1+\sqrt{3}t}$',
 r'যোগফল $=\frac{(\sqrt{3}+t)(1+\sqrt{3}t)+(t-\sqrt{3})(1-\sqrt{3}t)}{(1-\sqrt{3}t)(1+\sqrt{3}t)}$',
 r'লব $=(\sqrt{3}+3t+t+\sqrt{3}t^{2})+(t-\sqrt{3}t^{2}-\sqrt{3}+3t)=8t$;      হর $=1-3t^{2}$',
 r'বামপক্ষ $=t+\frac{8t}{1-3t^{2}}=\frac{t-3t^{3}+8t}{1-3t^{2}}=\frac{9t-3t^{3}}{1-3t^{2}}=3·\frac{3t-t^{3}}{1-3t^{2}}=[[3tan3θ]]$'])

X(2, '$tanθ+tan(\\frac{π}{3}+θ)+tan(\\frac{2π}{3}+θ)$ কে $tan3θ$ এর মাধ্যমে প্রকাশ কর।', "BUET'16-17", [
 r'উদাহরণ ৭.৩ এ প্রমাণিত:   রাশি $=[[3tan3θ]]$'])

D += [('C', '৭.২  বিশেষ কোণের গুণফল')]

X(13, 'প্রমাণ কর যে, (i) sin20° sin40° sin60° sin80° = $\\frac{3}{16}$  (ii) cos20° cos40° cos60° cos80° = $\\frac{1}{16}$  (iii) cos10° cos50° cos70° = $\\frac{\\sqrt{3}}{8}$', 'মা. বো. ০৪; দি. বো. ২৫', [
 r'**লক্ষ করো:**  $40°=60°-20°$,  $80°=60°+20°$;    $50°=60°-10°$,  $70°=60°+10°$',
 r'(i)  $sin20°sin40°sin80°=sin20°sin(60°-20°)sin(60°+20°)=\frac{1}{4}sin60°$',
 r'বামপক্ষ $=\frac{1}{4}sin60°·sin60°=\frac{1}{4}·\frac{3}{4}=[[\frac{3}{16}]]$',
 r'(ii)  $cos20°cos40°cos80°=\frac{1}{4}cos60°=\frac{1}{8}$   ⇒   বামপক্ষ $=\frac{1}{8}·\frac{1}{2}=[[\frac{1}{16}]]$',
 r'(iii)  $cos10°cos(60°-10°)cos(60°+10°)=\frac{1}{4}cos30°=\frac{1}{4}·\frac{\sqrt{3}}{2}=[[\frac{\sqrt{3}}{8}]]$'])

X(11, 'প্রমাণ কর যে, (i) $tan6° tan42° tan66° tan78°=1$  (ii) $tan20° tan40° tan80°=\\sqrt{3}$  (iii) tan 20° tan 40° tan 60° tan 80° = 3', "BUET'04-05; BUTEX'11-12; য. বো. ১৭; ঢা. বো. ১৭", [
 r'সূত্র:  $tanθ tan(60°-θ)tan(60°+θ)=tan3θ$',
 r'(ii)  $tan20°tan(60°-20°)tan(60°+20°)=tan60°=[[\sqrt{3}]]$',
 r'(iii)  $tan20°tan40°tan80°·tan60°=\sqrt{3}·\sqrt{3}=[[3]]$',
 r'(i)  $θ=6°$:  $tan6°tan54°tan66°=tan18°$;      $θ=18°$:  $tan18°tan42°tan78°=tan54°$',
 r'বামপক্ষ $=\frac{(tan6°tan54°tan66°)(tan18°tan42°tan78°)}{tan54°tan18°}=\frac{tan18°·tan54°}{tan54°tan18°}=[[1]]$'])

X(1, '$sin(\\frac{π}{16})·sin(\\frac{3π}{16})·sin(\\frac{5π}{16})·sin(\\frac{7π}{16})$ এর মান নির্ণয় কর।', '', [
 r'পূরক কোণ:  $sin\frac{7π}{16}=sin(\frac{π}{2}-\frac{π}{16})=cos\frac{π}{16}$;      $sin\frac{5π}{16}=cos\frac{3π}{16}$',
 r'রাশি $=(sin\frac{π}{16}cos\frac{π}{16})(sin\frac{3π}{16}cos\frac{3π}{16})=\frac{1}{2}sin\frac{π}{8}·\frac{1}{2}sin\frac{3π}{8}$',
 r'$sin\frac{3π}{8}=cos\frac{π}{8}$   ⇒   $=\frac{1}{4}sin\frac{π}{8}cos\frac{π}{8}=\frac{1}{8}sin\frac{π}{4}=\frac{1}{8}·\frac{1}{\sqrt{2}}=[[\frac{\sqrt{2}}{16}]]$'])

X(9, 'প্রমাণ কর যে, $16 cos(\\frac{2π}{15}) cos(\\frac{4π}{15}) cos(\\frac{8π}{15}) cos(\\frac{14π}{15})=1$।', "BUET'15-16, 00-01", [
 r'**কৌশল:** শেষ কোণকে দ্বিগুণের শিকলে আনা:   $cos\frac{14π}{15}=cos(π-\frac{π}{15})=-cos\frac{π}{15}$,    $cos\frac{16π}{15}=cos(π+\frac{π}{15})=-cos\frac{π}{15}$',
 r'⇒  $cos\frac{14π}{15}=cos\frac{16π}{15}$।   ধরি $x=\frac{2π}{15}$:   বামপক্ষ $=16cosx cos2x cos4x cos8x$',
 r'$cosx cos2x cos4x cos8x=\frac{sin16x}{16sinx}$   (৭.১ এর সূত্র, $n=4$)',
 r'$16x=\frac{32π}{15}=2π+\frac{2π}{15}$   ⇒   $sin16x=sin\frac{2π}{15}=sinx$',
 r'বামপক্ষ $=16·\frac{sinx}{16sinx}=[[1]]=$ ডানপক্ষ'])

D += [('C', '৭.৩  ঘন সূত্র ও বিশেষ কোণের মান')]

X(3, 'প্রমাণ কর যে, 4(sin³10° + cos³20°) = 3(sin 10° + cos 20°)', '', [
 r'$4sin^{3}A=3sinA-sin3A$,   $4cos^{3}A=3cosA+cos3A$',
 r'বামপক্ষ $=(3sin10°-sin30°)+(3cos20°+cos60°)=3(sin10°+cos20°)-\frac{1}{2}+\frac{1}{2}$',
 r'$=[[3(sin10°+cos20°)]]=$ ডানপক্ষ'])

X(6, 'প্রমাণ কর যে, $4(sin^{3}25°+cos^{3}5°)=3\\sqrt{3} sin55°$।', "CUET'13-14", [
 r'বামপক্ষ $=(3sin25°-sin75°)+(3cos5°+cos15°)$;    $sin75°=cos15°$  ⇒  কেটে যায়',
 r'$=3(sin25°+cos5°)=3(sin25°+sin85°)$     ($cos5°=sin85°$)',
 r'$=3·2sin\frac{25°+85°}{2}cos\frac{85°-25°}{2}=6sin55°cos30°=6·\frac{\sqrt{3}}{2}sin55°=[[3\sqrt{3}sin55°]]$'])

X(7, 'প্রমাণ কর যে, (i) $\\frac{1}{sin 10°}$ − $\\frac{\\sqrt{3}}{cos 10°}$ = 4  (ii) $\\frac{\\sqrt{3}}{sin 20°}$ − $\\frac{1}{cos 20°}$ = 4', 'সি. বো. ১৯; ঢা. বো. ১০, ২৩', [
 r'(i)  বামপক্ষ $=\frac{cos10°-\sqrt{3}sin10°}{sin10°cos10°}=\frac{2(\frac{1}{2}cos10°-\frac{\sqrt{3}}{2}sin10°)}{\frac{1}{2}sin20°}$',
 r'লবের বন্ধনী $=sin30°cos10°-cos30°sin10°=sin(30°-10°)=sin20°$',
 r'বামপক্ষ $=\frac{2sin20°}{\frac{1}{2}sin20°}=[[4]]$',
 r'(ii)  বামপক্ষ $=\frac{\sqrt{3}cos20°-sin20°}{sin20°cos20°}=\frac{2(sin60°cos20°-cos60°sin20°)}{\frac{1}{2}sin40°}=\frac{2sin40°}{\frac{1}{2}sin40°}=[[4]]$'])

X(4, 'প্রমাণ কর যে, $\\frac{cos (45°+A)}{cos (45°-A)}$ = sec 2A − tan 2A', 'ব. বো. ০৪', [
 r'$cos(45°+A)=\frac{1}{\sqrt{2}}(cosA-sinA)$;     $cos(45°-A)=\frac{1}{\sqrt{2}}(cosA+sinA)$',
 r'বামপক্ষ $=\frac{cosA-sinA}{cosA+sinA}$;    লব ও হরকে $(cosA-sinA)$ দিয়ে গুণ করি',
 r'$=\frac{(cosA-sinA)^{2}}{cos^{2}A-sin^{2}A}=\frac{1-2sinA cosA}{cos2A}=\frac{1-sin2A}{cos2A}$',
 r'$=\frac{1}{cos2A}-\frac{sin2A}{cos2A}=[[sec2A-tan2A]]=$ ডানপক্ষ'])

X(8, 'প্রমাণ কর যে, $cos^{4}(\\frac{π}{8})+cos^{4}(\\frac{3π}{8})+cos^{4}(\\frac{5π}{8})+cos^{4}(\\frac{7π}{8})=\\frac{3}{2}$।', '', [
 r'$cos\frac{5π}{8}=cos(π-\frac{3π}{8})=-cos\frac{3π}{8}$;     $cos\frac{7π}{8}=-cos\frac{π}{8}$;   চতুর্থ ঘাতে চিহ্ন যায়',
 r'বামপক্ষ $=2(cos^{4}\frac{π}{8}+cos^{4}\frac{3π}{8})$;     $cos\frac{3π}{8}=sin\frac{π}{8}$',
 r'$=2(cos^{4}\frac{π}{8}+sin^{4}\frac{π}{8})=2(1-\frac{1}{2}sin^{2}\frac{π}{4})$     [$sin^{4}x+cos^{4}x=1-\frac{1}{2}sin^{2}2x$]',
 r'$=2(1-\frac{1}{2}·\frac{1}{2})=2·\frac{3}{4}=[[\frac{3}{2}]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['অঙ্কের ধরন', 'সূত্র বা কৌশল'],
 ['$20°, 40°, 80°$ বা $10°, 50°, 70°$', '$θ$, $60°-θ$, $60°+θ$:  গুণফল $=\\frac{1}{4}sin3θ$, $\\frac{1}{4}cos3θ$, $tan3θ$'],
 ['দ্বিগুণ হতে থাকা cos এর গুণফল', '$\\frac{sin2^{n}x}{2^{n}sinx}$;  দরকার হলে শেষ কোণ $π±$ দিয়ে বদলাও'],
 ['$\\frac{π}{16}, \\frac{3π}{16}…$ এর sin', 'পূরক কোণে cos বানিয়ে $sinx cosx=\\frac{1}{2}sin2x$'],
 ['$sin^{3}$, $cos^{3}$ এর বিশেষ কোণ', '$4sin^{3}A=3sinA-sin3A$,  $4cos^{3}A=3cosA+cos3A$'],
 ['$\\frac{1}{sin}-\\frac{\\sqrt{3}}{cos}$ ধরন', 'লসাগু নিয়ে লবকে $2sin(30°-x)$ বা $2sin(60°-x)$ বানাও']]),
]
