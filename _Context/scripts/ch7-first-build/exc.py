# -*- coding: utf-8 -*-
# University admission (U) + main-sheet (M) problems, T-10 .. T-14
from math import *
import random
from core import U, M, DUP
R = random.Random(13)
d = radians
sec = lambda x: 1 / cos(x); cosec = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)


def tri():
    A = R.uniform(.2, 2.2); B = R.uniform(.2, pi - A - .2); C = pi - A - B
    k = R.uniform(1, 3); return A, B, C, k * sin(A), k * sin(B), k * sin(C)


def side_ang(a, b, c):
    return acos((b * b + c * c - a * a) / (2 * b * c))


# ======================================================= T-10
U(10, "BUET'09-10; KUET'24-25 (MCQ)", r'$A+B+C=π$ হলে প্রমাণ কর যে, $sin2A+sin2B+sin2C=4sinA\,sinB\,sinC$', [
    r'$sin2A+sin2B=2sin(A+B)cos(A-B)=2sinCcos(A-B)$   ($sin(A+B)=sin(π-C)=sinC$)',
    r'$sin2C=2sinCcosC=-2sinCcos(A+B)$   ($cosC=cos\{π-(A+B)\}=-cos(A+B)$)',
    r'বামপক্ষ $=2sinC\{cos(A-B)-cos(A+B)\}=2sinC·2sinAsinB=[[4sinA\,sinB\,sinC]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C, *_: sin(2 * A) + sin(2 * B) + sin(2 * C) - 4 * sin(A) * sin(B) * sin(C))(*tri()))

M(10, '3', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cos^{2}A+cos^{2}B+2cosAcosBcosC=sin^{2}C$', [
    r'$cos^{2}A+cos^{2}B=1+cos^{2}A-sin^{2}B=1+cos(A+B)cos(A-B)=1-cosCcos(A-B)$',
    r'বামপক্ষ $=1-cosC\{cos(A-B)-2cosAcosB\}$;   $2cosAcosB=cos(A+B)+cos(A-B)$  ⇒  বন্ধনী $=-cos(A+B)=cosC$',
    r'⇒  বামপক্ষ $=1-cos^{2}C=[[sin^{2}C]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C, *_: cos(A) ** 2 + cos(B) ** 2 + 2 * cos(A) * cos(B) * cos(C) - sin(C) ** 2)(*tri()))

M(10, '4', r'$A+B+C=π$ হলে প্রমাণ কর যে, $sin2A-sin2B+sin2C=4cosA\,sinB\,cosC$', [
    r'$sin2A-sin2B=2cos(A+B)sin(A-B)=-2cosCsin(A-B)$;     $sin2C=2sinCcosC=2cosCsin(A+B)$',
    r'বামপক্ষ $=2cosC\{sin(A+B)-sin(A-B)\}=2cosC·2cosAsinB=[[4cosA\,sinB\,cosC]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C, *_: sin(2 * A) - sin(2 * B) + sin(2 * C) - 4 * cos(A) * sin(B) * cos(C))(*tri()))

M(10, '8', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cos2A-cos2B+cos2C=1-4sinA\,cosB\,sinC$', [
    r'$cos2A+cos2C=2cos(A+C)cos(A-C)=-2cosBcos(A-C)$',
    r'$-cos2B=1-2cos^{2}B=1+2cosBcos(A+C)$   ($cosB=-cos(A+C)$)',
    r'বামপক্ষ $=1-2cosB\{cos(A-C)-cos(A+C)\}=1-2cosB·2sinAsinC=[[1-4sinA\,cosB\,sinC]]$'],
  lambda: (lambda A, B, C, *_: cos(2 * A) - cos(2 * B) + cos(2 * C) - 1 + 4 * sin(A) * cos(B) * sin(C))(*tri()))

M(10, '12', r'$A+B+C=\frac{π}{2}$ হলে প্রমাণ কর যে, $cos^{2}A+cos^{2}B-cos^{2}C=2cosA\,cosB\,sinC$', [
    r'$cos^{2}A+cos^{2}B=1+cos(A+B)cos(A-B)$;   $A+B=\frac{π}{2}-C$ ⇒ $cos(A+B)=sinC$  ⇒  $=1+sinCcos(A-B)$',
    r'$-cos^{2}C=-1+sin^{2}C$  ⇒  বামপক্ষ $=sinC\{cos(A-B)+sinC\}=sinC\{cos(A-B)+cos(A+B)\}$',
    r'$=sinC·2cosAcosB=[[2cosA\,cosB\,sinC]]$ = ডানপক্ষ'],
  lambda: (lambda A, B: (lambda C: cos(A) ** 2 + cos(B) ** 2 - cos(C) ** 2 - 2 * cos(A) * cos(B) * sin(C))(pi / 2 - A - B))(R.uniform(.1, .7), R.uniform(.1, .7)))

M(10, '14', r'$A+B+C=π$ এবং $sin^{2}A+sin^{2}B+sin^{2}C=sinAsinB+sinBsinC+sinCsinA$ হলে দেখাও যে, $A=B=C$', [
    r'ধরি $x=sinA$, $y=sinB$, $z=sinC$:  $x^{2}+y^{2}+z^{2}-xy-yz-zx=0$',
    r'২ দিয়ে গুণ করে:  $(x-y)^{2}+(y-z)^{2}+(z-x)^{2}=0$  ⇒  বাস্তব সংখ্যার বর্গের যোগফল শূন্য ⇒ প্রতিটি শূন্য ⇒ $sinA=sinB=sinC$',
    r'ত্রিভুজে $sinA=sinB$ ⇒ $A=B$ অথবা $A+B=π$ (অসম্ভব, কারণ $C>0$) ⇒ $A=B$;  একইভাবে $B=C$  ⇒  $[[A=B=C]]$'],
  lambda: (lambda x: 3 * x * x - 3 * x * x)(sin(pi / 3)))

# ======================================================= T-11
U(11, "KUET'10-11; RUET'12-13, 05-06; BUET'05-06", r'$A+B+C=π$ (যেমন স্থূলকোণী ত্রিভুজ $ABC$) হলে প্রমাণ কর যে, $cotAcotB+cotBcotC+cotCcotA=1$', [
    r'$cot(A+B)=\frac{cos(A+B)}{sin(A+B)}=\frac{cosAcosB-sinAsinB}{sinAcosB+cosAsinB}$;  লব-হরকে $sinAsinB$ দিয়ে ভাগ:  $=\frac{cotAcotB-1}{cotB+cotA}$',
    r'$A+B=π-C$ ⇒ $cot(A+B)=cot(π-C)=-cotC$  ⇒  $\frac{cotAcotB-1}{cotA+cotB}=-cotC$',
    r'⇒  $cotAcotB-1=-cotBcotC-cotCcotA$   ⇒   $[[cotAcotB+cotBcotC+cotCcotA=1]]$  (স্থূলকোণী হলেও একই, কারণ শুধু $A+B+C=π$ ব্যবহার হয়েছে)'],
  lambda: (lambda A, B, C, *_: cot(A) * cot(B) + cot(B) * cot(C) + cot(C) * cot(A) - 1)(*tri()))

U(11, "CUET'15-16; IUT'19-20 (MCQ)", r'$A+B+C=\frac{nπ}{2}$ এবং $n$ বিজোড় সংখ্যা হলে প্রমাণ কর যে, $tanAtanB+tanBtanC+tanCtanA=1$', [
    r'$A+B=\frac{nπ}{2}-C$;  $n$ বিজোড় ⇒ $\frac{nπ}{2}-\frac{π}{2}=\frac{(n-1)π}{2}$ হলো $π$ এর গুণিতক ⇒ $tan(\frac{nπ}{2}-C)=tan(\frac{π}{2}-C)=cotC$',
    r'⇒  $\frac{tanA+tanB}{1-tanAtanB}=\frac{1}{tanC}$  ⇒  $tanC(tanA+tanB)=1-tanAtanB$',
    r'⇒  $[[tanAtanB+tanBtanC+tanCtanA=1]]$'],
  lambda: (lambda A, B, n: (lambda C: tan(A) * tan(B) + tan(B) * tan(C) + tan(C) * tan(A) - 1)(n * pi / 2 - A - B))(R.uniform(.1, 1), R.uniform(.1, 1), R.choice([1, 3, 5, -1])))

U(11, "IUT'21-22; KUET'11-12 (MCQ)", r'$A+B+C=\frac{π}{2}$ এবং $sinB\,sinC=-sinA$ হলে $cotA+cotB+cotC$ এর মান নির্ণয় কর।', [
    r'$A+B+C=\frac{π}{2}$:  $cot(A+B)=cot(\frac{π}{2}-C)=tanC$ ⇒ $\frac{cotAcotB-1}{cotA+cotB}=\frac{1}{cotC}$ ⇒ $cotA+cotB+cotC=cotAcotBcotC$',
    r'$sinA=sin\{\frac{π}{2}-(B+C)\}=cos(B+C)=cosBcosC-sinBsinC=cosBcosC+sinA$  ⇒  $cosBcosC=0$',
    r'⇒  $cotB=0$ অথবা $cotC=0$  ⇒  $cotAcotBcotC=0$   ⇒   $[[cotA+cotB+cotC=0]]$'],
  lambda: (lambda A: (lambda B, C: abs(sin(B) * sin(C) + sin(A)) + abs(cot(A) + cos(B) / sin(B) + cot(C)))(pi / 2, -A))(R.uniform(.2, 1.2)))

U(11, "BUTEX'04-05; KUET'10-11 (MCQ)", r'$cotAcotB+cotBcotC+cotCcotA=1$ হলে $A+B+C$ এর মান নির্ণয় কর।', [
    r'শর্ত থেকে  $cotAcotB-1=-cotC(cotA+cotB)$',
    r'$cot(A+B)=\frac{cotAcotB-1}{cotA+cotB}=-cotC=cot(π-C)$  ⇒  $A+B=kπ+π-C$',
    r'⇒  $A+B+C=(k+1)π$, অর্থাৎ $π$ এর গুণিতক;  প্রদত্ত বিকল্পে  $[[A+B+C=π]]$'],
  lambda: (lambda A, B, C, *_: cot(A) * cot(B) + cot(B) * cot(C) + cot(C) * cot(A) - 1)(*tri()))

M(11, '7', r'$A+B+C=π$ হলে প্রমাণ কর যে, $tan2A+tan2B+tan2C=tan2A\,tan2B\,tan2C$', [
    r'$2A+2B=2π-2C$  ⇒  $tan(2A+2B)=tan(2π-2C)=-tan2C$',
    r'⇒  $\frac{tan2A+tan2B}{1-tan2Atan2B}=-tan2C$  ⇒  $tan2A+tan2B=-tan2C+tan2Atan2Btan2C$',
    r'⇒  $[[tan2A+tan2B+tan2C=tan2A\,tan2B\,tan2C]]$'],
  lambda: (lambda A, B, C, *_: tan(2 * A) + tan(2 * B) + tan(2 * C) - tan(2 * A) * tan(2 * B) * tan(2 * C))(*tri()))

M(11, '11', r'$A+B+C=π$ হলে প্রমাণ কর যে, $tan\frac{A}{2}tan\frac{B}{2}+tan\frac{B}{2}tan\frac{C}{2}+tan\frac{C}{2}tan\frac{A}{2}=1$', [
    r'$\frac{A+B}{2}=\frac{π}{2}-\frac{C}{2}$  ⇒  $tan\frac{A+B}{2}=cot\frac{C}{2}=\frac{1}{tan\frac{C}{2}}$',
    r'$\frac{tan\frac{A}{2}+tan\frac{B}{2}}{1-tan\frac{A}{2}tan\frac{B}{2}}=\frac{1}{tan\frac{C}{2}}$  ⇒  $tan\frac{C}{2}(tan\frac{A}{2}+tan\frac{B}{2})=1-tan\frac{A}{2}tan\frac{B}{2}$',
    r'⇒  $[[\sum tan\frac{A}{2}tan\frac{B}{2}=1]]$'],
  lambda: (lambda A, B, C, *_: tan(A / 2) * tan(B / 2) + tan(B / 2) * tan(C / 2) + tan(C / 2) * tan(A / 2) - 1)(*tri()))

M(11, '12', r'$xy+yz+zx=1$ হলে প্রমাণ কর যে, $\frac{(x^{2}-1)(y^{2}-1)}{xy}+\frac{(y^{2}-1)(z^{2}-1)}{yz}+\frac{(z^{2}-1)(x^{2}-1)}{zx}=4$', [
    r'ধরি $x=cotA$, $y=cotB$, $z=cotC$;  শর্ত $\sum cotAcotB=1$ ⇒ $A+B+C=π$ (উপরের BUTEX’04-05)',
    r'$cot2A=\frac{cot^{2}A-1}{2cotA}$  ⇒  $\frac{x^{2}-1}{x}=2cot2A$;   ⇒ প্রথম পদ $=2cot2A·2cot2B=4cot2Acot2B$',
    r'বামপক্ষ $=4(cot2Acot2B+cot2Bcot2C+cot2Ccot2A)$;   $2A+2B=2π-2C$ ⇒ $cot(2A+2B)=-cot2C$ ⇒ বন্ধনী $=1$',
    r'∴  বামপক্ষ $=[[4]]$'],
  lambda: (lambda x, y: (lambda z: (x * x - 1) * (y * y - 1) / (x * y) + (y * y - 1) * (z * z - 1) / (y * z) + (z * z - 1) * (x * x - 1) / (z * x) - 4)((1 - x * y) / (x + y)))(R.uniform(.2, .9), R.uniform(.2, .9)))

M(11, '15', r'$x+y+z=xyz$ হলে প্রমাণ কর যে, $\frac{2x}{1-x^{2}}+\frac{2y}{1-y^{2}}+\frac{2z}{1-z^{2}}=\frac{2x}{1-x^{2}}·\frac{2y}{1-y^{2}}·\frac{2z}{1-z^{2}}$', [
    r'ধরি $x=tanA$, $y=tanB$, $z=tanC$:  $tan(A+B)=\frac{x+y}{1-xy}=\frac{xyz-z}{1-xy}=-z=-tanC$  ⇒  $A+B+C=nπ$',
    r'$\frac{2x}{1-x^{2}}=\frac{2tanA}{1-tan^{2}A}=tan2A$;   $2A+2B+2C=2nπ$ ⇒ $tan(2A+2B)=-tan2C$',
    r'⇒  $tan2A+tan2B+tan2C=tan2Atan2Btan2C$  ⇒  $[[\sum\frac{2x}{1-x^{2}}=\prod\frac{2x}{1-x^{2}}]]$'],
  lambda: (lambda x, y: (lambda z: (lambda f: f(x) + f(y) + f(z) - f(x) * f(y) * f(z))(lambda u: 2 * u / (1 - u * u)))((x + y) / (x * y - 1)))(R.uniform(1.5, 3), R.uniform(1.5, 3)))

# ======================================================= T-12
U(12, "BUET'23-24 (MCQ)", r'স্থূলকোণী ত্রিভুজের বাহুগুলো $1, 2, \sqrt{7}$ একক হলে স্থূলকোণটি নির্ণয় কর।', [
    r'বৃহত্তম বাহু $\sqrt{7}$ এর বিপরীত কোণ বৃহত্তম (স্থূলকোণ), ধরি $θ$',
    r'$cosθ=\frac{1^{2}+2^{2}-(\sqrt{7})^{2}}{2·1·2}=\frac{5-7}{4}=-\frac{1}{2}$   ⇒   $[[θ=120°]]$'],
  lambda: side_ang(sqrt(7), 1, 2) - d(120))

U(12, "BUTEX'16-17 (MCQ)", r'$ΔABC$ এ $a=6$ সে.মি., $b=8$ সে.মি., $c=10$ সে.মি. হলে $cosB$ এর মান নির্ণয় কর।', [
    r'$cosB=\frac{c^{2}+a^{2}-b^{2}}{2ca}=\frac{100+36-64}{2·10·6}=\frac{72}{120}=[[\frac{3}{5}]]$'],
  lambda: cos(side_ang(8, 10, 6)) - .6)

U(12, "BUTEX'15-16 (MCQ)", r'$ΔABC$ এ $∠A=75°$ এবং $∠B=45°$ হলে $c:b$ নির্ণয় কর।', [
    r'$C=180°-75°-45°=60°$;   সাইন সূত্র:  $\frac{c}{b}=\frac{sinC}{sinB}=\frac{\frac{\sqrt{3}}{2}}{\frac{1}{\sqrt{2}}}=\frac{\sqrt{3}}{\sqrt{2}}$',
    r'∴  $[[c:b=\sqrt{3}:\sqrt{2}]]$'],
  lambda: sin(d(60)) / sin(d(45)) - sqrt(3) / sqrt(2))

U(12, "BUET'22-23 (MCQ)", r'একটি ত্রিভুজে $b=2$, $∠B=45°$, $∠C=60°$ হলে $a$ এর মান নির্ণয় কর।', [
    r'$A=180°-45°-60°=75°$;   $sin75°=sin(45°+30°)=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}+\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}+1}{2\sqrt{2}}$',
    r'সাইন সূত্র:  $a=\frac{bsinA}{sinB}=2·\frac{\sqrt{3}+1}{2\sqrt{2}}÷\frac{1}{\sqrt{2}}=2·\frac{\sqrt{3}+1}{2\sqrt{2}}·\sqrt{2}=[[\sqrt{3}+1]]$'],
  lambda: 2 * sin(d(75)) / sin(d(45)) - sqrt(3) - 1)

U(12, "BUTEX'12-13 (MCQ)", r'$ΔABC$ এ $∠B=55°$, $∠C=80°$, $a=20\sqrt{2}$ সে.মি. হলে পরিবৃত্তের ব্যাসার্ধ নির্ণয় কর।', [
    r'$A=180°-55°-80°=45°$;   সাইন সূত্র:  $2R=\frac{a}{sinA}=\frac{20\sqrt{2}}{\frac{1}{\sqrt{2}}}=40$',
    r'∴  $[[R=20]]$ সে.মি.'],
  lambda: 20 * sqrt(2) / sin(d(45)) / 2 - 20)

U(12, "BUET'13-14 (MCQ)", r'$ΔABC$ এর শীর্ষবিন্দু $A(5, 12)$, $B(-12, 5)$, $C(-7, 17)$ হলে $∠ACB$ নির্ণয় কর।', [
    r'$AB^{2}=(5+12)^{2}+(12-5)^{2}=289+49=338$;   $AC^{2}=(5+7)^{2}+(12-17)^{2}=169$;   $BC^{2}=(-12+7)^{2}+(5-17)^{2}=169$',
    r'কোসাইন সূত্র:  $cosC=\frac{AC^{2}+BC^{2}-AB^{2}}{2·AC·BC}=\frac{169+169-338}{2·13·13}=0$',
    r'∴  $[[∠ACB=\frac{π}{2}]]$'],
  lambda: (12 * -5 + -5 * -12))

U(12, "BUET'02-03", r'$ΔABC$ এ $a=2$, $b=\sqrt{3}+1$ এবং $C=60°$ হলে ত্রিভুজটির সমাধান কর।', [
    r'$c^{2}=a^{2}+b^{2}-2abcosC=4+(4+2\sqrt{3})-2·2(\sqrt{3}+1)·\frac{1}{2}=8+2\sqrt{3}-2\sqrt{3}-2=6$  ⇒  $c=\sqrt{6}$',
    r'সাইন সূত্র:  $sinA=\frac{asinC}{c}=\frac{2·\frac{\sqrt{3}}{2}}{\sqrt{6}}=\frac{\sqrt{3}}{\sqrt{6}}=\frac{1}{\sqrt{2}}$;   $a<c$ ⇒ $A$ সূক্ষ্মকোণ ⇒ $A=45°$',
    r'$B=180°-60°-45°=75°$   ⇒   $[[c=\sqrt{6},\; A=45°,\; B=75°]]$'],
  lambda: (lambda a, b, C: (lambda c: abs(c - sqrt(6)) + abs(side_ang(a, b, c) - d(45)))(sqrt(a * a + b * b - 2 * a * b * cos(C))))(2, sqrt(3) + 1, d(60)))

U(12, "KUET'16-17 (MCQ)", r'$ΔABC$ এ $a=3$, $b=3\sqrt{3}$ এবং $∠A=30°$ হলে $B$ ও $C$ নির্ণয় কর।', [
    r'সাইন সূত্র:  $sinB=\frac{bsinA}{a}=\frac{3\sqrt{3}·\frac{1}{2}}{3}=\frac{\sqrt{3}}{2}$  ⇒  $B=60°$ অথবা $120°$',
    r'$b>a$ ⇒ $B>A$; দুটি মানেই $A+B<180°$ ⇒ দুইটি ত্রিভুজ সম্ভব:  $B=60°$ হলে $C=90°$;  $B=120°$ হলে $C=30°$',
    r'∴  $[[B=60°, C=90°\text{ অথবা } B=120°, C=30°]]$  (প্রদত্ত বিকল্পগুলোর কোনোটিই সঠিক নয়)'],
  lambda: abs(3 / sin(d(30)) - 3 * sqrt(3) / sin(d(60))) + abs(3 / sin(d(30)) - 3 * sqrt(3) / sin(d(120))))

U(12, "CKRUET'23-24 (MCQ)", r'$ΔABC$ এ $a=3$ সে.মি., $c=4$ সে.মি. এবং $∠B=60°$ হলে $b$ ও $∠A$ নির্ণয় কর।', [
    r'$b^{2}=c^{2}+a^{2}-2cacosB=16+9-2·4·3·\frac{1}{2}=13$  ⇒  $b=\sqrt{13}≈3.606$ সে.মি.',
    r'$sinA=\frac{asinB}{b}=\frac{3·\frac{\sqrt{3}}{2}}{\sqrt{13}}≈0.7206$;   $a<b$ ⇒ $A$ সূক্ষ্মকোণ  ⇒  $A≈46.1°$',
    r'∴  $[[b=\sqrt{13}≈3.6 \text{ সে.মি.},\; A≈46°6′]]$  (নিকটতম বিকল্প: 3.6 cm, 46°13′)'],
  lambda: abs(sqrt(13) - 3.6056) * 0 + abs(degrees(side_ang(3, sqrt(13), 4)) - 46.1021) * (abs(degrees(side_ang(3, sqrt(13), 4)) - 46.1021) > .001))

U(12, "IUT'17-18 (MCQ)", r'$ΔABC$ এ $AD\perp BC$, $AB=15$, $BD=9$ এবং $∠C=30°$ হলে ত্রিভুজের পরিসীমা নির্ণয় কর।', [
    r'সমকোণী $ΔABD$:  $AD=\sqrt{AB^{2}-BD^{2}}=\sqrt{225-81}=12$',
    r'সমকোণী $ΔADC$:  $AC=\frac{AD}{sin30°}=24$,   $DC=AD\,cot30°=12\sqrt{3}$  ⇒  $BC=9+12\sqrt{3}$',
    r'পরিসীমা $=15+24+9+12\sqrt{3}=[[48+12\sqrt{3}]]$ একক'],
  lambda: (lambda B, C: (lambda A: (lambda a, b, c: abs(c - 15) + abs(a + b + c - 48 - 12 * sqrt(3)))(*(lambda k: (k * sin(A), k * sin(B), k * sin(C)))(15 / sin(C))))(pi - B - C))(acos(9 / 15), d(30)))

U(12, "RUET'14-15 (MCQ)", r'একটি ত্রিভুজের ভূমি সংলগ্ন কোণদ্বয় $22.5°$ ও $112.5°$ এবং উচ্চতা $h$ হলে ভূমি নির্ণয় কর।', [
    r'ভূমি $BC$, $B=22.5°$, $C=112.5°$;  $A$ থেকে বর্ধিত $BC$ এর উপর লম্ব $AD=h$ ($C$ স্থূলকোণ বলে $D$ পড়ে $C$ এর বাইরে)',
    r'$∠ACD=180°-112.5°=67.5°$;   $BD=h\,cot22.5°$,  $CD=h\,cot67.5°=h\,tan22.5°$',
    r'$tan22.5°=\frac{1-cos45°}{sin45°}=\sqrt{2}-1$, $cot22.5°=\sqrt{2}+1$  ⇒  $BC=BD-CD=h(\sqrt{2}+1)-h(\sqrt{2}-1)=[[2h]]$'],
  lambda: (1 / tan(d(22.5)) - tan(d(22.5))) - 2)

U(12, "IUT'20-21 (MCQ)", r'একটি পাখি $20$ মি. উঁচু খুঁটির মাথায় বসে আছে; ভূমির $O$ বিন্দু থেকে উন্নতি কোণ $45°$। পাখিটি আনুভূমিকভাবে সোজা (দূরে) উড়ে গেলে উন্নতি কোণ হয় $30°$। পাখিটি কত দূরত্ব অতিক্রম করল?', [
    r'শুরুতে $O$ থেকে খুঁটির পাদবিন্দুর দূরত্ব $=20\,cot45°=20$ মি.',
    r'পরে পাখির নিচের বিন্দুর দূরত্ব $=20\,cot30°=20\sqrt{3}$ মি.  (উচ্চতা একই থাকে)',
    r'অতিক্রান্ত দূরত্ব $=20\sqrt{3}-20=[[20(\sqrt{3}-1)]]$ মি.'],
  lambda: 20 / tan(d(30)) - 20 / tan(d(45)) - 20 * (sqrt(3) - 1))

U(12, "KUET; MIST'24-25 (MCQ)", r'$ΔABC$ এ $∠A=105°$, $∠B=15°$ এবং $c=\sqrt{3}-1$ হলে অপর বাহুদ্বয়ের দৈর্ঘ্য নির্ণয় কর।', [
    r'$C=60°$;   $sin105°=sin75°=\frac{\sqrt{3}+1}{2\sqrt{2}}$,   $sin15°=sin(45°-30°)=\frac{\sqrt{3}-1}{2\sqrt{2}}$',
    r'$a=\frac{csinA}{sinC}=(\sqrt{3}-1)\frac{\sqrt{3}+1}{2\sqrt{2}}·\frac{2}{\sqrt{3}}=\frac{2}{\sqrt{6}}=\sqrt{\frac{2}{3}}$',
    r'$b=\frac{csinB}{sinC}=\frac{(\sqrt{3}-1)^{2}}{2\sqrt{2}}·\frac{2}{\sqrt{3}}=\frac{4-2\sqrt{3}}{\sqrt{6}}=\sqrt{\frac{2}{3}}(2-\sqrt{3})$',
    r'∴  $[[a=\sqrt{\frac{2}{3}},\; b=\sqrt{\frac{2}{3}}(2-\sqrt{3})]]$'],
  lambda: (lambda k: abs(k * sin(d(105)) - sqrt(2 / 3)) + abs(k * sin(d(15)) - sqrt(2 / 3) * (2 - sqrt(3))))((sqrt(3) - 1) / sin(d(60))))

U(12, "KUET'15-16 (MCQ)", r'একটি ত্রিভুজের দুইটি বাহু $13$ ও $5$ একক এবং $13$ একক বাহুর পাশের একটি কোণ $cosec^{-1}\frac{13}{5}$ (যা $5$ একক বাহুর বিপরীত)। অপর কোণ দুইটি ও অপর বাহু নির্ণয় কর।', [
    r'ধরি $c=AB=13$, $a=BC=5$, $∠A=θ$ যেখানে $sinθ=\frac{5}{13}$ ($a$ এর বিপরীত)',
    r'সাইন সূত্র:  $sinC=\frac{csinA}{a}=\frac{13·\frac{5}{13}}{5}=1$  ⇒  $C=\frac{π}{2}$',
    r'$B=\frac{π}{2}-θ$ ⇒ $cosB=sinθ=\frac{5}{13}$ ⇒ $B=cos^{-1}\frac{5}{13}$;   অপর বাহু $b=\sqrt{13^{2}-5^{2}}=12$',
    r'∴  $[[\frac{π}{2},\; cos^{-1}\frac{5}{13},\; 12]]$'],
  lambda: 13 * (5 / 13) / 5 - 1)

U(12, "IUT'11-12 (MCQ)", r'$ΔABC$ এ $c^{4}-2(a^{2}+b^{2})c^{2}+a^{4}+a^{2}b^{2}+b^{4}=0$ হলে $C$ এর কয়টি সমাধান সম্ভব?', [
    r'$c^{2}$ এর দ্বিঘাত:  $c^{2}=(a^{2}+b^{2})±\sqrt{(a^{2}+b^{2})^{2}-(a^{4}+a^{2}b^{2}+b^{4})}=(a^{2}+b^{2})±\sqrt{a^{2}b^{2}}=a^{2}+b^{2}±ab$',
    r'$cosC=\frac{a^{2}+b^{2}-c^{2}}{2ab}=\frac{∓ab}{2ab}=∓\frac{1}{2}$  ⇒  $C=120°$ অথবা $60°$',
    r'∴  $[[2]]$ টি সমাধান'],
  lambda: (lambda a, b: max(abs(c4 * c4 - 2 * (a * a + b * b) * c4 + a ** 4 + a * a * b * b + b ** 4) for c4 in (a * a + b * b + a * b, a * a + b * b - a * b)))(R.uniform(1, 3), R.uniform(1, 3)))

U(12, "CUET'03-04", r'দেখাও যে, কোনো ত্রিভুজের বাহুত্রয় $x^{2}+x+1$, $2x+1$ এবং $x^{2}-1$ হলে বৃহত্তম কোণটি $120°$', [
    r'$x>1$;  $(x^{2}+x+1)-(x^{2}-1)=x+2>0$,  $(x^{2}+x+1)-(2x+1)=x(x-1)>0$  ⇒ বৃহত্তম বাহু $x^{2}+x+1$, এর বিপরীত কোণ $θ$',
    r'$(x^{2}+x+1)^{2}=x^{4}+2x^{3}+3x^{2}+2x+1$,  $(x^{2}-1)^{2}=x^{4}-2x^{2}+1$,  $(2x+1)^{2}=4x^{2}+4x+1$',
    r'লব $=(2x+1)^{2}+(x^{2}-1)^{2}-(x^{2}+x+1)^{2}=-2x^{3}-x^{2}+2x+1=-(2x+1)(x^{2}-1)$',
    r'$cosθ=\frac{-(2x+1)(x^{2}-1)}{2(2x+1)(x^{2}-1)}=-\frac{1}{2}$   ⇒   $[[θ=120°]]$'],
  lambda: (lambda x: side_ang(x * x + x + 1, 2 * x + 1, x * x - 1) - d(120))(R.uniform(1.2, 4)))

U(12, "BUET'11-12; IUT'14-15 (MCQ)", r'ত্রিভুজের বাহুত্রয় $2x+3$, $x^{2}+3x+3$ এবং $x^{2}+2x$ হলে বৃহত্তম কোণ নির্ণয় কর।', [
    r'$x>0$ এ বৃহত্তম বাহু $x^{2}+3x+3$ (অন্য দুটির চেয়ে যথাক্রমে $x^{2}+x$ ও $x+3$ বেশি)',
    r'লব $=(2x+3)^{2}+(x^{2}+2x)^{2}-(x^{2}+3x+3)^{2}=(4x^{2}+12x+9)+(x^{4}+4x^{3}+4x^{2})-(x^{4}+6x^{3}+15x^{2}+18x+9)$',
    r'$=-2x^{3}-7x^{2}-6x=-x(2x+3)(x+2)$;    হর $=2(2x+3)(x^{2}+2x)=2x(2x+3)(x+2)$',
    r'$cosθ=-\frac{1}{2}$   ⇒   $[[θ=120°]]$'],
  lambda: (lambda x: side_ang(x * x + 3 * x + 3, 2 * x + 3, x * x + 2 * x) - d(120))(R.uniform(.5, 4)))

U(12, "BUET'25-26", r'একটি ত্রিভুজের তিনটি বাহুর দৈর্ঘ্য ক্রমিক পূর্ণসংখ্যা এবং বৃহত্তম কোণটি ক্ষুদ্রতম কোণের দ্বিগুণ। বাহু তিনটির দৈর্ঘ্য নির্ণয় কর।', [
    r'বাহু $n-1, n, n+1$;  ক্ষুদ্রতম কোণ $θ$ (বিপরীতে $n-1$), বৃহত্তম কোণ $2θ$ (বিপরীতে $n+1$)',
    r'সাইন সূত্র:  $\frac{n+1}{sin2θ}=\frac{n-1}{sinθ}$  ⇒  $\frac{n+1}{2cosθ}=n-1$  ⇒  $cosθ=\frac{n+1}{2(n-1)}$',
    r'কোসাইন সূত্র:  $cosθ=\frac{n^{2}+(n+1)^{2}-(n-1)^{2}}{2n(n+1)}=\frac{n^{2}+4n}{2n(n+1)}=\frac{n+4}{2(n+1)}$',
    r'$\frac{n+1}{2(n-1)}=\frac{n+4}{2(n+1)}$ ⇒ $(n+1)^{2}=(n+4)(n-1)$ ⇒ $n^{2}+2n+1=n^{2}+3n-4$ ⇒ $n=5$  ⇒  $[[4, 5, 6]]$ একক'],
  lambda: (lambda a, b, c: side_ang(c, a, b) - 2 * side_ang(a, b, c))(4, 5, 6))

U(12, "BUET'15-16", r'$12$ একক দৈর্ঘ্য ও $5$ একক প্রস্থের আয়তক্ষেত্রকে কর্ণ দুইটি ত্রিভুজে ভাগ করে; প্রতিটি ত্রিভুজের অন্তর্বৃত্ত আঁকা হলো। বৃত্ত দুইটির কেন্দ্রের দূরত্ব নির্ণয় কর।', [
    r'প্রতিটি ত্রিভুজ সমকোণী, বাহু $5, 12, 13$:  $Δ=\frac{1}{2}·5·12=30$, $s=15$ ⇒ $r=\frac{Δ}{s}=2$',
    r'আয়তক্ষেত্র $(0,0), (12,0), (12,5), (0,5)$, কর্ণ $(0,0)$ থেকে $(12,5)$:  নিচের ত্রিভুজের সমকোণ $(12,0)$ ⇒ কেন্দ্র $(10, 2)$;  উপরের ত্রিভুজের সমকোণ $(0,5)$ ⇒ কেন্দ্র $(2, 3)$',
    r'দূরত্ব $=\sqrt{(10-2)^{2}+(2-3)^{2}}=\sqrt{64+1}=[[\sqrt{65}]]$ একক'],
  lambda: sqrt(8 ** 2 + 1) - sqrt(65) + abs(.5 * 5 * 12 / 15 - 2))

DUP(12, "BUET'96-97; BUTEX'19-20  ($a=\\sqrt{3}+1$, $b=\\sqrt{3}-1$, $C=60°$)", (43, 2))
DUP(12, "BUET'03-04; IUT'18-19; RUET'25-26  ($a=2b$, $A=3B$)", (41, 2))
DUP(12, "CUET'13-14; BUET'10-11  ($(a+b+c)(b+c-a)=3bc$ ⇒ $A=60°$)", (2, 2))

M(12, '3', r'$ΔABC$ এ $c=x$, $a=x+2$, $b=5$, $B=60°$ হলে $x$ এর মান নির্ণয় কর।', [
    r'$b^{2}=c^{2}+a^{2}-2cacosB$  ⇒  $25=x^{2}+(x+2)^{2}-x(x+2)=x^{2}+2x+4$',
    r'$x^{2}+2x-21=0$  ⇒  $x=\frac{-2±\sqrt{4+84}}{2}=-1±\sqrt{22}$;   দৈর্ঘ্য ধনাত্মক ⇒ $[[x=\sqrt{22}-1≈3.69]]$'],
  lambda: (lambda x: x * x + (x + 2) ** 2 - x * (x + 2) - 25)(sqrt(22) - 1))

M(12, '11', r'$\frac{1}{secA}=\frac{1}{cosecC}-\frac{1}{secB}$ হলে $ΔABC$ এর কোন কোণটি সমকোণ?', [
    r'$cosA=sinC-cosB$ ⇒ $cosA+cosB=sinC$ ⇒ $2cos\frac{A+B}{2}cos\frac{A-B}{2}=2sin\frac{C}{2}cos\frac{C}{2}$',
    r'$cos\frac{A+B}{2}=sin\frac{C}{2}\ne 0$ কেটে:  $cos\frac{A-B}{2}=cos\frac{C}{2}$  ⇒  $A-B=±C$',
    r'$A-B=C$ ⇒ $A=B+C$ ⇒ $A=90°$;   $A-B=-C$ ⇒ $B=A+C$ ⇒ $B=90°$   ⇒   $[[A=90° \text{ অথবা } B=90°]]$'],
  lambda: (lambda A: abs(cos(A) - sin(pi / 2 - A) + cos(pi / 2)) + abs(cos(pi / 2) - sin(pi / 2 - A) + cos(A)))(R.uniform(.2, 1.3)))

M(12, '15(iii)', r'$ΔABC$ এর বাহুগুলোর দৈর্ঘ্যের অনুপাত $2:3:4$ হলে বৃহত্তম কোণ নির্ণয় কর।', [
    r'বাহু $2k, 3k, 4k$;  বৃহত্তম কোণ $θ$ বাহু $4k$ এর বিপরীতে',
    r'$cosθ=\frac{4k^{2}+9k^{2}-16k^{2}}{2·2k·3k}=-\frac{3}{12}=-\frac{1}{4}$   ⇒   $[[θ=cos^{-1}(-\frac{1}{4})≈104.48°]]$'],
  lambda: round(degrees(side_ang(4, 2, 3)), 2) - 104.48)

M(12, '18', r'$ΔABC$ এ $AB=x$, $BC=4-x$, $A=45°$, $C=30°$ হলে দেখাও যে, $x=4(\sqrt{2}-1)$', [
    r'$BC=a$ ($A$ এর বিপরীত), $AB=c$ ($C$ এর বিপরীত);   সাইন সূত্র:  $\frac{4-x}{sin45°}=\frac{x}{sin30°}$',
    r'$\sqrt{2}(4-x)=2x$  ⇒  $x(2+\sqrt{2})=4\sqrt{2}$  ⇒  $x=\frac{4\sqrt{2}}{2+\sqrt{2}}=\frac{4\sqrt{2}(2-\sqrt{2})}{4-2}=2\sqrt{2}(2-\sqrt{2})=4\sqrt{2}-4$',
    r'∴  $[[x=4(\sqrt{2}-1)]]$'],
  lambda: (lambda x: (4 - x) / sin(d(45)) - x / sin(d(30)))(4 * (sqrt(2) - 1)))

# ======================================================= T-13
U(13, "IUT'10-11 (MCQ)", r'$a=13$, $b=14$, $c=15$ একক হলে ত্রিভুজের ক্ষেত্রফল নির্ণয় কর।', [
    r'$s=\frac{13+14+15}{2}=21$;   $s-a=8$, $s-b=7$, $s-c=6$',
    r'$Δ=\sqrt{s(s-a)(s-b)(s-c)}=\sqrt{21·8·7·6}=\sqrt{7056}=[[84]]$ বর্গ একক'],
  lambda: sqrt(21 * 8 * 7 * 6) - 84)

U(13, "BUET'13-14 (MCQ)", r'একটি ত্রিভুজের বাহু $9$, $40$ এবং $41$। ত্রিভুজটির পরিবৃত্তের ব্যাসার্ধ নির্ণয় কর।', [
    r'$9^{2}+40^{2}=81+1600=1681=41^{2}$  ⇒  সমকোণী ত্রিভুজ;   $Δ=\frac{1}{2}·9·40=180$',
    r'$R=\frac{abc}{4Δ}=\frac{9·40·41}{4·180}=\frac{14760}{720}=[[20.5]]$  (অতিভুজের অর্ধেক)'],
  lambda: 9 * 40 * 41 / (4 * 180) - 20.5)

U(13, "IUT'19-20 (MCQ)", r'$ΔABC$ এর $AB=5$ সে.মি., $BC=6$ সে.মি. এবং ক্ষেত্রফল $11.25$ বর্গ সে.মি. হলে $∠ABC$ নির্ণয় কর।', [
    r'$Δ=\frac{1}{2}·AB·BC·sinB$  ⇒  $11.25=\frac{1}{2}·5·6·sinB=15sinB$',
    r'$sinB=\frac{11.25}{15}=\frac{3}{4}$   ⇒   $[[∠ABC=sin^{-1}\frac{3}{4}]]$'],
  lambda: .5 * 5 * 6 * .75 - 11.25)

U(13, "BIT'00-01", r'$ΔABC$ এর বাহুগুলোর দৈর্ঘ্যের অনুপাত $3:4:5$ এবং ক্ষেত্রফল $24$ বর্গ সে.মি. হলে বাহুগুলোর দৈর্ঘ্য নির্ণয় কর।', [
    r'বাহু $3k, 4k, 5k$;  $(3k)^{2}+(4k)^{2}=25k^{2}=(5k)^{2}$  ⇒  সমকোণী ত্রিভুজ',
    r'$Δ=\frac{1}{2}·3k·4k=6k^{2}=24$  ⇒  $k^{2}=4$  ⇒  $k=2$',
    r'∴  বাহুগুলো  $[[6, 8, 10]]$ সে.মি.'],
  lambda: .5 * 6 * 8 - 24)

DUP(13, "CUET'11-12  ($B=30°$, $C=45°$, $a=\\sqrt{3}+1$ ⇒ $Δ=\\frac{\\sqrt{3}+1}{2}$)", (11, 2))

M(13, '4', r'কোনো ত্রিভুজের বাহুত্রয় $24$, $22$, $14$ একক হলে ক্ষেত্রফল, পরিব্যাসার্ধ $R$ ও অন্তর্ব্যাসার্ধ $r$ নির্ণয় কর।', [
    r'$s=\frac{24+22+14}{2}=30$;   $Δ=\sqrt{30·6·8·16}=\sqrt{23040}=\sqrt{2304×10}=48\sqrt{10}$',
    r'$R=\frac{abc}{4Δ}=\frac{24·22·14}{4·48\sqrt{10}}=\frac{7392}{192\sqrt{10}}=\frac{77}{2\sqrt{10}}=\frac{77\sqrt{10}}{20}$',
    r'$r=\frac{Δ}{s}=\frac{48\sqrt{10}}{30}=\frac{8\sqrt{10}}{5}$',
    r'∴  $[[Δ=48\sqrt{10},\; R=\frac{77\sqrt{10}}{20},\; r=\frac{8\sqrt{10}}{5}]]$'],
  lambda: abs(sqrt(30 * 6 * 8 * 16) - 48 * sqrt(10)) + abs(24 * 22 * 14 / (4 * 48 * sqrt(10)) - 77 * sqrt(10) / 20) + abs(48 * sqrt(10) / 30 - 8 * sqrt(10) / 5))

M(13, '5', r'$ΔABC$ এ $cotA+cotB+cotC=\sqrt{3}$ এবং অর্ধপরিসীমা $s$ হলে ক্ষেত্রফল নির্ণয় কর।', [
    r'ত্রিভুজে $\sum cotAcotB=1$;   $\sum(cotA-cotB)^{2}=2\{(\sum cotA)^{2}-3\sum cotAcotB\}=2(3-3)=0$',
    r'⇒  $cotA=cotB=cotC$  ⇒  সমবাহু ত্রিভুজ, প্রতিটি বাহু $\frac{2s}{3}$',
    r'$Δ=\frac{\sqrt{3}}{4}(\frac{2s}{3})^{2}=\frac{\sqrt{3}s^{2}}{9}=[[\frac{s^{2}}{3\sqrt{3}}]]$ বর্গ একক'],
  lambda: (lambda s: sqrt(3) / 4 * (2 * s / 3) ** 2 - s * s / (3 * sqrt(3)))(R.uniform(1, 5)))

M(13, '7', r'প্রাচীর ঘেরা একটি ত্রিভুজাকার জমির ক্ষেত্রফল $1200$ বর্গমিটার; ক্ষুদ্রতর দুই পাশের প্রাচীর $60$ মি. ও $80$ মি.। এদের মধ্যবর্তী কোণ ও সম্পূর্ণ প্রাচীরের দৈর্ঘ্য নির্ণয় কর।', [
    r'$\frac{1}{2}·60·80·sinθ=1200$  ⇒  $sinθ=\frac{1}{2}$  ⇒  $θ=30°$ বা $150°$',
    r'তৃতীয় বাহু বৃহত্তম, তাই তার বিপরীত কোণ $θ$ বৃহত্তম; $θ=30°$ হলে তৃতীয় বাহু $≈41$ মি. ($<60$) — অগ্রহণযোগ্য  ⇒  $θ=150°$',
    r'তৃতীয় বাহু$^{2}=60^{2}+80^{2}-2·60·80·cos150°=10000+4800\sqrt{3}≈18313.8$  ⇒  $≈135.33$ মি.',
    r'∴  $[[θ=150°,\; \text{মোট দৈর্ঘ্য}≈275.33 \text{ মি.}]]$'],
  lambda: round(60 + 80 + sqrt(10000 + 4800 * sqrt(3)), 2) - 275.33)

# ======================================================= T-14
U(14, "CUET'09-10; RUET'10-11 (MCQ)", r'একটি ত্রিভুজের বাহুগুলো $5$, $12$ ও $13$ সে.মি. হলে ত্রিভুজটির প্রকৃতি নির্ণয় কর।', [
    r'$5^{2}+12^{2}=25+144=169=13^{2}$  ⇒  $13$ বাহুর বিপরীত কোণ $90°$  ⇒  $[[\text{সমকোণী}]]$'],
  lambda: 25 + 144 - 169)

U(14, "BUET'13-14 (MCQ)", r'$1, 2, 3, 4$ দৈর্ঘ্যের সরলরেখা দিয়ে (প্রতিবার তিনটি নিয়ে) কয়টি ত্রিভুজ গঠন করা যাবে?', [
    r'ত্রিভুজের শর্ত: ছোট দুই বাহুর যোগফল বৃহত্তম বাহুর চেয়ে বড়',
    r'$(1,2,3)$: $1+2=3$ ✗;   $(1,2,4)$: $3<4$ ✗;   $(1,3,4)$: $4=4$ ✗;   $(2,3,4)$: $5>4$ ✓',
    r'∴  $[[1]]$ টি'],
  lambda: sum(1 for t in ((1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)) if t[0] + t[1] > t[2]) - 1)

U(14, "BUET'95-96", r'$ΔABC$ এ প্রমাণ কর যে, $\frac{1}{a}sinA+\frac{1}{b}sinB+\frac{1}{c}sinC=\frac{6Δ}{abc}$', [
    r'$Δ=\frac{1}{2}bcsinA$  ⇒  $sinA=\frac{2Δ}{bc}$  ⇒  $\frac{1}{a}sinA=\frac{2Δ}{abc}$',
    r'একইভাবে  $\frac{1}{b}sinB=\frac{2Δ}{abc}$,   $\frac{1}{c}sinC=\frac{2Δ}{abc}$',
    r'বামপক্ষ $=3·\frac{2Δ}{abc}=[[\frac{6Δ}{abc}]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C, a, b, c: sin(A) / a + sin(B) / b + sin(C) / c - 6 * (.5 * b * c * sin(A)) / (a * b * c))(*tri()))

U(14, "RUET'06-07", r'$ΔABC$ এ প্রমাণ কর যে, $a^{2}(sin^{2}B-sin^{2}C)+b^{2}(sin^{2}C-sin^{2}A)+c^{2}(sin^{2}A-sin^{2}B)=0$', [
    r'সাইন সূত্র:  $a=2RsinA$, $b=2RsinB$, $c=2RsinC$',
    r'বামপক্ষ $=4R^{2}\{sin^{2}A(sin^{2}B-sin^{2}C)+sin^{2}B(sin^{2}C-sin^{2}A)+sin^{2}C(sin^{2}A-sin^{2}B)\}$',
    r'বন্ধনী খুললে প্রতিটি পদ ($sin^{2}Asin^{2}B$ ইত্যাদি) একবার $+$ একবার $-$ আসে  ⇒  বামপক্ষ $=[[0]]$'],
  lambda: (lambda A, B, C, a, b, c: a * a * (sin(B) ** 2 - sin(C) ** 2) + b * b * (sin(C) ** 2 - sin(A) ** 2) + c * c * (sin(A) ** 2 - sin(B) ** 2))(*tri()))

U(14, "BUET'00-01; RUET'03-04", r'$ΔABC$ এ প্রমাণ কর যে, (i) $bc\,cos^{2}\frac{A}{2}+ca\,cos^{2}\frac{B}{2}+ab\,cos^{2}\frac{C}{2}=s^{2}$   (ii) $\frac{1}{a}cos^{2}\frac{A}{2}+\frac{1}{b}cos^{2}\frac{B}{2}+\frac{1}{c}cos^{2}\frac{C}{2}=\frac{s^{2}}{abc}$', [
    r'$cos^{2}\frac{A}{2}=\frac{1+cosA}{2}=\frac{2bc+b^{2}+c^{2}-a^{2}}{4bc}=\frac{(b+c)^{2}-a^{2}}{4bc}=\frac{(b+c+a)(b+c-a)}{4bc}=\frac{2s·2(s-a)}{4bc}=\frac{s(s-a)}{bc}$',
    r'(i)  $bc\,cos^{2}\frac{A}{2}=s(s-a)$ ইত্যাদি  ⇒  বামপক্ষ $=s\{3s-(a+b+c)\}=s(3s-2s)=s^{2}$',
    r'(ii)  (i) এর উভয়পক্ষকে $abc$ দিয়ে ভাগ:  $\frac{bc\,cos^{2}\frac{A}{2}}{abc}=\frac{1}{a}cos^{2}\frac{A}{2}$  ⇒  $[[\sum\frac{1}{a}cos^{2}\frac{A}{2}=\frac{s^{2}}{abc}]]$'],
  lambda: (lambda A, B, C, a, b, c: (lambda s: abs(b * c * cos(A / 2) ** 2 + c * a * cos(B / 2) ** 2 + a * b * cos(C / 2) ** 2 - s * s))((a + b + c) / 2))(*tri()))

U(14, "BUET'15-16", r'কোনো ত্রিভুজের দুইটি কোণের কোসাইন তাদের বিপরীত বাহুর ব্যস্তানুপাতিক হলে দেখাও যে, ত্রিভুজটি সমদ্বিবাহু অথবা সমকোণী।', [
    r'ধরি কোণ দুইটি $A$, $B$:  $\frac{cosA}{cosB}=\frac{b}{a}$  ⇒  $acosA=bcosB$  ⇒  $2RsinAcosA=2RsinBcosB$',
    r'⇒  $sin2A=sin2B$  ⇒  $sin2A-sin2B=2cos(A+B)sin(A-B)=0$',
    r'$sin(A-B)=0$ ⇒ $A=B$ (সমদ্বিবাহু);   অথবা $cos(A+B)=0$ ⇒ $A+B=90°$ ⇒ $C=90°$ (সমকোণী)   ⇒   $[[\text{সমদ্বিবাহু অথবা সমকোণী}]]$'],
  lambda: (lambda A: sin(2 * A) - sin(2 * (pi / 2 - A)))(R.uniform(.2, 1.3)))

U(14, "BUET'15-16", r'কোনো ত্রিভুজের দুইটি কোণের কোসাইন তাদের বিপরীত বাহুর ব্যস্তানুপাতিক এবং বৃহত্তম কোণ ক্ষুদ্রতম কোণের দ্বিগুণ হলে বৃহত্তম কোণটি নির্ণয় কর।', [
    r'আগের প্রমাণ থেকে ত্রিভুজটি সমকোণী অথবা সমদ্বিবাহু',
    r'সমকোণী: বৃহত্তম $90°$ ⇒ ক্ষুদ্রতম $45°$ ⇒ কোণগুলো $45°, 45°, 90°$  ⇒  বৃহত্তম $90°$',
    r'সমদ্বিবাহু, সমান কোণ $x$, অপরটি $y$:  $y=2x$ হলে $4x=180°$ ⇒ আবার $45°, 45°, 90°$;   $x=2y$ হলে $5y=180°$ ⇒ $36°, 72°, 72°$',
    r'∴  বৃহত্তম কোণ  $[[90° \text{ অথবা } 72°]]$'],
  lambda: abs(2 * 72 + 36 - 180) + abs(72 - 2 * 36))

U(14, "SUST'25-26; KUET'13-14 (MCQ)", r'$ΔABC$ এ $cosB=sinC-cosA$ হলে কোণগুলোর মধ্যে সম্পর্ক নির্ণয় কর।', [
    r'$cosA+cosB=sinC$ ⇒ $2cos\frac{A+B}{2}cos\frac{A-B}{2}=2sin\frac{C}{2}cos\frac{C}{2}$;   $cos\frac{A+B}{2}=sin\frac{C}{2}$ কেটে:  $cos\frac{A-B}{2}=cos\frac{C}{2}$',
    r'⇒  $A-B=±C$:   $A=B+C$ ⇒ $A=90°$ ⇒ $B+C=\frac{π}{2}$;     $B=A+C$ ⇒ $B=90°$ ⇒ $C+A=\frac{π}{2}$',
    r'∴  $[[B+C=\frac{π}{2}\text{ অথবা } C+A=\frac{π}{2}]]$  (KUET’13-14 এর উত্তর: $B=\frac{π}{2}$)'],
  lambda: (lambda A: abs(cos(pi / 2) - sin(pi / 2 - A) + cos(A)))(R.uniform(.2, 1.3)))

U(14, "IUT'22-23 (MCQ)", r'$ΔABC$ এ $sinA\,cosB=\frac{\sqrt{2}-1}{\sqrt{2}}$ এবং $sinB\,cosA=\frac{1}{\sqrt{2}}$ হলে ত্রিভুজটির প্রকৃতি নির্ণয় কর।', [
    r'যোগ করে:  $sin(A+B)=sinAcosB+cosAsinB=\frac{\sqrt{2}-1+1}{\sqrt{2}}=1$  ⇒  $A+B=90°$ ⇒ $C=90°$',
    r'বিয়োগ করে:  $sin(A-B)=\frac{\sqrt{2}-1-1}{\sqrt{2}}=1-\sqrt{2}\ne 0$  ⇒  $A\ne B$',
    r'∴  ত্রিভুজটি  $[[\text{সমকোণী}]]$ (সমদ্বিবাহু নয়)'],
  lambda: (lambda D: (lambda A, B: abs(sin(A) * cos(B) - (sqrt(2) - 1) / sqrt(2)) + abs(sin(B) * cos(A) - 1 / sqrt(2)))((pi / 2 + D) / 2, (pi / 2 - D) / 2))(asin(1 - sqrt(2))))

U(14, "IUT'20-21 (MCQ)", r'$ΔABC$ এ $(1-\frac{r_{1}}{r_{2}})(1-\frac{r_{1}}{r_{3}})=2$ হলে ($r_{1}, r_{2}, r_{3}$ যথাক্রমে $A, B, C$ এর বিপরীত বহির্বৃত্তের ব্যাসার্ধ) ত্রিভুজটির প্রকৃতি নির্ণয় কর।', [
    r'$r_{1}=\frac{Δ}{s-a}$, $r_{2}=\frac{Δ}{s-b}$, $r_{3}=\frac{Δ}{s-c}$  ⇒  $1-\frac{r_{1}}{r_{2}}=1-\frac{s-b}{s-a}=\frac{b-a}{s-a}$,   $1-\frac{r_{1}}{r_{3}}=\frac{c-a}{s-a}$',
    r'শর্ত:  $(b-a)(c-a)=2(s-a)^{2}=\frac{(b+c-a)^{2}}{2}$  ⇒  $2bc-2ab-2ac+2a^{2}=b^{2}+c^{2}+a^{2}+2bc-2ab-2ac$',
    r'⇒  $a^{2}=b^{2}+c^{2}$  ⇒  $A=90°$  ⇒  $[[\text{সমকোণী}]]$'],
  lambda: (lambda b, c: (lambda a: (lambda s: (1 - (s - b) / (s - a)) * (1 - (s - c) / (s - a)) - 2)((a + b + c) / 2))(sqrt(b * b + c * c)))(R.uniform(1, 3), R.uniform(1, 3)))

DUP(14, "BUET'05-06, 04-05; IUT'10-11  ($cosA=sinB-cosC$ ⇒ সমকোণী)", (20, 2))
DUP(14, "RUET'07-08  ($a\\,sin(\\frac{A}{2}+B)=(b+c)sin\\frac{A}{2}$)", (34, 1))
DUP(14, "CUET'14-15 (MCQ)  ($a^{4}+b^{4}+c^{4}=2c^{2}(a^{2}+b^{2})$ ⇒ $C=45°$ বা $135°$)", (17, 2))

M(14, '9', r'$ΔABC$ এ প্রমাণ কর যে, $a\,sin(B-C)+b\,sin(C-A)+c\,sin(A-B)=0$', [
    r'$a=2RsinA=2Rsin(B+C)$  ⇒  $asin(B-C)=2Rsin(B+C)sin(B-C)=2R(sin^{2}B-sin^{2}C)$',
    r'একইভাবে  $bsin(C-A)=2R(sin^{2}C-sin^{2}A)$,   $csin(A-B)=2R(sin^{2}A-sin^{2}B)$',
    r'যোগ করে:  বামপক্ষ $=2R·0=[[0]]$'],
  lambda: (lambda A, B, C, a, b, c: a * sin(B - C) + b * sin(C - A) + c * sin(A - B))(*tri()))

M(14, '11', r'$ΔABC$ এ প্রমাণ কর যে, $(b+c)cosA+(c+a)cosB+(a+b)cosC=a+b+c$', [
    r'প্রক্ষেপণ সূত্র:  $a=2RsinA=2Rsin(B+C)=2R(sinBcosC+cosBsinC)=bcosC+ccosB$;  একইভাবে $b=ccosA+acosC$, $c=acosB+bcosA$',
    r'বামপক্ষকে সাজিয়ে:  $(bcosC+ccosB)+(ccosA+acosC)+(acosB+bcosA)=[[a+b+c]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C, a, b, c: (b + c) * cos(A) + (c + a) * cos(B) + (a + b) * cos(C) - a - b - c)(*tri()))

M(14, '23', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{b-c}{b+c}=tan\frac{B-C}{2}tan\frac{A}{2}$', [
    r'সাইন সূত্রে:  $\frac{b-c}{b+c}=\frac{sinB-sinC}{sinB+sinC}=\frac{2cos\frac{B+C}{2}sin\frac{B-C}{2}}{2sin\frac{B+C}{2}cos\frac{B-C}{2}}=cot\frac{B+C}{2}tan\frac{B-C}{2}$',
    r'$\frac{B+C}{2}=90°-\frac{A}{2}$ ⇒ $cot\frac{B+C}{2}=tan\frac{A}{2}$   ⇒   $[[\frac{b-c}{b+c}=tan\frac{B-C}{2}tan\frac{A}{2}]]$'],
  lambda: (lambda A, B, C, a, b, c: (b - c) / (b + c) - tan((B - C) / 2) * tan(A / 2))(*tri()))

M(14, '42', r'$ΔABC$ এ $a^{2}, b^{2}, c^{2}$ সমান্তর প্রগমনভুক্ত হলে প্রমাণ কর যে, $cotA, cotB, cotC$ সমান্তর প্রগমনভুক্ত।', [
    r'$cotA=\frac{cosA}{sinA}=\frac{b^{2}+c^{2}-a^{2}}{2bc}·\frac{2R}{a}=\frac{R(b^{2}+c^{2}-a^{2})}{abc}$;  একইভাবে $cotB$, $cotC$',
    r'⇒  $cotA, cotB, cotC$ সমান্তর ⇔ $(b^{2}+c^{2}-a^{2}), (c^{2}+a^{2}-b^{2}), (a^{2}+b^{2}-c^{2})$ সমান্তর',
    r'⇔  $2(c^{2}+a^{2}-b^{2})=(b^{2}+c^{2}-a^{2})+(a^{2}+b^{2}-c^{2})=2b^{2}$  ⇔  $2b^{2}=a^{2}+c^{2}$ — যা দেওয়া আছে  ⇒  $[[\text{প্রমাণিত}]]$'],
  lambda: (lambda a, c: (lambda b: (lambda A, B, C: 2 * cot(B) - cot(A) - cot(C))(side_ang(a, b, c), side_ang(b, c, a), side_ang(c, a, b)))(sqrt((a * a + c * c) / 2)))(R.uniform(2, 3), R.uniform(2, 3)))
