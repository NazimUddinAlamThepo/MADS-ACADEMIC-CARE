# -*- coding: utf-8 -*-
# University admission (U) + main-sheet (M) problems, T-06 .. T-09
from math import *
import cmath
import random
from core import U, M, DUP
R = random.Random(12)
d = radians
sec = lambda x: 1 / cos(x); cosec = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)

# ======================================================= T-06
U(6, "BUTEX'10-11", r'প্রমাণ কর যে, $sin3A=3sinA-4sin^{3}A$', [
    r'বামপক্ষ $=sin(2A+A)=sin2AcosA+cos2AsinA$',
    r'$=2sinAcosA·cosA+(1-2sin^{2}A)sinA=2sinAcos^{2}A+sinA-2sin^{3}A$',
    r'$=2sinA(1-sin^{2}A)+sinA-2sin^{3}A=[[3sinA-4sin^{3}A]]$ = ডানপক্ষ'],
  lambda: (lambda A: sin(3 * A) - 3 * sin(A) + 4 * sin(A) ** 3)(R.uniform(-3, 3)))

U(6, "BUET'04-05", r'প্রমাণ কর যে, $cot3A=\frac{cot^{3}A-3cotA}{3cot^{2}A-1}$', [
    r'ধরি $t=tanA$:  $tan2A=\frac{2t}{1-t^{2}}$;   $tan3A=tan(2A+A)=\frac{tan2A+t}{1-t\,tan2A}=\frac{\frac{2t+t-t^{3}}{1-t^{2}}}{\frac{1-t^{2}-2t^{2}}{1-t^{2}}}=\frac{3t-t^{3}}{1-3t^{2}}$',
    r'$cot3A=\frac{1}{tan3A}=\frac{1-3tan^{2}A}{3tanA-tan^{3}A}$',
    r'লব ও হরকে $cot^{3}A$ দিয়ে গুণ করে ($tanA·cotA=1$):  $cot3A=[[\frac{cot^{3}A-3cotA}{3cot^{2}A-1}]]$'],
  lambda: (lambda A: cot(3 * A) - (cot(A) ** 3 - 3 * cot(A)) / (3 * cot(A) ** 2 - 1))(R.uniform(.1, .5)))

U(6, "BIT'97-98", r'প্রমাণ কর যে, $1+tan2A\,tanA=sec2A$', [
    r'বামপক্ষ $=1+\frac{sin2AsinA}{cos2AcosA}=\frac{cos2AcosA+sin2AsinA}{cos2AcosA}$',
    r'লব $=cos(2A-A)=cosA$   ⇒   বামপক্ষ $=\frac{cosA}{cos2AcosA}=\frac{1}{cos2A}=[[sec2A]]$ = ডানপক্ষ'],
  lambda: (lambda A: 1 + tan(2 * A) * tan(A) - sec(2 * A))(R.uniform(.1, .7)))

U(6, "RUET'13-14; RUET'11-12 (MCQ); ব. বো. ১৪", r'প্রমাণ কর যে, $sin^{3}x+sin^{3}(120°+x)+sin^{3}(240°+x)=-\frac{3}{4}sin3x$', [
    r'$sin3θ=3sinθ-4sin^{3}θ$ থেকে  $sin^{3}θ=\frac{1}{4}(3sinθ-sin3θ)$',
    r'$sin(120°+x)+sin(240°+x)=2sin(180°+x)cos60°=-sinx$  ⇒  $sinx+sin(120°+x)+sin(240°+x)=0$',
    r'$3(120°+x)=360°+3x$, $3(240°+x)=720°+3x$  ⇒  তিনটি $sin3θ$ ই $sin3x$',
    r'বামপক্ষ $=\frac{3}{4}·0-\frac{1}{4}(sin3x+sin3x+sin3x)=[[-\frac{3}{4}sin3x]]$ = ডানপক্ষ'],
  lambda: (lambda x: sin(x) ** 3 + sin(d(120) + x) ** 3 + sin(d(240) + x) ** 3 + .75 * sin(3 * x))(R.uniform(-3, 3)))

U(6, "CUET'25-26 (MCQ)", r'$sin^{2}(60°+A)+sin^{2}A+sin^{2}(60°-A)$ এর মান নির্ণয় কর।', [
    r'$sin^{2}θ=\frac{1-cos2θ}{2}$:   রাশি $=\frac{3}{2}-\frac{1}{2}\{cos(120°+2A)+cos2A+cos(120°-2A)\}$',
    r'$cos(120°+2A)+cos(120°-2A)=2cos120°cos2A=-cos2A$  ⇒  বন্ধনী $=0$',
    r'∴  রাশি $=[[\frac{3}{2}]]$'],
  lambda: (lambda A: sin(d(60) + A) ** 2 + sin(A) ** 2 + sin(d(60) - A) ** 2 - 1.5)(R.uniform(-3, 3)))

U(6, "KUET'17-18; IUT'17-18 (MCQ)", r'$cos^{2}A+cos^{2}(A+\frac{π}{3})+cos^{2}(A-\frac{π}{3})$ এর মান নির্ণয় কর।', [
    r'$cos^{2}θ=\frac{1+cos2θ}{2}$:   রাশি $=\frac{3}{2}+\frac{1}{2}\{cos2A+cos(2A+\frac{2π}{3})+cos(2A-\frac{2π}{3})\}$',
    r'$cos(2A+\frac{2π}{3})+cos(2A-\frac{2π}{3})=2cos2Acos\frac{2π}{3}=-cos2A$  ⇒  বন্ধনী $=0$',
    r'∴  রাশি $=[[\frac{3}{2}]]$'],
  lambda: (lambda A: cos(A) ** 2 + cos(A + pi / 3) ** 2 + cos(A - pi / 3) ** 2 - 1.5)(R.uniform(-3, 3)))

U(6, "BIT'98-99; দি. বো. ২৫", r'প্রমাণ কর যে, $tanθ+2tan2θ+4tan4θ+8cot8θ=cotθ$', [
    r'মূল অভেদ:  $cotx-tanx=\frac{cos^{2}x-sin^{2}x}{sinxcosx}=\frac{cos2x}{\frac{1}{2}sin2x}=2cot2x$  ⇒  $tanx=cotx-2cot2x$',
    r'$x=θ, 2θ, 4θ$ বসিয়ে:  $tanθ=cotθ-2cot2θ$,   $2tan2θ=2cot2θ-4cot4θ$,   $4tan4θ=4cot4θ-8cot8θ$',
    r'যোগ করে:  $tanθ+2tan2θ+4tan4θ=cotθ-8cot8θ$   ⇒   $[[tanθ+2tan2θ+4tan4θ+8cot8θ=cotθ]]$'],
  lambda: (lambda t: tan(t) + 2 * tan(2 * t) + 4 * tan(4 * t) + 8 * cot(8 * t) - cot(t))(R.uniform(.02, .17)))

U(6, "KUET'25-26", r'$tanθ=\frac{1}{5}$ ও $tanφ=\frac{1}{11}$ হলে $sin4θ+cos2φ$ এর মান নির্ণয় কর।', [
    r'$tan2θ=\frac{2tanθ}{1-tan^{2}θ}=\frac{\frac{2}{5}}{1-\frac{1}{25}}=\frac{2}{5}×\frac{25}{24}=\frac{5}{12}$',
    r'$sin4θ=\frac{2tan2θ}{1+tan^{2}2θ}=\frac{\frac{10}{12}}{1+\frac{25}{144}}=\frac{10}{12}×\frac{144}{169}=\frac{120}{169}$',
    r'$cos2φ=\frac{1-tan^{2}φ}{1+tan^{2}φ}=\frac{1-\frac{1}{121}}{1+\frac{1}{121}}=\frac{120}{122}=\frac{60}{61}$',
    r'∴  $sin4θ+cos2φ=\frac{120}{169}+\frac{60}{61}=\frac{7320+10140}{10309}=[[\frac{17460}{10309}]]$'],
  lambda: sin(4 * atan(.2)) + cos(2 * atan(1 / 11)) - 17460 / 10309)

U(6, "BUET'23-24", r'$xcosθ+ysinθ=xsecθ+ycosecθ=z$ হলে $sin2θ$ কে $x, y, z$ এর মাধ্যমে প্রকাশ কর।', [
    r'$xcosθ+ysinθ=xsecθ+ycosecθ$  ⇒  $x(secθ-cosθ)+y(cosecθ-sinθ)=0$',
    r'$secθ-cosθ=\frac{1-cos^{2}θ}{cosθ}=\frac{sin^{2}θ}{cosθ}$,  $cosecθ-sinθ=\frac{cos^{2}θ}{sinθ}$  ⇒  $\frac{xsin^{2}θ}{cosθ}=-\frac{ycos^{2}θ}{sinθ}$  ⇒  $\frac{x}{cos^{3}θ}=\frac{-y}{sin^{3}θ}=k$ (ধরি)',
    r'$x=kcos^{3}θ$, $y=-ksin^{3}θ$  ⇒  $z=xcosθ+ysinθ=k(cos^{4}θ-sin^{4}θ)=k(cos^{2}θ-sin^{2}θ)=kcos2θ$',
    r'$cos^{6}θ+sin^{6}θ=(cos^{2}θ+sin^{2}θ)^{3}-3sin^{2}θcos^{2}θ(cos^{2}θ+sin^{2}θ)=1-3sin^{2}θcos^{2}θ$;    $cos^{2}2θ=1-sin^{2}2θ=1-4sin^{2}θcos^{2}θ$',
    r'$z^{2}-x^{2}-y^{2}=k^{2}\{cos^{2}2θ-(cos^{6}θ+sin^{6}θ)\}=k^{2}(-sin^{2}θcos^{2}θ)$;    $2xy=-2k^{2}sin^{3}θcos^{3}θ$',
    r'$\frac{2xy}{z^{2}-x^{2}-y^{2}}=\frac{-2k^{2}sin^{3}θcos^{3}θ}{-k^{2}sin^{2}θcos^{2}θ}=2sinθcosθ$   ⇒   $[[sin2θ=\frac{2xy}{z^{2}-x^{2}-y^{2}}]]$'],
  lambda: (lambda t, k: (lambda x, y: (lambda z: abs(z - x / cos(t) - y / sin(t)) + abs(sin(2 * t) - 2 * x * y / (z * z - x * x - y * y)))(x * cos(t) + y * sin(t)))(k * cos(t) ** 3, -k * sin(t) ** 3))(R.uniform(.2, 1.3), R.uniform(1, 3)))

M(6, '2', r'$θ=\frac{67π}{6}$ হলে $tanθ+2tan2θ+4tan4θ+8cot8θ$ এর মান নির্ণয় কর।', [
    r'$cotx-tanx=2cot2x$ অভেদ থেকে (উপরের BIT’98-99 এর প্রমাণ) রাশিটি $=cotθ$',
    r'$θ=\frac{67π}{6}=11π+\frac{π}{6}$;  cot এর পর্যায় $π$  ⇒  $cotθ=cot\frac{π}{6}=[[\sqrt{3}]]$'],
  lambda: (lambda t: tan(t) + 2 * tan(2 * t) + 4 * tan(4 * t) + 8 * cot(8 * t) - sqrt(3))(67 * pi / 6))

M(6, '21', r'প্রমাণ কর যে, $\frac{sinA+sin2A}{1+cosA+cos2A}=tanA$', [
    r'লব $=sinA+2sinAcosA=sinA(1+2cosA)$',
    r'হর $=cosA+(1+cos2A)=cosA+2cos^{2}A=cosA(1+2cosA)$',
    r'বামপক্ষ $=\frac{sinA(1+2cosA)}{cosA(1+2cosA)}=[[tanA]]$ = ডানপক্ষ'],
  lambda: (lambda A: (sin(A) + sin(2 * A)) / (1 + cos(A) + cos(2 * A)) - tan(A))(R.uniform(.1, 1.3)))

M(6, '24', r'প্রমাণ কর যে, $\frac{cos^{3}θ+sin^{3}θ}{cosθ+sinθ}=1-\frac{1}{2}sin2θ$', [
    r'$a^{3}+b^{3}=(a+b)(a^{2}-ab+b^{2})$  ⇒  লব $=(cosθ+sinθ)(cos^{2}θ-sinθcosθ+sin^{2}θ)$',
    r'বামপক্ষ $=1-sinθcosθ=1-\frac{1}{2}(2sinθcosθ)=[[1-\frac{1}{2}sin2θ]]$ = ডানপক্ষ'],
  lambda: (lambda t: (cos(t) ** 3 + sin(t) ** 3) / (cos(t) + sin(t)) - 1 + .5 * sin(2 * t))(R.uniform(0, 1.5)))

M(6, '26', r'প্রমাণ কর যে, $sin^{4}x+cos^{4}x=1-\frac{1}{2}sin^{2}2x$', [
    r'বামপক্ষ $=(sin^{2}x+cos^{2}x)^{2}-2sin^{2}xcos^{2}x=1-\frac{1}{2}(2sinxcosx)^{2}=[[1-\frac{1}{2}sin^{2}2x]]$ = ডানপক্ষ'],
  lambda: (lambda x: sin(x) ** 4 + cos(x) ** 4 - 1 + .5 * sin(2 * x) ** 2)(R.uniform(-3, 3)))

# ======================================================= T-07
U(7, "BUET'16-17", r'প্রমাণ কর যে, $tanθ+tan(\frac{π}{3}+θ)+tan(\frac{2π}{3}+θ)=3tan3θ$', [
    r'$tan(\frac{2π}{3}+θ)=tan\{π-(\frac{π}{3}-θ)\}=-tan(\frac{π}{3}-θ)$;   ধরি $t=tanθ$, $tan\frac{π}{3}=\sqrt{3}$',
    r'$tan(\frac{π}{3}+θ)-tan(\frac{π}{3}-θ)=\frac{\sqrt{3}+t}{1-\sqrt{3}t}-\frac{\sqrt{3}-t}{1+\sqrt{3}t}=\frac{(\sqrt{3}+t)(1+\sqrt{3}t)-(\sqrt{3}-t)(1-\sqrt{3}t)}{1-3t^{2}}$',
    r'লব $=(\sqrt{3}+4t+\sqrt{3}t^{2})-(\sqrt{3}-4t+\sqrt{3}t^{2})=8t$   ⇒   $=\frac{8t}{1-3t^{2}}$',
    r'বামপক্ষ $=t+\frac{8t}{1-3t^{2}}=\frac{t-3t^{3}+8t}{1-3t^{2}}=\frac{3(3t-t^{3})}{1-3t^{2}}=[[3tan3θ]]$ = ডানপক্ষ'],
  lambda: (lambda t: tan(t) + tan(pi / 3 + t) + tan(2 * pi / 3 + t) - 3 * tan(3 * t))(R.uniform(.05, .4)))

U(7, "CUET'13-14", r'প্রমাণ কর যে, $4(sin^{3}25°+cos^{3}5°)=3\sqrt{3}sin55°$', [
    r'$4sin^{3}x=3sinx-sin3x$,   $4cos^{3}x=3cosx+cos3x$',
    r'বামপক্ষ $=3sin25°-sin75°+3cos5°+cos15°$;   $sin75°=sin(90°-15°)=cos15°$ ⇒ মাঝের দুই পদ কাটে',
    r'$=3(sin25°+cos5°)=3(sin25°+sin85°)=3·2sin55°cos30°=6sin55°·\frac{\sqrt{3}}{2}=[[3\sqrt{3}sin55°]]$ = ডানপক্ষ'],
  lambda: 4 * (sin(d(25)) ** 3 + cos(d(5)) ** 3) - 3 * sqrt(3) * sin(d(55)))

U(7, "KUET'09-10", r'প্রমাণ কর যে, $sinθ\,sin(60°-θ)\,sin(60°+θ)=\frac{1}{4}sin3θ$', [
    r'$sin(60°+θ)sin(60°-θ)=sin^{2}60°-sin^{2}θ=\frac{3}{4}-sin^{2}θ$  ($sin(A+B)sin(A-B)=sin^{2}A-sin^{2}B$)',
    r'বামপক্ষ $=sinθ(\frac{3}{4}-sin^{2}θ)=\frac{1}{4}(3sinθ-4sin^{3}θ)=[[\frac{1}{4}sin3θ]]$ = ডানপক্ষ'],
  lambda: (lambda t: sin(t) * sin(d(60) - t) * sin(d(60) + t) - sin(3 * t) / 4)(R.uniform(-3, 3)))

U(7, "BUTEX'16-17 (MCQ)", r'$\frac{1}{sin10°}-\frac{\sqrt{3}}{cos10°}$ এর মান নির্ণয় কর।', [
    r'রাশি $=\frac{cos10°-\sqrt{3}sin10°}{sin10°cos10°}=\frac{2(\frac{1}{2}cos10°-\frac{\sqrt{3}}{2}sin10°)}{\frac{1}{2}sin20°}$',
    r'$\frac{1}{2}cos10°-\frac{\sqrt{3}}{2}sin10°=sin30°cos10°-cos30°sin10°=sin(30°-10°)=sin20°$',
    r'∴  রাশি $=\frac{4sin20°}{sin20°}=[[4]]$'],
  lambda: 1 / sin(d(10)) - sqrt(3) / cos(d(10)) - 4)

DUP(7, "BUET'15-16, 00-01  ($16cos\\frac{2π}{15}cos\\frac{4π}{15}cos\\frac{8π}{15}cos\\frac{14π}{15}=1$)", (49, 1))
DUP(7, "BUET'04-05; BUTEX'11-12  ($tan6°tan42°tan66°tan78°=1$)", (17, 0))
DUP(7, "BUET'04-05; BUTEX'11-12  ($tan20°tan40°tan80°=\\sqrt{3}$)", (39, 1))

M(7, '1', r'$sin\frac{π}{16}\,sin\frac{3π}{16}\,sin\frac{5π}{16}\,sin\frac{7π}{16}$ এর মান নির্ণয় কর।', [
    r'$sin\frac{7π}{16}=sin(\frac{π}{2}-\frac{π}{16})=cos\frac{π}{16}$;     $sin\frac{5π}{16}=cos\frac{3π}{16}$',
    r'রাশি $=(sin\frac{π}{16}cos\frac{π}{16})(sin\frac{3π}{16}cos\frac{3π}{16})=\frac{1}{4}sin\frac{π}{8}sin\frac{3π}{8}$',
    r'$sin\frac{3π}{8}=cos\frac{π}{8}$  ⇒  $=\frac{1}{4}sin\frac{π}{8}cos\frac{π}{8}=\frac{1}{8}sin\frac{π}{4}=\frac{1}{8}·\frac{1}{\sqrt{2}}=[[\frac{\sqrt{2}}{16}]]$'],
  lambda: sin(pi / 16) * sin(3 * pi / 16) * sin(5 * pi / 16) * sin(7 * pi / 16) - sqrt(2) / 16)

M(7, '3', r'প্রমাণ কর যে, $4(sin^{3}10°+cos^{3}20°)=3(sin10°+cos20°)$', [
    r'$4sin^{3}10°=3sin10°-sin30°$,   $4cos^{3}20°=3cos20°+cos60°$',
    r'বামপক্ষ $=3sin10°+3cos20°-sin30°+cos60°=3(sin10°+cos20°)-\frac{1}{2}+\frac{1}{2}=[[3(sin10°+cos20°)]]$'],
  lambda: 4 * (sin(d(10)) ** 3 + cos(d(20)) ** 3) - 3 * (sin(d(10)) + cos(d(20))))

M(7, '13(iii)', r'প্রমাণ কর যে, $cos10°cos50°cos70°=\frac{\sqrt{3}}{8}$', [
    r'$cos(60°-θ)cos(60°+θ)=cos^{2}60°-sin^{2}θ=\frac{1}{4}-(1-cos^{2}θ)=cos^{2}θ-\frac{3}{4}$',
    r'$cosθcos(60°-θ)cos(60°+θ)=cos^{3}θ-\frac{3}{4}cosθ=\frac{1}{4}(4cos^{3}θ-3cosθ)=\frac{1}{4}cos3θ$',
    r'$θ=10°$:  $cos50°=cos(60°-10°)$, $cos70°=cos(60°+10°)$   ⇒   বামপক্ষ $=\frac{1}{4}cos30°=[[\frac{\sqrt{3}}{8}]]$'],
  lambda: cos(d(10)) * cos(d(50)) * cos(d(70)) - sqrt(3) / 8)

M(7, '13(i)', r'প্রমাণ কর যে, $sin20°sin40°sin60°sin80°=\frac{3}{16}$', [
    r'$sinθsin(60°-θ)sin(60°+θ)=\frac{1}{4}sin3θ$ (উপরের KUET’09-10);  $θ=20°$: $sin40°=sin(60°-20°)$, $sin80°=sin(60°+20°)$',
    r'$sin20°sin40°sin80°=\frac{1}{4}sin60°$   ⇒   বামপক্ষ $=\frac{1}{4}sin^{2}60°=\frac{1}{4}·\frac{3}{4}=[[\frac{3}{16}]]$'],
  lambda: sin(d(20)) * sin(d(40)) * sin(d(60)) * sin(d(80)) - 3 / 16)

# ======================================================= T-08
U(8, "BIT'01-02", r'$tanθ=\frac{1}{2}$ হলে প্রমাণ কর যে, $10sin2θ-6tan2θ+5cos2θ=3$', [
    r'$sin2θ=\frac{2tanθ}{1+tan^{2}θ}=\frac{1}{\frac{5}{4}}=\frac{4}{5}$;   $cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}=\frac{\frac{3}{4}}{\frac{5}{4}}=\frac{3}{5}$;   $tan2θ=\frac{2tanθ}{1-tan^{2}θ}=\frac{1}{\frac{3}{4}}=\frac{4}{3}$',
    r'বামপক্ষ $=10·\frac{4}{5}-6·\frac{4}{3}+5·\frac{3}{5}=8-8+3=[[3]]$ = ডানপক্ষ'],
  lambda: (lambda t: 10 * sin(2 * t) - 6 * tan(2 * t) + 5 * cos(2 * t) - 3)(atan(.5)))

U(8, "BUET'11-12 (MCQ)", r'$cotθ=2$ হলে $10sin2θ-6tan2θ$ এর মান নির্ণয় কর।', [
    r'$tanθ=\frac{1}{2}$:   $sin2θ=\frac{2·\frac{1}{2}}{1+\frac{1}{4}}=\frac{4}{5}$,   $tan2θ=\frac{2·\frac{1}{2}}{1-\frac{1}{4}}=\frac{4}{3}$',
    r'রাশি $=10·\frac{4}{5}-6·\frac{4}{3}=8-8=[[0]]$'],
  lambda: (lambda t: 10 * sin(2 * t) - 6 * tan(2 * t))(atan(.5)))

U(8, "BUET'13-14 (MCQ)", r'$cos2θ=\frac{24}{25}$ হলে $tanθ$ এর মান নির্ণয় কর।', [
    r'ধরি $t=tanθ$:  $\frac{1-t^{2}}{1+t^{2}}=\frac{24}{25}$  ⇒  $25-25t^{2}=24+24t^{2}$  ⇒  $49t^{2}=1$',
    r'∴  $[[tanθ=±\frac{1}{7}]]$'],
  lambda: cos(2 * atan(1 / 7)) - 24 / 25)

U(8, "IUT'19-20 (MCQ)", r'$tanx=\frac{b}{a}$ হলে $(a^{2}+b^{2})sin2x$ এর মান নির্ণয় কর।', [
    r'$sin2x=\frac{2tanx}{1+tan^{2}x}=\frac{\frac{2b}{a}}{\frac{a^{2}+b^{2}}{a^{2}}}=\frac{2ab}{a^{2}+b^{2}}$',
    r'∴  $(a^{2}+b^{2})sin2x=[[2ab]]$'],
  lambda: (lambda a, b: (a * a + b * b) * sin(2 * atan(b / a)) - 2 * a * b)(R.uniform(1, 3), R.uniform(1, 3)))

U(8, "BIT'96-97", r'$tanθ=\frac{a}{b}$ হলে প্রমাণ কর যে, $sin4θ=\frac{4ab(b^{2}-a^{2})}{(b^{2}+a^{2})^{2}}$', [
    r'$sin2θ=\frac{2tanθ}{1+tan^{2}θ}=\frac{\frac{2a}{b}}{\frac{b^{2}+a^{2}}{b^{2}}}=\frac{2ab}{a^{2}+b^{2}}$;    $cos2θ=\frac{1-\frac{a^{2}}{b^{2}}}{1+\frac{a^{2}}{b^{2}}}=\frac{b^{2}-a^{2}}{b^{2}+a^{2}}$',
    r'$sin4θ=2sin2θcos2θ=2·\frac{2ab}{a^{2}+b^{2}}·\frac{b^{2}-a^{2}}{b^{2}+a^{2}}=[[\frac{4ab(b^{2}-a^{2})}{(b^{2}+a^{2})^{2}}]]$'],
  lambda: (lambda a, b: sin(4 * atan(a / b)) - 4 * a * b * (b * b - a * a) / (b * b + a * a) ** 2)(R.uniform(1, 3), R.uniform(1, 3)))

U(8, "BUET'24-25 (MCQ)", r'$tanA=\frac{p}{q}$ হলে $p\,cos2A+q\,sin2A$ এর মান নির্ণয় কর।', [
    r'$cos2A=\frac{1-\frac{p^{2}}{q^{2}}}{1+\frac{p^{2}}{q^{2}}}=\frac{q^{2}-p^{2}}{q^{2}+p^{2}}$;    $sin2A=\frac{\frac{2p}{q}}{\frac{q^{2}+p^{2}}{q^{2}}}=\frac{2pq}{q^{2}+p^{2}}$',
    r'রাশি $=\frac{p(q^{2}-p^{2})+q·2pq}{q^{2}+p^{2}}=[[\frac{3pq^{2}-p^{3}}{q^{2}+p^{2}}]]$'],
  lambda: (lambda p, q: (lambda A: p * cos(2 * A) + q * sin(2 * A) - (3 * p * q * q - p ** 3) / (q * q + p * p))(atan(p / q)))(R.uniform(1, 3), R.uniform(1, 3)))

U(8, "RUET'12-13; সি. বো. ২২", r'$cosθ=\frac{1}{2}(x+\frac{1}{x})$ হলে প্রমাণ কর যে, $cos4θ=\frac{1}{2}(x^{4}+\frac{1}{x^{4}})$', [
    r'$cos2θ=2cos^{2}θ-1=2·\frac{1}{4}(x+\frac{1}{x})^{2}-1=\frac{1}{2}(x^{2}+2+\frac{1}{x^{2}})-1=\frac{1}{2}(x^{2}+\frac{1}{x^{2}})$',
    r'$cos4θ=2cos^{2}2θ-1=2·\frac{1}{4}(x^{2}+\frac{1}{x^{2}})^{2}-1=\frac{1}{2}(x^{4}+2+\frac{1}{x^{4}})-1=[[\frac{1}{2}(x^{4}+\frac{1}{x^{4}})]]$'],
  lambda: (lambda t: (lambda x: abs(cos(4 * t) - ((x ** 4 + x ** -4) / 2).real))(cmath.exp(1j * t)))(R.uniform(-3, 3)))

U(8, "BUET'01-02; CUET'09-10; IUT'20-21", r'$α$ ও $β$ ধনাত্মক সূক্ষ্মকোণ এবং $cos2α=\frac{3cos2β-1}{3-cos2β}$ হলে দেখাও যে, $tanα=\sqrt{2}tanβ$', [
    r'$tan^{2}α=\frac{1-cos2α}{1+cos2α}$  (কারণ $1-cos2α=2sin^{2}α$, $1+cos2α=2cos^{2}α$)',
    r'$1-cos2α=\frac{3-cos2β-3cos2β+1}{3-cos2β}=\frac{4(1-cos2β)}{3-cos2β}$;     $1+cos2α=\frac{3-cos2β+3cos2β-1}{3-cos2β}=\frac{2(1+cos2β)}{3-cos2β}$',
    r'$tan^{2}α=\frac{4(1-cos2β)}{2(1+cos2β)}=2tan^{2}β$   ⇒   $tanα=±\sqrt{2}tanβ$;  সূক্ষ্মকোণ বলে  $[[tanα=\sqrt{2}tanβ]]$'],
  lambda: (lambda b: (lambda a: tan(a) - sqrt(2) * tan(b))(acos((3 * cos(2 * b) - 1) / (3 - cos(2 * b))) / 2))(R.uniform(.1, 1.4)))

U(8, "BUTEX'08-09", r'$tanθ\,tanφ=\sqrt{\frac{a-b}{a+b}}$ হলে প্রমাণ কর যে, $(a-bcos2θ)(a-bcos2φ)=a^{2}-b^{2}$', [
    r'ধরি $T=tan^{2}θ$, $F=tan^{2}φ$;  শর্ত:  $TF=\frac{a-b}{a+b}$',
    r'$a-bcos2θ=a-b·\frac{1-T}{1+T}=\frac{(a-b)+(a+b)T}{1+T}$;   একইভাবে  $a-bcos2φ=\frac{(a-b)+(a+b)F}{1+F}$',
    r'লবের গুণফল $=(a-b)^{2}+(a^{2}-b^{2})(T+F)+(a+b)^{2}TF=(a-b)^{2}+(a^{2}-b^{2})+(a^{2}-b^{2})(T+F)$',
    r'$(a-b)^{2}+(a^{2}-b^{2})=(a-b)·2a$   ⇒   লবের গুণফল $=(a^{2}-b^{2})\{\frac{2a}{a+b}+T+F\}$',
    r'হরের গুণফল $=1+T+F+TF=1+\frac{a-b}{a+b}+T+F=\frac{2a}{a+b}+T+F$',
    r'∴  $(a-bcos2θ)(a-bcos2φ)=[[a^{2}-b^{2}]]$  (প্রমাণিত)'],
  lambda: (lambda a, b, t: (lambda f: (a - b * cos(2 * t)) * (a - b * cos(2 * f)) - a * a + b * b)(atan(sqrt((a - b) / (a + b)) / tan(t))))(R.uniform(3, 5), R.uniform(.5, 2), R.uniform(.2, 1.3)))

DUP(8, "BUET'19-20; KUET'11-12, 09-10  ($cos(α+β)=\\frac{b^{2}-a^{2}}{b^{2}+a^{2}}$)", (50, 1))

M(8, '1', r'$tanθ=\frac{1}{7}$ এবং $tanφ=\frac{1}{3}$ হলে দেখাও যে, $cos2θ=sin4φ$', [
    r'$cos2θ=\frac{1-\frac{1}{49}}{1+\frac{1}{49}}=\frac{48}{50}=\frac{24}{25}$',
    r'$tan2φ=\frac{\frac{2}{3}}{1-\frac{1}{9}}=\frac{3}{4}$;    $sin4φ=\frac{2tan2φ}{1+tan^{2}2φ}=\frac{\frac{3}{2}}{\frac{25}{16}}=\frac{24}{25}$',
    r'∴  $[[cos2θ=sin4φ=\frac{24}{25}]]$'],
  lambda: cos(2 * atan(1 / 7)) - sin(4 * atan(1 / 3)))

M(8, '5', r'$tanα=2tanβ$ হলে প্রমাণ কর যে, $tan(α+β)=\frac{3sin2α}{1+3cos2α}$', [
    r'ধরি $t=tanα$ ⇒ $tanβ=\frac{t}{2}$;   বামপক্ষ $=\frac{t+\frac{t}{2}}{1-\frac{t^{2}}{2}}=\frac{3t}{2-t^{2}}$',
    r'ডানপক্ষ:  $sin2α=\frac{2t}{1+t^{2}}$, $cos2α=\frac{1-t^{2}}{1+t^{2}}$  ⇒  $\frac{\frac{6t}{1+t^{2}}}{\frac{1+t^{2}+3-3t^{2}}{1+t^{2}}}=\frac{6t}{4-2t^{2}}=\frac{3t}{2-t^{2}}$',
    r'∴  বামপক্ষ = ডানপক্ষ $=[[\frac{3t}{2-t^{2}}]]$'],
  lambda: (lambda a: tan(a + atan(tan(a) / 2)) - 3 * sin(2 * a) / (1 + 3 * cos(2 * a)))(R.uniform(.1, 1.2)))

M(8, '7', r'$cosα+cosβ+cosγ=0$ হলে প্রমাণ কর যে, $cos3α+cos3β+cos3γ=12cosαcosβcosγ$', [
    r'$p+q+r=0$ ⇒ $p+q=-r$ ⇒ $(p+q)^{3}=-r^{3}$ ⇒ $p^{3}+q^{3}+3pq(p+q)=-r^{3}$ ⇒ $p^{3}+q^{3}+r^{3}=3pqr$',
    r'বামপক্ষ $=\sum(4cos^{3}α-3cosα)=4\sum cos^{3}α-3·0$',
    r'$p=cosα$, $q=cosβ$, $r=cosγ$ ⇒ $\sum cos^{3}α=3cosαcosβcosγ$  ⇒  বামপক্ষ $=[[12cosαcosβcosγ]]$'],
  lambda: (lambda a, b: (lambda c: cos(3 * a) + cos(3 * b) + cos(3 * c) - 12 * cos(a) * cos(b) * cos(c))(acos(-(cos(a) + cos(b)))))(R.uniform(1, 2), R.uniform(1, 2)))

# ======================================================= T-09
U(9, "RU'15-16 (MCQ)", r'$\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}$ এর মান নির্ণয় কর।', [
    r'$2+2cos2x=4cos^{2}x$ ⇒ $\sqrt{2+2cos2x}=2cosx$ (সূক্ষ্মকোণে)',
    r'$\sqrt{2}=2cos\frac{π}{4}$  ⇒  $\sqrt{2+\sqrt{2}}=\sqrt{2+2cos\frac{π}{4}}=2cos\frac{π}{8}$',
    r'$\sqrt{2+\sqrt{2+\sqrt{2}}}=\sqrt{2+2cos\frac{π}{8}}=2cos\frac{π}{16}$   ⇒   $\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}=[[2cos\frac{π}{32}]]$'],
  lambda: sqrt(2 + sqrt(2 + sqrt(2 + sqrt(2)))) - 2 * cos(pi / 32))

U(9, "RUET'14-15 (MCQ)", r'$0°<θ<180°$ হলে $\sqrt{2+\sqrt{2+…+\sqrt{2(1+cosθ)}}}$ ($n$ সংখ্যক $2$) এর মান নির্ণয় কর।', [
    r'সবচেয়ে ভিতরের অংশ:  $\sqrt{2(1+cosθ)}=\sqrt{4cos^{2}\frac{θ}{2}}=2cos\frac{θ}{2}$  ($\frac{θ}{2}$ সূক্ষ্মকোণ) — এখানে ১টি $2$',
    r'পরের ধাপ:  $\sqrt{2+2cos\frac{θ}{2}}=2cos\frac{θ}{4}$ — ২টি $2$;   প্রতিটি নতুন $2$ কোণকে অর্ধেক করে',
    r'∴  $n$ সংখ্যক $2$ থাকলে মান  $[[2cos\frac{θ}{2^{n}}]]$'],
  lambda: (lambda t, n: (lambda f: f(n) - 2 * cos(t / 2 ** n))(lambda n: (lambda g: g(g, n))(lambda g, k: sqrt(2 * (1 + cos(t))) if k == 1 else sqrt(2 + g(g, k - 1)))))(R.uniform(.1, 3), R.randint(1, 6)))

U(9, "MIST'22-23; BUET'22-23 (MCQ)", r'$sinα+sinβ=a$ এবং $cosα+cosβ=b$ হলে প্রমাণ কর যে, $tan\frac{α-β}{2}=±\sqrt{\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}}$', [
    r'বর্গ করে যোগ:  $a^{2}+b^{2}=2+2cos(α-β)=2·2cos^{2}\frac{α-β}{2}$  ⇒  $cos^{2}\frac{α-β}{2}=\frac{a^{2}+b^{2}}{4}$',
    r'$tan^{2}\frac{α-β}{2}=sec^{2}\frac{α-β}{2}-1=\frac{4}{a^{2}+b^{2}}-1=\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}$',
    r'∴  $[[tan\frac{α-β}{2}=±\sqrt{\frac{4-a^{2}-b^{2}}{a^{2}+b^{2}}}]]$   (BUET’22-23: $tan^{2}\frac{a-b}{2}=\frac{4}{x^{2}+y^{2}}-1$)'],
  lambda: (lambda x, y: (lambda a, b: tan((x - y) / 2) ** 2 - (4 - a * a - b * b) / (a * a + b * b))(sin(x) + sin(y), cos(x) + cos(y)))(R.uniform(-3, 3), R.uniform(-3, 3)))

U(9, "BUET'25-26", r'$f(x)=sinx$;  $mf(\frac{π}{2}±p)+nf(π-p)=mf(\frac{π}{2}±q)+nf(2π+q)$ হলে $cos(p+q)$ এর মান নির্ণয় কর।', [
    r'$sin(\frac{π}{2}±p)=cosp$,  $sin(π-p)=sinp$,  $sin(\frac{π}{2}±q)=cosq$,  $sin(2π+q)=sinq$',
    r'⇒  $mcosp+nsinp=mcosq+nsinq$  ⇒  $m(cosp-cosq)=n(sinq-sinp)$',
    r'$-2msin\frac{p+q}{2}sin\frac{p-q}{2}=-2ncos\frac{p+q}{2}sin\frac{p-q}{2}$;  $p\ne q$ ধরে কেটে:  $tan\frac{p+q}{2}=\frac{n}{m}$',
    r'$cos(p+q)=\frac{1-tan^{2}\frac{p+q}{2}}{1+tan^{2}\frac{p+q}{2}}=\frac{1-\frac{n^{2}}{m^{2}}}{1+\frac{n^{2}}{m^{2}}}=[[\frac{m^{2}-n^{2}}{m^{2}+n^{2}}]]$'],
  lambda: (lambda m, n, p: (lambda q: abs(m * sin(pi / 2 + p) + n * sin(pi - p) - m * sin(pi / 2 + q) - n * sin(2 * pi + q)) + abs(cos(p + q) - (m * m - n * n) / (m * m + n * n)))(2 * atan(n / m) - p))(R.uniform(1, 3), R.uniform(1, 3), R.uniform(0, 1)))

U(9, "CKRUET'20-21 (MCQ)", r'$\frac{2sinα}{1+sinα+cosα}=λ$ হলে $\frac{1+sinα-cosα}{1+sinα}$ এর মান নির্ণয় কর।', [
    r'$(1+sinα-cosα)(1+sinα+cosα)=(1+sinα)^{2}-cos^{2}α=1+2sinα+sin^{2}α-cos^{2}α$',
    r'$=2sinα+2sin^{2}α=2sinα(1+sinα)$   ($1-cos^{2}α=sin^{2}α$)',
    r'⇒  $\frac{1+sinα-cosα}{1+sinα}=\frac{2sinα}{1+sinα+cosα}=[[λ]]$'],
  lambda: (lambda a: (1 + sin(a) - cos(a)) / (1 + sin(a)) - 2 * sin(a) / (1 + sin(a) + cos(a)))(R.uniform(.1, 1.5)))

U(9, "BIT'97-98", r'$cosθ=\frac{cosα-cosβ}{1-cosαcosβ}$ হলে প্রমাণ কর যে, $tan\frac{θ}{2}$ এর একটি মান $tan\frac{α}{2}cot\frac{β}{2}$', [
    r'$tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}$;   ধরি $D=1-cosαcosβ$',
    r'$1-cosθ=\frac{1-cosαcosβ-cosα+cosβ}{D}=\frac{(1-cosα)(1+cosβ)}{D}$;    $1+cosθ=\frac{1-cosαcosβ+cosα-cosβ}{D}=\frac{(1+cosα)(1-cosβ)}{D}$',
    r'$tan^{2}\frac{θ}{2}=\frac{1-cosα}{1+cosα}·\frac{1+cosβ}{1-cosβ}=tan^{2}\frac{α}{2}cot^{2}\frac{β}{2}$   ⇒   একটি মান  $[[tan\frac{θ}{2}=tan\frac{α}{2}cot\frac{β}{2}]]$'],
  lambda: (lambda a, b: (lambda t: tan(t / 2) - tan(a / 2) / tan(b / 2))(acos((cos(a) - cos(b)) / (1 - cos(a) * cos(b)))))(R.uniform(.2, 1), R.uniform(1.2, 2.5)))

DUP(9, "RUET'13-14; BUTEX'07-08; MIST'23-24  ($2sin\\frac{π}{16}=\\sqrt{2-\\sqrt{2+\\sqrt{2}}}$)", (25, 0))
DUP(9, "KUET'13-14  ($cosθ=\\frac{acosφ-b}{a-bcosφ}$ ⇒ $\\frac{tan\\frac{θ}{2}}{\\sqrt{a+b}}=\\frac{tan\\frac{φ}{2}}{\\sqrt{a-b}}$)", (34, 2))
DUP(9, "BUET'14-15, 01-02  ($tan\\frac{θ}{2}=\\sqrt{\\frac{1-e}{1+e}}tan\\frac{φ}{2}$ ⇒ $cosφ=\\frac{cosθ-e}{1-ecosθ}$)", (52, 2))

M(9, '1', r'$sin18°$ এর মান নির্ণয় কর।', [
    r'ধরি $θ=18°$ ⇒ $5θ=90°$ ⇒ $2θ=90°-3θ$ ⇒ $sin2θ=cos3θ$',
    r'$2sinθcosθ=4cos^{3}θ-3cosθ$;  $cosθ\ne 0$ দিয়ে ভাগ:  $2sinθ=4cos^{2}θ-3=4(1-sin^{2}θ)-3=1-4sin^{2}θ$',
    r'$4sin^{2}θ+2sinθ-1=0$  ⇒  $sinθ=\frac{-2±\sqrt{4+16}}{8}=\frac{-1±\sqrt{5}}{4}$;  $sin18°>0$ ⇒ $[[sin18°=\frac{\sqrt{5}-1}{4}]]$'],
  lambda: sin(d(18)) - (sqrt(5) - 1) / 4)

M(9, '11', r'প্রমাণ কর যে, $\frac{1+sinα+cosα}{1+sinα-cosα}=cot\frac{α}{2}$', [
    r'$1+cosα=2cos^{2}\frac{α}{2}$,  $1-cosα=2sin^{2}\frac{α}{2}$,  $sinα=2sin\frac{α}{2}cos\frac{α}{2}$',
    r'লব $=2cos\frac{α}{2}(cos\frac{α}{2}+sin\frac{α}{2})$;    হর $=2sin\frac{α}{2}(sin\frac{α}{2}+cos\frac{α}{2})$',
    r'বামপক্ষ $=\frac{cos\frac{α}{2}}{sin\frac{α}{2}}=[[cot\frac{α}{2}]]$ = ডানপক্ষ'],
  lambda: (lambda a: (1 + sin(a) + cos(a)) / (1 + sin(a) - cos(a)) - cot(a / 2))(R.uniform(.1, 3)))

M(9, '15', r'প্রমাণ কর যে, $tan7\frac{1}{2}°=\sqrt{6}-\sqrt{3}+\sqrt{2}-2$', [
    r'$tan\frac{θ}{2}=\frac{2sin^{2}\frac{θ}{2}}{2sin\frac{θ}{2}cos\frac{θ}{2}}=\frac{1-cosθ}{sinθ}$;   $θ=15°$:  $cos15°=\frac{\sqrt{6}+\sqrt{2}}{4}$, $sin15°=\frac{\sqrt{6}-\sqrt{2}}{4}$',
    r'$tan7\frac{1}{2}°=\frac{1-\frac{\sqrt{6}+\sqrt{2}}{4}}{\frac{\sqrt{6}-\sqrt{2}}{4}}=\frac{4-\sqrt{6}-\sqrt{2}}{\sqrt{6}-\sqrt{2}}=\frac{(4-\sqrt{6}-\sqrt{2})(\sqrt{6}+\sqrt{2})}{6-2}$',
    r'লব $=4\sqrt{6}+4\sqrt{2}-6-2\sqrt{3}-2\sqrt{3}-2=4\sqrt{6}+4\sqrt{2}-4\sqrt{3}-8$',
    r'∴  $tan7\frac{1}{2}°=[[\sqrt{6}-\sqrt{3}+\sqrt{2}-2]]$'],
  lambda: tan(d(7.5)) - (sqrt(6) - sqrt(3) + sqrt(2) - 2))

M(9, '24', r'$sec(θ+α)+sec(θ-α)=2secθ$ হলে প্রমাণ কর যে, $cosθ=±\sqrt{2}cos\frac{α}{2}$', [
    r'$\frac{cos(θ-α)+cos(θ+α)}{cos(θ+α)cos(θ-α)}=\frac{2}{cosθ}$;   লব $=2cosθcosα$,  হর $=cos^{2}θ-sin^{2}α$',
    r'⇒  $2cosθcosα·cosθ=2(cos^{2}θ-sin^{2}α)$  ⇒  $cos^{2}θ(1-cosα)=sin^{2}α=(1-cosα)(1+cosα)$',
    r'⇒  $cos^{2}θ=1+cosα=2cos^{2}\frac{α}{2}$   ⇒   $[[cosθ=±\sqrt{2}cos\frac{α}{2}]]$'],
  lambda: (lambda a: (lambda t: sec(t + a) + sec(t - a) - 2 * sec(t))(acos(sqrt(2) * cos(a / 2))))(R.uniform(2.2, 3)))
