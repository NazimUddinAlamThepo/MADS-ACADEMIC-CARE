# -*- coding: utf-8 -*-
from core import S

# ======================================================= T-06 গুণিতক কোণ 2A, 3A
S(6, 1, 'ক', r'$tanA=\frac{5}{12}$ হলে $sin2A$ এর মান নির্ণয় কর।', [
    r'সূত্র:  $sin2A=\frac{2tanA}{1+tan^{2}A}$',
    r'$=\frac{2·\frac{5}{12}}{1+\frac{25}{144}}=\frac{\frac{5}{6}}{\frac{169}{144}}=\frac{5}{6}×\frac{144}{169}=[[\frac{120}{169}]]$'])

S(6, 14, 'ক', r'$cotθ=\sqrt{2}$ হলে $cos2θ$ এর মান নির্ণয় কর।', [
    r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{cot^{2}θ-1}{cot^{2}θ+1}$  (লব-হরকে $cot^{2}θ$ দিয়ে গুণ করে)',
    r'$=\frac{2-1}{2+1}=[[\frac{1}{3}]]$'])

S(6, 15, 'ক', r'$tan3θ$ কে $tanθ$ এর মাধ্যমে প্রকাশ কর।', [
    r'$tan3θ=tan(2θ+θ)=\frac{tan2θ+tanθ}{1-tan2θ\,tanθ}$;   $tan2θ=\frac{2t}{1-t^{2}}$  ($t=tanθ$)',
    r'লব $=\frac{2t+t-t^{3}}{1-t^{2}}=\frac{3t-t^{3}}{1-t^{2}}$;    হর $=\frac{1-t^{2}-2t^{2}}{1-t^{2}}=\frac{1-3t^{2}}{1-t^{2}}$',
    r'∴  $[[tan3θ=\frac{3tanθ-tan^{3}θ}{1-3tan^{2}θ}]]$'])

S(6, 22, 'ক', r'প্রমাণ কর যে, $cos5θ=16cos^{5}θ-20cos^{3}θ+5cosθ$', [
    r'$cos5θ+cosθ=2cos3θ\,cos2θ$   ⇒   $cos5θ=2cos3θcos2θ-cosθ$   ($c=cosθ$)',
    r'$cos3θ=4c^{3}-3c$,   $cos2θ=2c^{2}-1$',
    r'$2(4c^{3}-3c)(2c^{2}-1)=2(8c^{5}-4c^{3}-6c^{3}+3c)=16c^{5}-20c^{3}+6c$',
    r'∴  $cos5θ=16c^{5}-20c^{3}+6c-c=[[16cos^{5}θ-20cos^{3}θ+5cosθ]]$'])

S(6, 35, 'ক', r'$3tanθ=1$ হলে $sin(\frac{π-4θ}{2})$ এর মান নির্ণয় কর।', [
    r'$sin(\frac{π}{2}-2θ)=cos2θ$  [সংযুক্ত কোণ];    $tanθ=\frac{1}{3}$',
    r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{1-\frac{1}{9}}{1+\frac{1}{9}}=\frac{8}{10}=[[\frac{4}{5}]]$'])

S(6, 37, 'ক', r'$cos3A$ কে $cosA$ এর মাধ্যমে প্রকাশ কর।', [
    r'$cos3A=cos(2A+A)=cos2AcosA-sin2AsinA$',
    r'$=(2cos^{2}A-1)cosA-2sin^{2}AcosA=2cos^{3}A-cosA-2(1-cos^{2}A)cosA$',
    r'$=[[4cos^{3}A-3cosA]]$'])

S(6, 44, 'ক', r'$θ=cos^{-1}\frac{1}{3}$ হলে $cos3θ$ এর মান নির্ণয় কর।', [
    r'$cosθ=\frac{1}{3}$;   $cos3θ=4cos^{3}θ-3cosθ=4·\frac{1}{27}-3·\frac{1}{3}=\frac{4}{27}-1=[[-\frac{23}{27}]]$'])

S(6, 49, 'ক', r'প্রমাণ কর যে, $cos2p=\frac{1-tan^{2}p}{1+tan^{2}p}$', [
    r'ডানপক্ষ $=\frac{1-\frac{sin^{2}p}{cos^{2}p}}{1+\frac{sin^{2}p}{cos^{2}p}}=\frac{cos^{2}p-sin^{2}p}{cos^{2}p+sin^{2}p}=\frac{cos^{2}p-sin^{2}p}{1}$',
    r'$=cos(p+p)=[[cos2p]]$ = বামপক্ষ'])

S(6, 51, 'ক', r'$tanβ=\frac{1}{3}$ হলে $sin2β$ এর মান নির্ণয় কর।', [
    r'$sin2β=\frac{2tanβ}{1+tan^{2}β}=\frac{\frac{2}{3}}{1+\frac{1}{9}}=\frac{2}{3}×\frac{9}{10}=[[\frac{3}{5}]]$'])

# ======================================================= T-07 বিশেষ কোণের গুণফল ও মান
S(7, 8, 'খ', r'$4cos^{3}A-cosθ=3cosA$ এবং $θ=60°$ হলে দেখাও যে, $tanA\,tan2A\,tan3A\,tan4A=3$', [
    r'$4cos^{3}A-3cosA=cosθ$  ⇒  $cos3A=cos60°$  ⇒  $3A=60°$  ⇒  $A=20°$',
    r'সূত্র:  $tanθ\,tan(60°-θ)\,tan(60°+θ)=tan3θ$   ($θ=20°$ বসিয়ে)',
    r'$tan20°tan40°tan80°=tan60°=\sqrt{3}$',
    r'∴  $tan20°tan40°tan60°tan80°=\sqrt{3}·\sqrt{3}=[[3]]$'])

S(7, 11, 'খ', r'ত্রিভুজের $B=30°$ হলে দেখাও যে, $16sin\frac{B}{3}sin\frac{5B}{3}sin\frac{7B}{3}=cosecB$', [
    r'$\frac{B}{3}=10°$, $\frac{5B}{3}=50°$, $\frac{7B}{3}=70°$;   সূত্র:  $sinθsin(60°-θ)sin(60°+θ)=\frac{1}{4}sin3θ$',
    r'$θ=10°$:  $sin10°sin50°sin70°=\frac{1}{4}sin30°=\frac{1}{8}$',
    r'বামপক্ষ $=16×\frac{1}{8}=2$;    ডানপক্ষ $=cosec30°=2$   ⇒   বামপক্ষ = ডানপক্ষ $=[[2]]$'])

S(7, 14, 'খ', r'চিত্রে $∠B=40°$, $∠ACB=120°$ হলে দেখাও যে, $\frac{\sqrt{3}}{4}cosecA-\frac{1}{4}secA=1$', [
    r'$A=180°-40°-120°=20°$',
    r'বামপক্ষ $=\frac{\sqrt{3}}{4sin20°}-\frac{1}{4cos20°}=\frac{\sqrt{3}cos20°-sin20°}{4sin20°cos20°}$',
    r'লব $=2(\frac{\sqrt{3}}{2}cos20°-\frac{1}{2}sin20°)=2(sin60°cos20°-cos60°sin20°)=2sin40°$',
    r'হর $=2·2sin20°cos20°=2sin40°$   ⇒   বামপক্ষ $=[[1]]$'])

S(7, 17, 'ক', r'$\frac{tan42°tan78°}{cot6°cot66°}$ এর মান নির্ণয় কর।', [
    r'রাশি $=tan6°tan42°tan66°tan78°$;   সূত্র:  $tanθtan(60°-θ)tan(60°+θ)=tan3θ$',
    r'$θ=6°$:  $tan6°tan54°tan66°=tan18°$   ⇒   $tan6°tan66°=\frac{tan18°}{tan54°}$',
    r'$θ=18°$:  $tan18°tan42°tan78°=tan54°$   ⇒   $tan42°tan78°=\frac{tan54°}{tan18°}$',
    r'∴  রাশি $=\frac{tan18°}{tan54°}·\frac{tan54°}{tan18°}=[[1]]$'])

S(7, 23, 'খ', r'$φ(x)=cosx$ এবং $x=\frac{π}{15}$ হলে $φ(2x)φ(4x)φ(8x)φ(14x)$ এর মান নির্ণয় কর।', [
    r'$\frac{π}{15}=12°$   ⇒   রাশি $=cos24°cos48°cos96°cos168°$',
    r'$cos168°=-cos12°$,   $cos96°=-cos84°$   ⇒   রাশি $=cos12°cos24°cos48°cos84°$',
    r'সূত্র:  $cosθcos(60°-θ)cos(60°+θ)=\frac{1}{4}cos3θ$:   $cos12°cos48°cos72°=\frac{1}{4}cos36°$,   $cos24°cos36°cos84°=\frac{1}{4}cos72°$',
    r'গুণ করে:  $cos12°cos24°cos48°cos84°·(cos36°cos72°)=\frac{1}{16}cos36°cos72°$',
    r'∴  রাশি $=[[\frac{1}{16}]]$'])

S(2, 26, 'গ', r'$A=\frac{π}{12}$ হলে দেখাও যে, $tanA\,tan3A\,tan5A\,tan7A\,tan11A=1$', [
    r'$A=15°$:  রাশি $=tan15°tan45°tan75°tan105°tan165°$',
    r'$tan75°=cot15°$,   $tan105°=-cot15°$,   $tan165°=-tan15°$,   $tan45°=1$',
    r'রাশি $=tan15°·1·cot15°·(-cot15°)(-tan15°)=1·1=[[1]]$'])

S(7, 29, 'খ', r'ত্রিভুজের $B=65°$, $C=75°$ হলে দেখাও যে, $sec2A-\sqrt{3}cosec2A=4$', [
    r'$A=180°-65°-75°=40°$   ⇒   $2A=80°$',
    r'বামপক্ষ $=\frac{1}{cos80°}-\frac{\sqrt{3}}{sin80°}=\frac{sin80°-\sqrt{3}cos80°}{sin80°cos80°}$',
    r'লব $=2(\frac{1}{2}sin80°-\frac{\sqrt{3}}{2}cos80°)=2sin(80°-60°)=2sin20°$',
    r'হর $=\frac{1}{2}sin160°=\frac{1}{2}sin20°$   ⇒   বামপক্ষ $=\frac{2sin20°}{\frac{1}{2}sin20°}=[[4]]$'])

S(7, 39, 'খ', r'$p=tanA\,tanB$, $q=tanC\,tanD$; $A=20°$, $B=2A$, $C=3A$, $D=4A$ হলে দেখাও যে, $pq=3$', [
    r'$pq=tan20°tan40°tan60°tan80°$',
    r'$tan20°tan(60°-20°)tan(60°+20°)=tan60°=\sqrt{3}$   ⇒   $tan20°tan40°tan80°=\sqrt{3}$',
    r'∴  $pq=\sqrt{3}·\sqrt{3}=[[3]]$'])

S(7, 44, 'গ', r'$P=cosec20°$ এবং $Q=sec20°$ হলে দেখাও যে, $P+\sqrt{3}Q=4tan50°$', [
    r'$P+\sqrt{3}Q=\frac{1}{sin20°}+\frac{\sqrt{3}}{cos20°}=\frac{cos20°+\sqrt{3}sin20°}{sin20°cos20°}$',
    r'লব $=2(sin30°cos20°+cos30°sin20°)=2sin50°$;    হর $=\frac{1}{2}sin40°=\frac{1}{2}cos50°$',
    r'∴  $P+\sqrt{3}Q=\frac{2sin50°}{\frac{1}{2}cos50°}=[[4tan50°]]$'])

S(7, 45, 'ক', r'প্রমাণ কর যে, $\frac{\sqrt{3}}{sin20°}-\frac{1}{cos20°}=4$', [
    r'বামপক্ষ $=\frac{\sqrt{3}cos20°-sin20°}{sin20°cos20°}=\frac{2(sin60°cos20°-cos60°sin20°)}{\frac{1}{2}sin40°}$',
    r'$=\frac{2sin40°}{\frac{1}{2}sin40°}=[[4]]$'])

S(7, 48, 'গ', r'চিত্রে $ΔABC$ এ $∠C=120°$, $∠A=θ$, $∠B=2θ$; $A$ বিন্দুতে সরলরেখার উপর কোণ $θ$, $α$ ও $80°$। $p=tanθ\,tan2θ\,tanα$ হলে দেখাও যে, $p=\sqrt{3}$', [
    r'$θ+2θ+120°=180°$  ⇒  $θ=20°$;    সরলকোণ:  $θ+α+80°=180°$  ⇒  $α=80°$',
    r'$p=tan20°tan40°tan80°=tan20°tan(60°-20°)tan(60°+20°)$',
    r'$=tan(3×20°)=tan60°=[[\sqrt{3}]]$'], 'q48', 6.0)

S(7, 49, 'খ', r'$A=\frac{2π}{15}$ হলে প্রমাণ কর যে, $16cosA\,cos2A\,cos4A\,cos7A=1$', [
    r'$A=24°$:  রাশি $=16cos24°cos48°cos96°cos168°$',
    r'$cos96°=-cos84°$,  $cos168°=-cos12°$  ⇒  রাশি $=16cos12°cos24°cos48°cos84°$',
    r'$cos12°cos48°cos72°=\frac{1}{4}cos36°$  এবং  $cos24°cos36°cos84°=\frac{1}{4}cos72°$  ⇒  $cos12°cos24°cos48°cos84°=\frac{1}{16}$',
    r'∴  রাশি $=16×\frac{1}{16}=[[1]]$'])

S(7, 51, 'গ', r'$∠E+∠F=65°$ এবং $∠F-∠E=25°$ হলে দেখাও যে, $tan∠E\,tan2∠E\,tan3∠E\,tan4∠E=3$', [
    r'যোগ ও বিয়োগ করে:  $2∠F=90°$  ⇒  $∠F=45°$,   $∠E=20°$',
    r'রাশি $=tan20°tan40°tan60°tan80°$;   $tan20°tan40°tan80°=tan60°=\sqrt{3}$',
    r'∴  রাশি $=\sqrt{3}·\sqrt{3}=[[3]]$'])

# ======================================================= T-08 গুণিতক কোণ শর্তসাপেক্ষ
S(8, 3, 'ক', r'$tan^{2}θ=1+2tan^{2}φ$ হলে প্রমাণ কর যে, $cos2φ=1+2cos2θ$', [
    r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{1-1-2tan^{2}φ}{1+1+2tan^{2}φ}=\frac{-2tan^{2}φ}{2(1+tan^{2}φ)}$',
    r'$=-\frac{tan^{2}φ}{sec^{2}φ}=-sin^{2}φ$',
    r'∴  $1+2cos2θ=1-2sin^{2}φ=[[cos2φ]]$'])

S(8, 16, 'ক', r'$tanθ=\frac{y}{x}$ হলে দেখাও যে, $xcos2θ+ysin2θ=x$', [
    r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{x^{2}-y^{2}}{x^{2}+y^{2}}$,    $sin2θ=\frac{2tanθ}{1+tan^{2}θ}=\frac{2xy}{x^{2}+y^{2}}$',
    r'বামপক্ষ $=\frac{x(x^{2}-y^{2})+2xy^{2}}{x^{2}+y^{2}}=\frac{x(x^{2}+y^{2})}{x^{2}+y^{2}}=[[x]]$'])

# ======================================================= T-09 উপগুণিতক কোণ
S(9, 3, 'খ', r'$a=sinx+siny$, $b=cosx+cosy$ হলে দেখাও যে, $cos^{2}\frac{x-y}{4}=±\frac{1}{4}\sqrt{a^{2}+b^{2}}+\frac{1}{2}$', [
    r'$a^{2}+b^{2}=2+2(cosxcosy+sinxsiny)=2+2cos(x-y)=4cos^{2}\frac{x-y}{2}$',
    r'⇒  $cos\frac{x-y}{2}=±\frac{1}{2}\sqrt{a^{2}+b^{2}}$',
    r'$cos^{2}\frac{θ}{2}=\frac{1+cosθ}{2}$ সূত্রে ($θ=\frac{x-y}{2}$):  $cos^{2}\frac{x-y}{4}=\frac{1}{2}+\frac{1}{2}cos\frac{x-y}{2}$',
    r'$=[[±\frac{1}{4}\sqrt{a^{2}+b^{2}}+\frac{1}{2}]]$'])

S(9, 11, 'ক', r'দেখাও যে, $sec(\frac{x}{2}+\frac{π}{4})=\frac{2}{\sqrt{2-2sinx}}$', [
    r'$cos(\frac{x}{2}+\frac{π}{4})=\frac{1}{\sqrt{2}}(cos\frac{x}{2}-sin\frac{x}{2})$',
    r'বর্গ করে:  $cos^{2}(\frac{x}{2}+\frac{π}{4})=\frac{1}{2}(1-2sin\frac{x}{2}cos\frac{x}{2})=\frac{1-sinx}{2}=\frac{2-2sinx}{4}$',
    r'⇒  $cos(\frac{x}{2}+\frac{π}{4})=\frac{\sqrt{2-2sinx}}{2}$   ⇒   $[[sec(\frac{x}{2}+\frac{π}{4})=\frac{2}{\sqrt{2-2sinx}}]]$'])

S(9, 19, 'ক', r'দেখাও যে, $2cosx=\sqrt{2+\sqrt{2+2cos4x}}$', [
    r'সূত্র:  $2+2cos2θ=4cos^{2}θ$',
    r'$2+2cos4x=4cos^{2}2x$   ⇒   $\sqrt{2+2cos4x}=2cos2x$',
    r'$2+2cos2x=4cos^{2}x$   ⇒   ডানপক্ষ $=\sqrt{4cos^{2}x}=[[2cosx]]$'])

S(9, 25, 'ক', r'প্রমাণ কর যে, $sin\frac{π}{16}=\frac{1}{2}\sqrt{2-\sqrt{2+\sqrt{2}}}$', [
    r'$2cos\frac{π}{4}=\sqrt{2}$;   $2cos\frac{π}{8}=\sqrt{2+2cos\frac{π}{4}}=\sqrt{2+\sqrt{2}}$',
    r'$1-cosθ=2sin^{2}\frac{θ}{2}$  ⇒  $2sin\frac{π}{16}=\sqrt{2-2cos\frac{π}{8}}=\sqrt{2-\sqrt{2+\sqrt{2}}}$',
    r'∴  $[[sin\frac{π}{16}=\frac{1}{2}\sqrt{2-\sqrt{2+\sqrt{2}}}]]$'])

S(9, 34, 'ক', r'$\frac{sin\frac{θ}{2}+cos\frac{θ}{2}}{\sqrt{1+sinθ}}$ এর মান নির্ণয় কর।', [
    r'$1+sinθ=sin^{2}\frac{θ}{2}+cos^{2}\frac{θ}{2}+2sin\frac{θ}{2}cos\frac{θ}{2}=(sin\frac{θ}{2}+cos\frac{θ}{2})^{2}$',
    r'⇒  $\sqrt{1+sinθ}=sin\frac{θ}{2}+cos\frac{θ}{2}$   ⇒   রাশি $=[[1]]$'])

S(9, 34, 'গ', r'$secθ=\frac{m-ncosφ}{mcosφ-n}$, $m=\frac{P+Q}{2}$, $n=\frac{P-Q}{2}$ হলে দেখাও যে, $\frac{tan\frac{θ}{2}}{\sqrt{P}}=\frac{tan\frac{φ}{2}}{\sqrt{Q}}$', [
    r'$cosθ=\frac{mcosφ-n}{m-ncosφ}$;   সূত্র:  $tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}$',
    r'$tan^{2}\frac{θ}{2}=\frac{m-ncosφ-mcosφ+n}{m-ncosφ+mcosφ-n}=\frac{(m+n)(1-cosφ)}{(m-n)(1+cosφ)}$',
    r'$m+n=P$,  $m-n=Q$   ⇒   $tan^{2}\frac{θ}{2}=\frac{P}{Q}tan^{2}\frac{φ}{2}$',
    r'⇒  $\frac{tan^{2}\frac{θ}{2}}{P}=\frac{tan^{2}\frac{φ}{2}}{Q}$   ⇒   $[[\frac{tan\frac{θ}{2}}{\sqrt{P}}=\frac{tan\frac{φ}{2}}{\sqrt{Q}}]]$'])

S(9, 35, 'খ', r'$T=secx+tanx$ হলে দেখাও যে, $T=tan(\frac{π}{4}+\frac{x}{2})$', [
    r'$T=\frac{1+sinx}{cosx}=\frac{(cos\frac{x}{2}+sin\frac{x}{2})^{2}}{cos^{2}\frac{x}{2}-sin^{2}\frac{x}{2}}=\frac{cos\frac{x}{2}+sin\frac{x}{2}}{cos\frac{x}{2}-sin\frac{x}{2}}$',
    r'লব-হরকে $cos\frac{x}{2}$ দিয়ে ভাগ:  $\frac{1+tan\frac{x}{2}}{1-tan\frac{x}{2}}=\frac{tan\frac{π}{4}+tan\frac{x}{2}}{1-tan\frac{π}{4}tan\frac{x}{2}}=[[tan(\frac{π}{4}+\frac{x}{2})]]$'])

S(9, 36, 'ক', r'দেখাও যে, $\frac{1}{\sqrt{2-\sqrt{2+2cos6x}}}=\frac{1}{2}cosec\frac{3x}{2}$', [
    r'$2+2cos6x=4cos^{2}3x$   ⇒   $\sqrt{2+2cos6x}=2cos3x$',
    r'$2-2cos3x=4sin^{2}\frac{3x}{2}$   ⇒   $\sqrt{2-2cos3x}=2sin\frac{3x}{2}$',
    r'∴  বামপক্ষ $=\frac{1}{2sin\frac{3x}{2}}=[[\frac{1}{2}cosec\frac{3x}{2}]]$'])

S(9, 38, 'ক', r'দেখাও যে, $sec\frac{5x}{2}=\frac{2}{\sqrt{2+\sqrt{2+2cos10x}}}$', [
    r'$\sqrt{2+2cos10x}=\sqrt{4cos^{2}5x}=2cos5x$;    $\sqrt{2+2cos5x}=\sqrt{4cos^{2}\frac{5x}{2}}=2cos\frac{5x}{2}$',
    r'∴  ডানপক্ষ $=\frac{2}{2cos\frac{5x}{2}}=[[sec\frac{5x}{2}]]$'])

S(9, 43, 'খ', r'$ΔABC$ এ $A=75°$, $B-C=15°$ হলে দেখাও যে, $cos\frac{C}{6}=\frac{1}{2}\sqrt{2+\sqrt{2+\sqrt{3}}}$', [
    r'$B+C=105°$, $B-C=15°$  ⇒  $C=45°$   ⇒   $\frac{C}{6}=7\frac{1}{2}°$',
    r'$2cos15°=\sqrt{2+2cos30°}=\sqrt{2+\sqrt{3}}$',
    r'$2cos7\frac{1}{2}°=\sqrt{2+2cos15°}=\sqrt{2+\sqrt{2+\sqrt{3}}}$   ⇒   $[[cos\frac{C}{6}=\frac{1}{2}\sqrt{2+\sqrt{2+\sqrt{3}}}]]$'])

S(9, 46, 'ক', r'দেখাও যে, $sec\frac{3x}{2}=\frac{2\sqrt{2}}{\sqrt{4+\sqrt{8+8cos6x}}}$', [
    r'$8+8cos6x=16cos^{2}3x$  ⇒  $\sqrt{8+8cos6x}=4cos3x$',
    r'$4+4cos3x=8cos^{2}\frac{3x}{2}$  ⇒  $\sqrt{4+4cos3x}=2\sqrt{2}cos\frac{3x}{2}$',
    r'∴  ডানপক্ষ $=\frac{2\sqrt{2}}{2\sqrt{2}cos\frac{3x}{2}}=[[sec\frac{3x}{2}]]$'])

S(9, 51, 'খ', r'$∠E+∠F=65°$, $∠F-∠E=25°$ হলে দেখাও যে, $2sin(π+\frac{F}{4})=-\sqrt{2-\sqrt{2+\sqrt{2}}}$', [
    r'$∠F=45°=\frac{π}{4}$   ⇒   $\frac{F}{4}=\frac{π}{16}$;    $sin(π+θ)=-sinθ$',
    r'বামপক্ষ $=-2sin\frac{π}{16}$;    $2sin\frac{π}{16}=\sqrt{2-2cos\frac{π}{8}}=\sqrt{2-\sqrt{2+\sqrt{2}}}$',
    r'∴  বামপক্ষ $=[[-\sqrt{2-\sqrt{2+\sqrt{2}}}]]$'])

S(9, 52, 'গ', r'$\sqrt{1+n}\,tan\frac{α}{2}=\sqrt{1-n}\,tan\frac{β}{2}$ হলে দেখাও যে, $cosβ=\frac{cosα-n}{1-ncosα}$', [
    r'$tan^{2}\frac{β}{2}=\frac{1+n}{1-n}tan^{2}\frac{α}{2}$;   ধরি $t=tan^{2}\frac{α}{2}$',
    r'$cosβ=\frac{1-tan^{2}\frac{β}{2}}{1+tan^{2}\frac{β}{2}}=\frac{(1-n)-(1+n)t}{(1-n)+(1+n)t}=\frac{(1-t)-n(1+t)}{(1+t)-n(1-t)}$',
    r'লব-হরকে $(1+t)$ দিয়ে ভাগ;   $\frac{1-t}{1+t}=cosα$   ⇒   $[[cosβ=\frac{cosα-n}{1-ncosα}]]$'])
