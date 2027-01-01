# -*- coding: utf-8 -*-
# University admission (U) + main-sheet (M) problems, T-01 .. T-05
from math import *
import random
from core import U, M, DUP
R = random.Random(11)
d = radians
sec = lambda x: 1 / cos(x); cosec = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)

# ======================================================= T-01
U(1, "KUET'05-06, 06-07; BUTEX'10-11", r'মান নির্ণয় কর:  (i) $sin930°$   (ii) $cosec(-1125°)$   (iii) $cos690°$   (iv) $cosec1140°$   (v) $cos(990°+θ)$   (vi) $cot(θ-1170°)$', [
    r'(i)  $930°=10×90°+30°$;  $10$ জোড় ⇒ sin ই থাকে;  $930°=720°+210°$ ⇒ ৩য় চতুর্ভাগ, sin ঋণাত্মক  ⇒  $sin930°=-sin30°=-\frac{1}{2}$',
    r'(ii)  $cosec(-1125°)=-cosec1125°$;  $1125°=3×360°+45°$ ⇒ ১ম চতুর্ভাগ  ⇒  $-cosec45°=-\sqrt{2}$',
    r'(iii)  $690°=8×90°-30°$;  ৮ জোড়;  $690°=720°-30°$ ⇒ ৪র্থ চতুর্ভাগ, cos ধনাত্মক  ⇒  $cos30°=\frac{\sqrt{3}}{2}$',
    r'(iv)  $1140°=3×360°+60°$ ⇒ ১ম চতুর্ভাগ  ⇒  $cosec60°=\frac{2}{\sqrt{3}}$',
    r'(v)  $990°+θ=11×90°+θ$;  ১১ বিজোড় ⇒ cos→sin;  $990°+θ=720°+(270°+θ)$ ⇒ ৪র্থ চতুর্ভাগ, cos ধনাত্মক  ⇒  $sinθ$',
    r'(vi)  $cot(θ-1170°)=-cot(1170°-θ)$;  $1170°-θ=13×90°-θ$;  ১৩ বিজোড় ⇒ cot→tan;  $1080°+(90°-θ)$ ⇒ ১ম চতুর্ভাগ  ⇒  $-tanθ$',
    r'∴  $[[-\frac{1}{2},\; -\sqrt{2},\; \frac{\sqrt{3}}{2},\; \frac{2}{\sqrt{3}},\; sinθ,\; -tanθ]]$'],
  lambda: (lambda t: max(abs(sin(d(930)) + .5), abs(1 / sin(d(-1125)) + sqrt(2)), abs(cos(d(690)) - sqrt(3) / 2),
                         abs(1 / sin(d(1140)) - 2 / sqrt(3)), abs(cos(d(990) + t) - sin(t)), abs(cot(t - d(1170)) + tan(t))))(R.uniform(.1, 1.4)))

U(1, "BUET'11-12", r'$tanθ=\frac{5}{12}$ এবং $cosθ$ ধনাত্মক হলে $\frac{sinθ+cos(-θ)}{sec(-θ)+tanθ}$ এর মান নির্ণয় কর।', [
    r'$tanθ>0$, $cosθ>0$  ⇒  $θ$ ১ম চতুর্ভাগে;   $secθ=\sqrt{1+tan^{2}θ}=\sqrt{1+\frac{25}{144}}=\frac{13}{12}$',
    r'$cosθ=\frac{12}{13}$,   $sinθ=tanθ·cosθ=\frac{5}{12}·\frac{12}{13}=\frac{5}{13}$;    $cos(-θ)=cosθ$,  $sec(-θ)=secθ$',
    r'রাশি $=\frac{\frac{5}{13}+\frac{12}{13}}{\frac{13}{12}+\frac{5}{12}}=\frac{17}{13}×\frac{12}{18}=[[\frac{34}{39}]]$'],
  lambda: (lambda t: (sin(t) + cos(-t)) / (sec(-t) + tan(t)) - 34 / 39)(atan(5 / 12)))

U(1, "CKRUET'22-23 (MCQ)", r'$tanθ=\frac{5}{12}$ এবং $cosθ$ ঋণাত্মক হলে $\frac{sinθ+cos(-θ)}{sec(-θ)+tanθ}$ এর মান নির্ণয় কর।', [
    r'$tanθ>0$, $cosθ<0$  ⇒  $θ$ ৩য় চতুর্ভাগে, সেখানে sin ও cos দুটোই ঋণাত্মক',
    r'$secθ=-\sqrt{1+\frac{25}{144}}=-\frac{13}{12}$  ⇒  $cosθ=-\frac{12}{13}$,   $sinθ=tanθ·cosθ=-\frac{5}{13}$',
    r'রাশি $=\frac{sinθ+cosθ}{secθ+tanθ}=\frac{-\frac{5}{13}-\frac{12}{13}}{-\frac{13}{12}+\frac{5}{12}}=\frac{-\frac{17}{13}}{-\frac{8}{12}}=\frac{17}{13}×\frac{12}{8}=[[\frac{51}{26}]]$'],
  lambda: (lambda t: (sin(t) + cos(-t)) / (sec(-t) + tan(t)) - 51 / 26)(pi + atan(5 / 12)))

U(1, "CKRUET'23-24; ঢা. বো. ২২", r'$sinθ=\frac{5}{13}$ এবং $\frac{π}{2}<θ<π$ হলে দেখাও যে, $\frac{tanθ+sec(-θ)}{cotθ+cosec(-θ)}=\frac{3}{10}$', [
    r'২য় চতুর্ভাগে cos ঋণাত্মক:  $cosθ=-\sqrt{1-\frac{25}{169}}=-\frac{12}{13}$  ⇒  $tanθ=-\frac{5}{12}$, $cotθ=-\frac{12}{5}$, $secθ=-\frac{13}{12}$, $cosecθ=\frac{13}{5}$',
    r'$sec(-θ)=secθ$,  $cosec(-θ)=-cosecθ$',
    r'বামপক্ষ $=\frac{-\frac{5}{12}-\frac{13}{12}}{-\frac{12}{5}-\frac{13}{5}}=\frac{-\frac{18}{12}}{-5}=\frac{3}{2}×\frac{1}{5}=[[\frac{3}{10}]]$ = ডানপক্ষ'],
  lambda: (lambda t: (tan(t) + sec(-t)) / (cot(t) + cosec(-t)) - .3)(pi - asin(5 / 13)))

U(1, "BUTEX'13-14 (MCQ)", r'$cos198°+sin432°+tan168°+tan12°$ এর মান নির্ণয় কর।', [
    r'$cos198°=cos(180°+18°)=-cos18°$;     $sin432°=sin(360°+72°)=sin72°=sin(90°-18°)=cos18°$',
    r'$tan168°=tan(180°-12°)=-tan12°$',
    r'রাশি $=-cos18°+cos18°-tan12°+tan12°=[[0]]$'],
  lambda: cos(d(198)) + sin(d(432)) + tan(d(168)) + tan(d(12)))

U(1, "CUET'09-10 (MCQ)", r'$cos^{2}θ=\frac{(a+b)^{2}}{4ab}$ সমীকরণে $a=b$ হলে $θ$ এর মান নির্ণয় কর।', [
    r'$a=b$ বসিয়ে:  $cos^{2}θ=\frac{(2a)^{2}}{4a·a}=\frac{4a^{2}}{4a^{2}}=1$  ⇒  $cosθ=±1$',
    r'⇒  $θ=nπ$;   মুখ্য মান  $[[θ=0°]]$'],
  lambda: cos(0) ** 2 - (2 * 3) ** 2 / (4 * 3 * 3))

U(1, "SUST'25-26 (MCQ)", r'$tan15°+\frac{1}{tan75°}+\frac{1}{tan105°}+tan195°=2a$ হলে $a-\frac{1}{a}$ এর মান নির্ণয় কর।', [
    r'$tan75°=tan(90°-15°)=cot15°$  ⇒  $\frac{1}{tan75°}=tan15°$;     $tan105°=tan(90°+15°)=-cot15°$  ⇒  $\frac{1}{tan105°}=-tan15°$',
    r'$tan195°=tan(180°+15°)=tan15°$   ⇒   $2a=tan15°+tan15°-tan15°+tan15°=2tan15°$  ⇒  $a=tan15°$',
    r'$tan15°=tan(45°-30°)=\frac{1-\frac{1}{\sqrt{3}}}{1+\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}-1}{\sqrt{3}+1}=\frac{(\sqrt{3}-1)^{2}}{2}=2-\sqrt{3}$',
    r'$\frac{1}{a}=\frac{1}{2-\sqrt{3}}=2+\sqrt{3}$   ⇒   $a-\frac{1}{a}=(2-\sqrt{3})-(2+\sqrt{3})=[[-2\sqrt{3}]]$'],
  lambda: (lambda a: a - 1 / a + 2 * sqrt(3))((tan(d(15)) + 1 / tan(d(75)) + 1 / tan(d(105)) + tan(d(195))) / 2))

M(1, '2', r'মান নির্ণয় কর:  $sin780°cos390°-sin330°cos(-300°)$', [
    r'$sin780°=sin(720°+60°)=sin60°=\frac{\sqrt{3}}{2}$;     $cos390°=cos(360°+30°)=\frac{\sqrt{3}}{2}$',
    r'$sin330°=sin(360°-30°)=-\frac{1}{2}$;     $cos(-300°)=cos300°=cos(360°-60°)=\frac{1}{2}$',
    r'রাশি $=\frac{\sqrt{3}}{2}·\frac{\sqrt{3}}{2}-(-\frac{1}{2})·\frac{1}{2}=\frac{3}{4}+\frac{1}{4}=[[1]]$'],
  lambda: sin(d(780)) * cos(d(390)) - sin(d(330)) * cos(d(-300)) - 1)

M(1, '4', r'$cotθ=\frac{3}{4}$ এবং $cosθ$ ঋণাত্মক হলে $\frac{cot(-θ)+cosecθ}{cosθ+sin(-θ)}$ এর মান নির্ণয় কর।', [
    r'$cotθ>0$, $cosθ<0$ ⇒ ৩য় চতুর্ভাগ;   $cosecθ=-\sqrt{1+\frac{9}{16}}=-\frac{5}{4}$ ⇒ $sinθ=-\frac{4}{5}$, $cosθ=cotθ·sinθ=-\frac{3}{5}$',
    r'$cot(-θ)=-cotθ$,  $sin(-θ)=-sinθ$   ⇒   রাশি $=\frac{-cotθ+cosecθ}{cosθ-sinθ}=\frac{-\frac{3}{4}-\frac{5}{4}}{-\frac{3}{5}+\frac{4}{5}}=\frac{-2}{\frac{1}{5}}=[[-10]]$'],
  lambda: (lambda t: (cot(-t) + cosec(t)) / (cos(t) + sin(-t)) + 10)(pi + atan(4 / 3)))

M(1, '9', r'$n$ একটি পূর্ণসংখ্যা হলে $cosec\{\frac{nπ}{2}+(-1)^{n}\frac{π}{6}\}$ এর মান নির্ণয় কর।', [
    r'$n$ জোড়, $n=2m$:  $cosec(mπ+\frac{π}{6})$;   $m$ জোড় হলে $cosec\frac{π}{6}=2$, বিজোড় হলে $cosec(π+\frac{π}{6})=-2$  ⇒  $±2$',
    r'$n$ বিজোড়, $n=2m+1$:  $cosec(mπ+\frac{π}{2}-\frac{π}{6})=cosec(mπ+\frac{π}{3})=±cosec\frac{π}{3}=±\frac{2}{\sqrt{3}}$',
    r'∴  $[[n \text{ জোড় হলে } ±2,\; n \text{ বিজোড় হলে } ±\frac{2}{\sqrt{3}}]]$'],
  lambda: max(abs(abs(cosec(n * pi / 2 + (-1) ** n * pi / 6)) - (2 if n % 2 == 0 else 2 / sqrt(3))) for n in range(-5, 6)))

M(1, '11(i)', r'$ABCD$ চতুর্ভুজের কোণগুলো $A, B, C, D$ হলে দেখাও যে, $cos\frac{1}{2}(A+C)+cos\frac{1}{2}(B+D)=0$', [
    r'চতুর্ভুজে $A+B+C+D=2π$  ⇒  $\frac{1}{2}(B+D)=π-\frac{1}{2}(A+C)$',
    r'$cos\frac{1}{2}(B+D)=cos\{π-\frac{1}{2}(A+C)\}=-cos\frac{1}{2}(A+C)$',
    r'∴  $cos\frac{1}{2}(A+C)+cos\frac{1}{2}(B+D)=[[0]]$'],
  lambda: (lambda A, B, C: cos((A + C) / 2) + cos((B + 2 * pi - A - B - C) / 2))(R.uniform(.3, 2), R.uniform(.3, 2), R.uniform(.3, 2)))

# ======================================================= T-02
U(2, "BUET'13-14", r'$θ=\frac{π}{36}$ হলে $sin^{2}3θ+sin^{2}4θ+sin^{2}5θ+…+sin^{2}15θ$ এর মান নির্ণয় কর।', [
    r'$θ=5°$ ⇒ কোণগুলো $15°, 20°, 25°, …, 75°$ — মোট $15-3+1=13$ টি পদ',
    r'$sin(90°-x)=cosx$ ⇒ $sin^{2}x+sin^{2}(90°-x)=sin^{2}x+cos^{2}x=1$',
    r'জোড়া: $(15°,75°), (20°,70°), (25°,65°), (30°,60°), (35°,55°), (40°,50°)$ — ৬টি জোড়া, প্রতিটির মান $1$;  মাঝের পদ $sin^{2}45°=\frac{1}{2}$',
    r'∴  যোগফল $=6+\frac{1}{2}=[[\frac{13}{2}=6.5]]$'],
  lambda: sum(sin(k * pi / 36) ** 2 for k in range(3, 16)) - 6.5)

U(2, "BUET'11-12", r'$θ=\frac{π}{20}$ হলে $cotθ\,cot3θ\,cot5θ…cot19θ$ এর মান নির্ণয় কর।', [
    r'$θ=9°$ ⇒ কোণগুলো $9°, 27°, 45°, 63°, 81°, 99°, 117°, 135°, 153°, 171°$',
    r'$cot(180°-x)=-cotx$:   $cot171°=-cot9°$,  $cot153°=-cot27°$,  $cot135°=-cot45°$,  $cot117°=-cot63°$,  $cot99°=-cot81°$',
    r'⇒  গুণফল $=(-1)^{5}(cot9°cot27°cot45°cot63°cot81°)^{2}$',
    r'$cot81°=cot(90°-9°)=tan9°$ ⇒ $cot9°cot81°=1$;  একইভাবে $cot27°cot63°=1$;  $cot45°=1$',
    r'∴  গুণফল $=(-1)×1^{2}=[[-1]]$'],
  lambda: prod(1 / tan((2 * k + 1) * pi / 20) for k in range(10)) + 1)

U(2, "BUET'13-14", r'$x^{2}-9x+8=0$ সমীকরণটি $e^{(sin^{2}x+sin^{4}x+sin^{6}x+…∞)ln2}$ দ্বারা সিদ্ধ হলে $\frac{cosx}{sinx+cosx}$ এর মান নির্ণয় কর, যেখানে $0<x<\frac{π}{2}$', [
    r'ঘাতের ধারাটি অসীম গুণোত্তর, প্রথম পদ ও সাধারণ অনুপাত $sin^{2}x$ ($<1$):  $S=\frac{sin^{2}x}{1-sin^{2}x}=\frac{sin^{2}x}{cos^{2}x}=tan^{2}x$',
    r'⇒  $e^{tan^{2}x·ln2}=e^{ln2^{tan^{2}x}}=2^{tan^{2}x}$',
    r'$x^{2}-9x+8=(x-1)(x-8)=0$ এর মূল $1$ ও $8$:   $2^{tan^{2}x}=1$ ⇒ $tanx=0$ (এই ব্যবধিতে অসম্ভব);   $2^{tan^{2}x}=8=2^{3}$ ⇒ $tan^{2}x=3$ ⇒ $tanx=\sqrt{3}$',
    r'$\frac{cosx}{sinx+cosx}=\frac{1}{tanx+1}=\frac{1}{\sqrt{3}+1}=\frac{\sqrt{3}-1}{(\sqrt{3}+1)(\sqrt{3}-1)}=[[\frac{\sqrt{3}-1}{2}]]$'],
  lambda: (lambda x: (lambda y: y * y - 9 * y + 8)(2 ** (tan(x) ** 2)) + abs(cos(x) / (sin(x) + cos(x)) - (sqrt(3) - 1) / 2))(pi / 3))

U(2, "RUET'24-25; BUTEX'12-13 (MCQ)", r'$sin^{2}18°+sin^{2}36°+sin^{2}54°+sin^{2}72°$ এর মান নির্ণয় কর।', [
    r'$sin72°=sin(90°-18°)=cos18°$;    $sin54°=sin(90°-36°)=cos36°$',
    r'রাশি $=(sin^{2}18°+cos^{2}18°)+(sin^{2}36°+cos^{2}36°)=1+1=[[2]]$'],
  lambda: sum(sin(d(x)) ** 2 for x in (18, 36, 54, 72)) - 2)

U(2, "BUET'24-25 (MCQ)", r'$sin^{2}10°+sin^{2}20°+…+sin^{2}90°$ এর মান নির্ণয় কর।', [
    r'মোট ৯টি পদ;  $sin^{2}x+sin^{2}(90°-x)=1$',
    r'জোড়া: $(10°,80°), (20°,70°), (30°,60°), (40°,50°)$ ⇒ $4$;   বাকি $sin^{2}90°=1$',
    r'∴  যোগফল $=4+1=[[5]]$'],
  lambda: sum(sin(d(10 * k)) ** 2 for k in range(1, 10)) - 5)

M(2, '1', r'মান নির্ণয় কর:  $sin^{2}3°+sin^{2}9°+sin^{2}15°+…+sin^{2}177°$', [
    r'কোণগুলো $3°$ থেকে $6°$ করে বাড়ে;  পদসংখ্যা $=\frac{177-3}{6}+1=30$',
    r'$sin(180°-x)=sinx$ ⇒ $sin177°=sin3°$, $sin171°=sin9°$, … ⇒  যোগফল $=2(sin^{2}3°+sin^{2}9°+…+sin^{2}87°)$  (১৫টি পদ)',
    r'বন্ধনীতে $sin^{2}x+sin^{2}(90°-x)=1$:  $(3°,87°), (9°,81°), (15°,75°), (21°,69°), (27°,63°), (33°,57°), (39°,51°)$ — ৭টি জোড়া;  মাঝে $sin^{2}45°=\frac{1}{2}$',
    r'∴  যোগফল $=2(7+\frac{1}{2})=[[15]]$'],
  lambda: sum(sin(d(3 + 6 * k)) ** 2 for k in range(30)) - 15)

M(2, '3(iv)', r'মান নির্ণয় কর:  $cos^{2}\frac{π}{8}+cos^{2}\frac{3π}{8}+cos^{2}\frac{5π}{8}+cos^{2}\frac{7π}{8}$', [
    r'$cos\frac{7π}{8}=cos(π-\frac{π}{8})=-cos\frac{π}{8}$;     $cos\frac{5π}{8}=cos(π-\frac{3π}{8})=-cos\frac{3π}{8}$',
    r'$cos\frac{3π}{8}=cos(\frac{π}{2}-\frac{π}{8})=sin\frac{π}{8}$',
    r'রাশি $=2cos^{2}\frac{π}{8}+2cos^{2}\frac{3π}{8}=2(cos^{2}\frac{π}{8}+sin^{2}\frac{π}{8})=[[2]]$'],
  lambda: sum(cos(k * pi / 8) ** 2 for k in (1, 3, 5, 7)) - 2)

M(2, '7(i)', r'মান নির্ণয় কর:  $sin^{2}\frac{π}{7}+sin^{2}\frac{5π}{14}+sin^{2}\frac{8π}{7}+sin^{2}\frac{9π}{14}$', [
    r'$sin\frac{8π}{7}=sin(π+\frac{π}{7})=-sin\frac{π}{7}$;     $sin\frac{9π}{14}=sin(π-\frac{5π}{14})=sin\frac{5π}{14}$',
    r'$sin\frac{5π}{14}=sin(\frac{π}{2}-\frac{π}{7})=cos\frac{π}{7}$  ($\frac{π}{2}-\frac{π}{7}=\frac{5π}{14}$)',
    r'রাশি $=2sin^{2}\frac{π}{7}+2cos^{2}\frac{π}{7}=[[2]]$'],
  lambda: sin(pi / 7) ** 2 + sin(5 * pi / 14) ** 2 + sin(8 * pi / 7) ** 2 + sin(9 * pi / 14) ** 2 - 2)

M(2, '5(i)', r'দেখাও যে, $tan\frac{π}{20}\,tan\frac{3π}{20}\,tan\frac{5π}{20}\,tan\frac{7π}{20}\,tan\frac{9π}{20}=1$', [
    r'বামপক্ষ $=tan\frac{π}{20}·tan\frac{3π}{20}·tan\frac{π}{4}·tan\frac{10π-3π}{20}·tan\frac{10π-π}{20}$',
    r'$=tan\frac{π}{20}·tan\frac{3π}{20}·1·tan(\frac{π}{2}-\frac{3π}{20})·tan(\frac{π}{2}-\frac{π}{20})$',
    r'$tan(\frac{π}{2}-θ)=cotθ$  ⇒  $=tan\frac{π}{20}·tan\frac{3π}{20}·cot\frac{3π}{20}·cot\frac{π}{20}$',
    r'$tanθ·cotθ=1$  ⇒  $=(tan\frac{π}{20}·cot\frac{π}{20})(tan\frac{3π}{20}·cot\frac{3π}{20})=1×1=[[1]]$ = ডানপক্ষ'],
  lambda: tan(pi/20) * tan(3*pi/20) * tan(5*pi/20) * tan(7*pi/20) * tan(9*pi/20) - 1)

M(2, '৫(ii); বরিশাল ২০০৩', r'দেখাও যে, $cot\frac{π}{20}\,cot\frac{3π}{20}\,cot\frac{5π}{20}\,cot\frac{7π}{20}\,cot\frac{9π}{20}=1$', [
    r'বামপক্ষ $=cot\frac{π}{20}·cot\frac{3π}{20}·cot\frac{π}{4}·cot(\frac{π}{2}-\frac{3π}{20})·cot(\frac{π}{2}-\frac{π}{20})$',
    r'$cot(\frac{π}{2}-θ)=tanθ$,   $cot\frac{π}{4}=1$  ⇒  $=cot\frac{π}{20}·cot\frac{3π}{20}·tan\frac{3π}{20}·tan\frac{π}{20}$',
    r'$=(cot\frac{π}{20}·tan\frac{π}{20})(cot\frac{3π}{20}·tan\frac{3π}{20})=1×1=[[1]]$ = ডানপক্ষ'],
  lambda: cot(pi/20) * cot(3*pi/20) * cot(5*pi/20) * cot(7*pi/20) * cot(9*pi/20) - 1)

# ======================================================= T-03
U(3, "CUET'04-05", r'প্রমাণ কর যে, $tan(y-z)+tan(z-x)+tan(x-y)=tan(x-y)tan(y-z)tan(z-x)$', [
    r'ধরি $α=y-z$, $β=z-x$, $γ=x-y$;  তাহলে $α+β+γ=0$ ⇒ $α+β=-γ$',
    r'$tan(α+β)=tan(-γ)=-tanγ$  ⇒  $\frac{tanα+tanβ}{1-tanαtanβ}=-tanγ$',
    r'⇒  $tanα+tanβ=-tanγ+tanαtanβtanγ$   ⇒   $tanα+tanβ+tanγ=tanαtanβtanγ$',
    r'মান বসিয়ে:  $[[tan(y-z)+tan(z-x)+tan(x-y)=tan(x-y)tan(y-z)tan(z-x)]]$  (প্রমাণিত)'],
  lambda: (lambda x, y, z: tan(y - z) + tan(z - x) + tan(x - y) - tan(x - y) * tan(y - z) * tan(z - x))(R.uniform(0, .7), R.uniform(0, .7), R.uniform(0, .7)))

U(3, "BUET'94-95; KUET'07-08", r'প্রমাণ কর যে, $sinA\,sin(A+30°)+cosA\,sin(A+120°)=\frac{\sqrt{3}}{2}$', [
    r'$sin(A+120°)=sin\{90°+(A+30°)\}=cos(A+30°)$',
    r'বামপক্ষ $=cos(A+30°)cosA+sin(A+30°)sinA$',
    r'$cosXcosY+sinXsinY=cos(X-Y)$ সূত্রে  $X=A+30°$, $Y=A$:   $=cos\{(A+30°)-A\}=cos30°=[[\frac{\sqrt{3}}{2}]]$ = ডানপক্ষ'],
  lambda: (lambda A: sin(A) * sin(A + d(30)) + cos(A) * sin(A + d(120)) - sqrt(3) / 2)(R.uniform(-2, 2)))

U(3, "RUET'10-11; রা. বো. ২৩", r'প্রমাণ কর যে, $\frac{cos25°-sin25°}{cos25°+sin25°}=tan20°$', [
    r'লব ও হরকে $cos25°$ দিয়ে ভাগ করে:  বামপক্ষ $=\frac{1-tan25°}{1+tan25°}$',
    r'$tan45°=1$ বসিয়ে:  $=\frac{tan45°-tan25°}{1+tan45°tan25°}=tan(45°-25°)=[[tan20°]]$ = ডানপক্ষ'],
  lambda: (cos(d(25)) - sin(d(25))) / (cos(d(25)) + sin(d(25))) - tan(d(20)))

U(3, "BIT'95-96; KUET'18-19 (MCQ)", r'দেখাও যে, $cosec(x-y)=\frac{secx\,secy}{tanx-tany}$', [
    r'$tanx-tany=\frac{sinx}{cosx}-\frac{siny}{cosy}=\frac{sinxcosy-cosxsiny}{cosxcosy}=\frac{sin(x-y)}{cosxcosy}$',
    r'ডানপক্ষ $=\frac{1}{cosxcosy}×\frac{cosxcosy}{sin(x-y)}=\frac{1}{sin(x-y)}=[[cosec(x-y)]]$ = বামপক্ষ'],
  lambda: (lambda x, y: cosec(x - y) - sec(x) * sec(y) / (tan(x) - tan(y)))(R.uniform(.8, 1.3), R.uniform(.1, .6)))

U(3, "BUET'24-25 (MCQ)", r'$x$ দ্বিতীয় চতুর্ভাগে অবস্থিত, $sinx=\frac{5}{13}$ এবং $tany=\frac{15}{8}$ হলে $tan(x-y)$ এর মান নির্ণয় কর।', [
    r'২য় চতুর্ভাগে cos ঋণাত্মক:  $cosx=-\sqrt{1-\frac{25}{169}}=-\frac{12}{13}$  ⇒  $tanx=-\frac{5}{12}$',
    r'$tan(x-y)=\frac{tanx-tany}{1+tanxtany}=\frac{-\frac{5}{12}-\frac{15}{8}}{1-\frac{5}{12}·\frac{15}{8}}=\frac{-\frac{10+45}{24}}{\frac{96-75}{96}}=-\frac{55}{24}×\frac{96}{21}=[[-\frac{220}{21}]]$'],
  lambda: tan(pi - asin(5 / 13) - atan(15 / 8)) + 220 / 21)

U(3, "IUT'14-15, 08-09 (MCQ)", r'$sinx\,sin(x+30°)+cosx\,cos(x+30°)$ এর মান নির্ণয় কর।', [
    r'$cosXcosY+sinXsinY=cos(X-Y)$;   $X=x+30°$, $Y=x$',
    r'রাশি $=cos\{(x+30°)-x\}=cos30°=[[\frac{\sqrt{3}}{2}]]$'],
  lambda: (lambda x: sin(x) * sin(x + d(30)) + cos(x) * cos(x + d(30)) - sqrt(3) / 2)(R.uniform(-2, 2)))

U(3, "KUET'11-12 (MCQ)", r'$A+B=\frac{π}{2}$ হলে $cos^{2}A-cos^{2}B$ এর মান নির্ণয় কর।', [
    r'$cos^{2}A-cos^{2}B=(1-sin^{2}A)-(1-sin^{2}B)=sin^{2}B-sin^{2}A$',
    r'$sin(B+A)sin(B-A)=(sinBcosA)^{2}-(cosBsinA)^{2}=sin^{2}B(1-sin^{2}A)-(1-sin^{2}B)sin^{2}A=sin^{2}B-sin^{2}A$',
    r'∴  $cos^{2}A-cos^{2}B=sin(A+B)sin(B-A)=sin\frac{π}{2}·sin(B-A)=[[sin(B-A)]]$'],
  lambda: (lambda A: cos(A) ** 2 - cos(pi / 2 - A) ** 2 - sin(pi / 2 - 2 * A))(R.uniform(0, 1.5)))

U(3, "IUT'18-19 (MCQ)", r'$x=4cos(t+\frac{π}{6})$, $y=2sint$ হলে $x+y$ এর মান নির্ণয় কর।', [
    r'$x=4(cost\,cos\frac{π}{6}-sint\,sin\frac{π}{6})=4(\frac{\sqrt{3}}{2}cost-\frac{1}{2}sint)=2\sqrt{3}cost-2sint$',
    r'$x+y=2\sqrt{3}cost-2sint+2sint=[[2\sqrt{3}cost]]$'],
  lambda: (lambda t: 4 * cos(t + pi / 6) + 2 * sin(t) - 2 * sqrt(3) * cos(t))(R.uniform(0, 6)))

U(3, "BUET'24-25 (MCQ)", r'$sin(A-30°)+sin(150°+A)$ এর মান নির্ণয় কর।', [
    r'$150°+A=180°-(30°-A)$  ⇒  $sin(150°+A)=sin(30°-A)=-sin(A-30°)$',
    r'রাশি $=sin(A-30°)-sin(A-30°)=[[0]]$'],
  lambda: (lambda A: sin(A - d(30)) + sin(d(150) + A))(R.uniform(-3, 3)))

DUP(3, "BUET'03-04  ($tan70°=tan20°+2tan50°$)", (47, 0))
DUP(3, "KUET'04-05  ($tan33°+tan12°+tan33°tan12°=1$)", (12, 0))
DUP(3, "DU'23-24  ($tan75°$)", (5, 0))

M(3, '3', r'$A$ ও $B$ ধনাত্মক সূক্ষ্মকোণ, $sinA=\frac{3}{5}$ এবং $cosB=\frac{12}{13}$ হলে $sin(A-B)$ ও $cos(A+B)$ এর মান নির্ণয় কর।', [
    r'সূক্ষ্মকোণ ⇒ সব অনুপাত ধনাত্মক:  $cosA=\sqrt{1-\frac{9}{25}}=\frac{4}{5}$,   $sinB=\sqrt{1-\frac{144}{169}}=\frac{5}{13}$',
    r'$sin(A-B)=sinAcosB-cosAsinB=\frac{3}{5}·\frac{12}{13}-\frac{4}{5}·\frac{5}{13}=\frac{36-20}{65}=\frac{16}{65}$',
    r'$cos(A+B)=cosAcosB-sinAsinB=\frac{4}{5}·\frac{12}{13}-\frac{3}{5}·\frac{5}{13}=\frac{48-15}{65}=\frac{33}{65}$',
    r'∴  $[[sin(A-B)=\frac{16}{65},\; cos(A+B)=\frac{33}{65}]]$'],
  lambda: (lambda A, B: abs(sin(A - B) - 16 / 65) + abs(cos(A + B) - 33 / 65))(asin(.6), acos(12 / 13)))

M(3, '8(i)', r'মান নির্ণয় কর:  $sin28°32′\,sin88°32′+sin61°28′\,sin1°28′$', [
    r'$28°32′+61°28′=90°$ ⇒ $sin61°28′=cos28°32′$;     $88°32′+1°28′=90°$ ⇒ $sin88°32′=cos1°28′$',
    r'রাশি $=sin28°32′cos1°28′+cos28°32′sin1°28′=sin(28°32′+1°28′)=sin30°=[[\frac{1}{2}]]$'],
  lambda: (lambda a, b, c, e: sin(a) * sin(b) + sin(c) * sin(e) - .5)(d(28 + 32 / 60), d(88 + 32 / 60), d(61 + 28 / 60), d(1 + 28 / 60)))

M(3, '20', r'প্রমাণ কর যে, $cot(A+15°)-tan(A-15°)=\frac{4cos2A}{2sin2A+1}$', [
    r'বামপক্ষ $=\frac{cos(A+15°)}{sin(A+15°)}-\frac{sin(A-15°)}{cos(A-15°)}=\frac{cos(A+15°)cos(A-15°)-sin(A+15°)sin(A-15°)}{sin(A+15°)cos(A-15°)}$',
    r'লব $=cos\{(A+15°)+(A-15°)\}=cos2A$',
    r'হর:  $2sinXcosY=sin(X+Y)+sin(X-Y)$ ⇒ $2sin(A+15°)cos(A-15°)=sin2A+sin30°=sin2A+\frac{1}{2}$  ⇒  হর $=\frac{2sin2A+1}{4}$',
    r'∴  বামপক্ষ $=\frac{cos2A}{\frac{2sin2A+1}{4}}=[[\frac{4cos2A}{2sin2A+1}]]$ = ডানপক্ষ'],
  lambda: (lambda A: cot(A + d(15)) - tan(A - d(15)) - 4 * cos(2 * A) / (2 * sin(2 * A) + 1))(R.uniform(.3, 1.2)))

M(3, '28', r'প্রমাণ কর যে, $\frac{sin(B-C)}{cosBcosC}+\frac{sin(C-A)}{cosCcosA}+\frac{sin(A-B)}{cosAcosB}=0$', [
    r'$\frac{sin(B-C)}{cosBcosC}=\frac{sinBcosC-cosBsinC}{cosBcosC}=\frac{sinB}{cosB}-\frac{sinC}{cosC}=tanB-tanC$',
    r'একইভাবে  $\frac{sin(C-A)}{cosCcosA}=tanC-tanA$,   $\frac{sin(A-B)}{cosAcosB}=tanA-tanB$',
    r'বামপক্ষ $=(tanB-tanC)+(tanC-tanA)+(tanA-tanB)=[[0]]$ = ডানপক্ষ'],
  lambda: (lambda A, B, C: sin(B - C) / cos(B) / cos(C) + sin(C - A) / cos(C) / cos(A) + sin(A - B) / cos(A) / cos(B))(R.uniform(0, 1.4), R.uniform(0, 1.4), R.uniform(0, 1.4)))

# ======================================================= T-04
U(4, "RU'15-16, 12-13; DU'14-15, 02-03; JU'09-10", r'$sin65°+cos65°$ এর মান নির্ণয় কর।', [
    r'$cos65°=cos(90°-25°)=sin25°$  ⇒  রাশি $=sin65°+sin25°$',
    r'$sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$:   $=2sin45°cos20°=2·\frac{1}{\sqrt{2}}cos20°=[[\sqrt{2}cos20°]]$'],
  lambda: sin(d(65)) + cos(d(65)) - sqrt(2) * cos(d(20)))

U(4, "KUET'06-07; সি. বো. ২৫", r'প্রমাণ কর যে, $sin27°+cos27°=\sqrt{2}cos18°$', [
    r'$cos27°=cos(90°-63°)=sin63°$  ⇒  বামপক্ষ $=sin27°+sin63°$',
    r'$=2sin\frac{27°+63°}{2}cos\frac{63°-27°}{2}=2sin45°cos18°=2·\frac{1}{\sqrt{2}}cos18°=[[\sqrt{2}cos18°]]$ = ডানপক্ষ'],
  lambda: sin(d(27)) + cos(d(27)) - sqrt(2) * cos(d(18)))

U(4, "RUET'13-14; BUET'24-25 (MCQ); কু. বো. ২২", r'প্রমাণ কর যে, $sin18°+cos18°=\sqrt{2}cos27°$', [
    r'$cos18°=cos(90°-72°)=sin72°$  ⇒  বামপক্ষ $=sin18°+sin72°$',
    r'$=2sin\frac{18°+72°}{2}cos\frac{72°-18°}{2}=2sin45°cos27°=[[\sqrt{2}cos27°]]$ = ডানপক্ষ'],
  lambda: sin(d(18)) + cos(d(18)) - sqrt(2) * cos(d(27)))

U(4, "RUET'10-11 (MCQ)", r'$\frac{cos27°-cos63°}{cos27°+cos63°}$ এর মান নির্ণয় কর।', [
    r'লব:  $cosC-cosD=2sin\frac{C+D}{2}sin\frac{D-C}{2}=2sin45°sin18°$',
    r'হর:  $cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}=2cos45°cos(-18°)=2cos45°cos18°$',
    r'রাশি $=\frac{sin45°}{cos45°}·\frac{sin18°}{cos18°}=tan45°tan18°=[[tan18°]]$'],
  lambda: (cos(d(27)) - cos(d(63))) / (cos(d(27)) + cos(d(63))) - tan(d(18)))

U(4, "BUET'98-99; ঢা. বো. ১৬", r'প্রমাণ কর যে, $tan\frac{45°+θ}{2}\,tan\frac{45°-θ}{2}=\frac{\sqrt{2}cosθ-1}{\sqrt{2}cosθ+1}$', [
    r'ধরি $X=\frac{45°+θ}{2}$, $Y=\frac{45°-θ}{2}$;  তাহলে $X+Y=45°$, $X-Y=θ$',
    r'$tanXtanY=\frac{sinXsinY}{cosXcosY}=\frac{2sinXsinY}{2cosXcosY}=\frac{cos(X-Y)-cos(X+Y)}{cos(X-Y)+cos(X+Y)}$',
    r'$=\frac{cosθ-cos45°}{cosθ+cos45°}=\frac{cosθ-\frac{1}{\sqrt{2}}}{cosθ+\frac{1}{\sqrt{2}}}$;   লব-হরকে $\sqrt{2}$ দিয়ে গুণ করে  $=[[\frac{\sqrt{2}cosθ-1}{\sqrt{2}cosθ+1}]]$ = ডানপক্ষ'],
  lambda: (lambda t: tan((d(45) + t) / 2) * tan((d(45) - t) / 2) - (sqrt(2) * cos(t) - 1) / (sqrt(2) * cos(t) + 1))(R.uniform(-.6, .6)))

U(4, "CUET'14-15 (MCQ)", r'$A$ সূক্ষ্মকোণ হলে $A$ এর কোন মানের জন্য $cosA\,sin(A-\frac{π}{6})$ এর মান বৃহত্তম হবে?', [
    r'$2sinXcosY=sin(X+Y)+sin(X-Y)$;   $X=A-\frac{π}{6}$, $Y=A$',
    r'$2cosAsin(A-\frac{π}{6})=sin(2A-\frac{π}{6})+sin(-\frac{π}{6})=sin(2A-\frac{π}{6})-\frac{1}{2}$',
    r'বৃহত্তম মান তখন যখন $sin(2A-\frac{π}{6})=1$ ⇒ $2A-\frac{π}{6}=\frac{π}{2}$ ⇒ $2A=\frac{2π}{3}$ ⇒ $[[A=\frac{π}{3}]]$  (তখন বৃহত্তম মান $\frac{1}{4}$)'],
  lambda: (lambda f: max(f(x / 1000) for x in range(1, 1571)) - f(pi / 3))(lambda A: cos(A) * sin(A - pi / 6)))

U(4, "IUT'11-12 (MCQ)", r'$2cos\frac{π}{13}cos\frac{9π}{13}+cos\frac{3π}{13}+cos\frac{5π}{13}$ এর মান নির্ণয় কর।', [
    r'$2cosAcosB=cos(A+B)+cos(A-B)$:   $2cos\frac{π}{13}cos\frac{9π}{13}=cos\frac{10π}{13}+cos\frac{8π}{13}$',
    r'$cos\frac{10π}{13}=cos(π-\frac{3π}{13})=-cos\frac{3π}{13}$;     $cos\frac{8π}{13}=cos(π-\frac{5π}{13})=-cos\frac{5π}{13}$',
    r'রাশি $=-cos\frac{3π}{13}-cos\frac{5π}{13}+cos\frac{3π}{13}+cos\frac{5π}{13}=[[0]]$'],
  lambda: 2 * cos(pi / 13) * cos(9 * pi / 13) + cos(3 * pi / 13) + cos(5 * pi / 13))

DUP(4, "JnU'10-11; DU'04-05; CU'14-15  ($\\frac{sin75°+sin15°}{sin75°-sin15°}$)", (20, 0))

M(4, '5', r'প্রমাণ কর যে, $cos70°-cos10°+sin40°=0$', [
    r'$cosC-cosD=2sin\frac{C+D}{2}sin\frac{D-C}{2}$:   $cos70°-cos10°=2sin40°sin(-30°)=-2sin40°·\frac{1}{2}=-sin40°$',
    r'বামপক্ষ $=-sin40°+sin40°=[[0]]$ = ডানপক্ষ'],
  lambda: cos(d(70)) - cos(d(10)) + sin(d(40)))

M(4, '14', r'প্রমাণ কর যে, $\frac{sinα+sin3α+sin5α}{cosα+cos3α+cos5α}=tan3α$', [
    r'$sin5α+sinα=2sin3αcos2α$;    $cos5α+cosα=2cos3αcos2α$',
    r'লব $=2sin3αcos2α+sin3α=sin3α(2cos2α+1)$;    হর $=2cos3αcos2α+cos3α=cos3α(2cos2α+1)$',
    r'বামপক্ষ $=\frac{sin3α(2cos2α+1)}{cos3α(2cos2α+1)}=[[tan3α]]$ = ডানপক্ষ'],
  lambda: (lambda a: (sin(a) + sin(3 * a) + sin(5 * a)) / (cos(a) + cos(3 * a) + cos(5 * a)) - tan(3 * a))(R.uniform(.05, .25)))

M(4, '16', r'প্রমাণ কর যে, $\frac{sinθ+sin5θ+sin9θ+sin13θ}{cosθ+cos5θ+cos9θ+cos13θ}=tan7θ$', [
    r'$sin13θ+sinθ=2sin7θcos6θ$,   $sin9θ+sin5θ=2sin7θcos2θ$  ⇒  লব $=2sin7θ(cos6θ+cos2θ)$',
    r'$cos13θ+cosθ=2cos7θcos6θ$,   $cos9θ+cos5θ=2cos7θcos2θ$  ⇒  হর $=2cos7θ(cos6θ+cos2θ)$',
    r'বামপক্ষ $=\frac{2sin7θ(cos6θ+cos2θ)}{2cos7θ(cos6θ+cos2θ)}=[[tan7θ]]$ = ডানপক্ষ'],
  lambda: (lambda t: sum(sin(k * t) for k in (1, 5, 9, 13)) / sum(cos(k * t) for k in (1, 5, 9, 13)) - tan(7 * t))(R.uniform(.02, .1)))

M(4, '18', r'প্রমাণ কর যে, $sin(α+β+γ)+sin(α-β-γ)+sin(α+β-γ)+sin(α-β+γ)=4sinαcosβcosγ$', [
    r'প্রথম জোড়া:  $sin(α+β+γ)+sin(α-β-γ)=2sinα\,cos(β+γ)$  (অর্ধযোগ $α$, অর্ধবিয়োগ $β+γ$)',
    r'দ্বিতীয় জোড়া:  $sin(α+β-γ)+sin(α-β+γ)=2sinα\,cos(β-γ)$',
    r'বামপক্ষ $=2sinα\{cos(β+γ)+cos(β-γ)\}=2sinα·2cosβcosγ=[[4sinαcosβcosγ]]$ = ডানপক্ষ'],
  lambda: (lambda a, b, g: sin(a + b + g) + sin(a - b - g) + sin(a + b - g) + sin(a - b + g) - 4 * sin(a) * cos(b) * cos(g))(R.uniform(-2, 2), R.uniform(-2, 2), R.uniform(-2, 2)))

# ======================================================= T-05
U(5, "KUET'03-04; BIT'01-02", r'$θ+φ=α$ এবং $tanθ=k\,tanφ$ হলে দেখাও যে, $sin(θ-φ)=\frac{k-1}{k+1}sinα$', [
    r'$\frac{tanθ}{tanφ}=k$  ⇒  $\frac{sinθcosφ}{cosθsinφ}=\frac{k}{1}$',
    r'যোজন-বিয়োজন:  $\frac{sinθcosφ-cosθsinφ}{sinθcosφ+cosθsinφ}=\frac{k-1}{k+1}$  ⇒  $\frac{sin(θ-φ)}{sin(θ+φ)}=\frac{k-1}{k+1}$',
    r'$θ+φ=α$ বসিয়ে:  $[[sin(θ-φ)=\frac{k-1}{k+1}sinα]]$  (দেখানো হলো)'],
  lambda: (lambda t, f: (lambda k: sin(t - f) - (k - 1) / (k + 1) * sin(t + f))(tan(t) / tan(f)))(R.uniform(.2, 1.3), R.uniform(.2, 1.3)))

U(5, "RUET'10-11", r'$A+B=\frac{π}{4}$ হলে দেখাও যে, $(1+tanA)(1+tanB)=2$', [
    r'$tan(A+B)=tan\frac{π}{4}=1$  ⇒  $\frac{tanA+tanB}{1-tanAtanB}=1$  ⇒  $tanA+tanB=1-tanAtanB$',
    r'$(1+tanA)(1+tanB)=1+(tanA+tanB)+tanAtanB=1+(1-tanAtanB)+tanAtanB=[[2]]$'],
  lambda: (lambda A: (1 + tan(A)) * (1 + tan(pi / 4 - A)) - 2)(R.uniform(-.5, 1.2)))

U(5, "BUET'02-03; RUET'18-19", r'$sinx+siny=1$ এবং $cosx+cosy=0$ হলে প্রমাণ কর যে, $x+y=π$', [
    r'$2sin\frac{x+y}{2}cos\frac{x-y}{2}=1$  … (i);      $2cos\frac{x+y}{2}cos\frac{x-y}{2}=0$  … (ii)',
    r'(i) থেকে $cos\frac{x-y}{2}\ne 0$;  তাই (ii) থেকে  $cos\frac{x+y}{2}=0$',
    r'⇒  $\frac{x+y}{2}=\frac{π}{2}$  (মুখ্য মান)   ⇒   $[[x+y=π]]$'],
  lambda: (lambda x: abs(sin(x) + sin(pi - x) - 1) + abs(cos(x) + cos(pi - x)))(asin(.5)))

U(5, "KUET'12-13, 10-11; দি. বো. ১৬", r'$tanα+tanβ=b$, $cotα+cotβ=a$ এবং $α+β=θ$ হলে প্রমাণ কর যে, $(a-b)tanθ=ab$', [
    r'$a=\frac{1}{tanα}+\frac{1}{tanβ}=\frac{tanα+tanβ}{tanαtanβ}=\frac{b}{tanαtanβ}$  ⇒  $tanαtanβ=\frac{b}{a}$',
    r'$tanθ=tan(α+β)=\frac{tanα+tanβ}{1-tanαtanβ}=\frac{b}{1-\frac{b}{a}}=\frac{ab}{a-b}$',
    r'∴  $[[(a-b)tanθ=ab]]$  (প্রমাণিত)'],
  lambda: (lambda x, y: (lambda b, a: (a - b) * tan(x + y) - a * b)(tan(x) + tan(y), cot(x) + cot(y)))(R.uniform(.1, .7), R.uniform(.1, .7)))

U(5, "CUET'24-25; কু. বো. ০৮", r'$a\,cosα+b\,sinα=a\,cosβ+b\,sinβ$  ($α\ne β$) হলে দেখাও যে, $cos(α+β)=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$', [
    r'$a(cosα-cosβ)=b(sinβ-sinα)$',
    r'$cosα-cosβ=-2sin\frac{α+β}{2}sin\frac{α-β}{2}$;    $sinβ-sinα=2cos\frac{α+β}{2}sin\frac{β-α}{2}=-2cos\frac{α+β}{2}sin\frac{α-β}{2}$',
    r'$α\ne β$ বলে $sin\frac{α-β}{2}\ne 0$ কেটে:  $a\,sin\frac{α+β}{2}=b\,cos\frac{α+β}{2}$  ⇒  $tan\frac{α+β}{2}=\frac{b}{a}$',
    r'$cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$'],
  lambda: (lambda a, b, al: (lambda be: abs(a * cos(al) + b * sin(al) - a * cos(be) - b * sin(be)) + abs(cos(al + be) - (a * a - b * b) / (a * a + b * b)))(2 * atan(b / a) - al))(R.uniform(1, 3), R.uniform(1, 3), R.uniform(0, 1)))

U(5, "BUET'97-98", r'$sinx=m\,siny$ হলে দেখাও যে, $tan\frac{1}{2}(x-y)=\frac{m-1}{m+1}tan\frac{1}{2}(x+y)$', [
    r'$\frac{sinx}{siny}=\frac{m}{1}$  ⇒ যোজন-বিয়োজন:  $\frac{sinx-siny}{sinx+siny}=\frac{m-1}{m+1}$',
    r'$\frac{2cos\frac{x+y}{2}sin\frac{x-y}{2}}{2sin\frac{x+y}{2}cos\frac{x-y}{2}}=\frac{m-1}{m+1}$  ⇒  $cot\frac{x+y}{2}\,tan\frac{x-y}{2}=\frac{m-1}{m+1}$',
    r'∴  $[[tan\frac{1}{2}(x-y)=\frac{m-1}{m+1}tan\frac{1}{2}(x+y)]]$'],
  lambda: (lambda x, y: (lambda m: tan((x - y) / 2) - (m - 1) / (m + 1) * tan((x + y) / 2))(sin(x) / sin(y)))(R.uniform(.2, 1.4), R.uniform(.2, 1.4)))

U(5, "KUET'15-16 (MCQ)", r'$cos(A+B)sin(C+D)=cos(A-B)sin(C-D)$ হলে $tanD$ এর মান নির্ণয় কর।', [
    r'$\frac{cos(A+B)}{cos(A-B)}=\frac{sin(C-D)}{sin(C+D)}$;   যোজন-বিয়োজন:  $\frac{cos(A+B)+cos(A-B)}{cos(A+B)-cos(A-B)}=\frac{sin(C-D)+sin(C+D)}{sin(C-D)-sin(C+D)}$',
    r'$\frac{2cosAcosB}{-2sinAsinB}=\frac{2sinCcosD}{-2cosCsinD}$  ⇒  $cotAcotB=tanCcotD$',
    r'⇒  $\frac{1}{tanAtanB}=\frac{tanC}{tanD}$   ⇒   $[[tanD=tanA\,tanB\,tanC]]$'],
  lambda: (lambda A, B, C: (lambda D: cos(A + B) * sin(C + D) - cos(A - B) * sin(C - D))(atan(tan(A) * tan(B) * tan(C))))(R.uniform(.1, 1.2), R.uniform(.1, 1.2), R.uniform(.1, 1.2)))

U(5, "CUET'14-15 (MCQ)", r'$sinα+sinβ=a$ এবং $cosα+cosβ=b$ হলে $cos(α-β)$ এর মান নির্ণয় কর।', [
    r'বর্গ করে যোগ:  $a^{2}+b^{2}=(sin^{2}α+cos^{2}α)+(sin^{2}β+cos^{2}β)+2(cosαcosβ+sinαsinβ)$',
    r'$=1+1+2cos(α-β)$   ⇒   $[[cos(α-β)=\frac{a^{2}+b^{2}-2}{2}]]$'],
  lambda: (lambda x, y: cos(x - y) - ((sin(x) + sin(y)) ** 2 + (cos(x) + cos(y)) ** 2 - 2) / 2)(R.uniform(-3, 3), R.uniform(-3, 3)))

U(5, "BUTEX'15-16; KUET'12-13 (MCQ)", r'$tanα-tanβ=p$, $cotβ-cotα=q$ এবং $α-β=θ$ হলে $cotθ$ এর মান নির্ণয় কর।', [
    r'$q=\frac{1}{tanβ}-\frac{1}{tanα}=\frac{tanα-tanβ}{tanαtanβ}=\frac{p}{tanαtanβ}$  ⇒  $tanαtanβ=\frac{p}{q}$',
    r'$cotθ=\frac{1}{tan(α-β)}=\frac{1+tanαtanβ}{tanα-tanβ}=\frac{1+\frac{p}{q}}{p}=[[\frac{1}{p}+\frac{1}{q}]]$'],
  lambda: (lambda x, y: (lambda p, q: cot(x - y) - 1 / p - 1 / q)(tan(x) - tan(y), cot(y) - cot(x)))(R.uniform(.8, 1.4), R.uniform(.1, .6)))

U(5, "BUET'24-25 (MCQ)", r'$m(tanx\,tany)=n(tanx+tany)$ এবং $tan(x+y)=p$ হলে $tanx\,tany$ এর মান নির্ণয় কর।', [
    r'ধরি $P=tanx\,tany$;   শর্ত থেকে $tanx+tany=\frac{mP}{n}$',
    r'$p=tan(x+y)=\frac{tanx+tany}{1-tanxtany}=\frac{\frac{mP}{n}}{1-P}$  ⇒  $np(1-P)=mP$',
    r'⇒  $np=P(m+np)$   ⇒   $[[tanx\,tany=\frac{np}{m+np}]]$'],
  lambda: (lambda x, y, m: (lambda P, S: (lambda n, p: P - n * p / (m + n * p))(m * P / S, tan(x + y)))(tan(x) * tan(y), tan(x) + tan(y)))(R.uniform(.1, .6), R.uniform(.1, .6), R.uniform(1, 3)))

DUP(5, "BUET'16-17  ($sin\\frac{1}{2}(x-y)=±\\frac{1}{2}\\sqrt{4-a^{2}-b^{2}}$)", (40, 2))
DUP(5, "KUET'11-12, 10-11 (MCQ)  ($cos(x+y)=\\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$)", (15, 1))
DUP(5, "BUET'19-20; KUET'11-12, 09-10  ($cos(α+β)=\\frac{b^{2}-a^{2}}{b^{2}+a^{2}}$)", (50, 1))
DUP(5, "BUTEX'14-15 (MCQ)  ($sinA+cosA=sinB+cosB$ ⇒ $A+B=\\frac{π}{2}$)", (44, 1))

M(5, '6', r'$a\,sin(x+θ)=b\,sin(x-θ)$ হলে দেখাও যে, $(a+b)tanθ+(a-b)tanx=0$', [
    r'বিস্তার করে:  $a(sinxcosθ+cosxsinθ)=b(sinxcosθ-cosxsinθ)$',
    r'উভয়পক্ষকে $cosx\,cosθ$ দিয়ে ভাগ:  $a(tanx+tanθ)=b(tanx-tanθ)$',
    r'⇒  $atanx-btanx+atanθ+btanθ=0$   ⇒   $[[(a+b)tanθ+(a-b)tanx=0]]$'],
  lambda: (lambda x, t, a: (lambda b: (a + b) * tan(t) + (a - b) * tan(x))(a * sin(x + t) / sin(x - t)))(R.uniform(.8, 1.4), R.uniform(.1, .5), R.uniform(1, 3)))

M(5, '10', r'$sinθ=k\,cos(θ-α)$ হলে দেখাও যে, $cotθ=\frac{1-k\,sinα}{k\,cosα}$', [
    r'$sinθ=k(cosθcosα+sinθsinα)$  ⇒  $sinθ-ksinθsinα=kcosθcosα$',
    r'⇒  $sinθ(1-ksinα)=kcosθcosα$   ⇒   $[[cotθ=\frac{cosθ}{sinθ}=\frac{1-k\,sinα}{k\,cosα}]]$'],
  lambda: (lambda t, a: (lambda k: cot(t) - (1 - k * sin(a)) / (k * cos(a)))(sin(t) / cos(t - a)))(R.uniform(.3, 1.3), R.uniform(.1, 1)))

M(5, '14', r'$tanβ=\frac{2sinα\,sinγ}{sin(α+γ)}$ হলে দেখাও যে, $cotα+cotγ=2cotβ$', [
    r'$cotβ=\frac{sin(α+γ)}{2sinαsinγ}=\frac{sinαcosγ+cosαsinγ}{2sinαsinγ}$',
    r'$=\frac{1}{2}(\frac{cosγ}{sinγ}+\frac{cosα}{sinα})=\frac{1}{2}(cotγ+cotα)$   ⇒   $[[cotα+cotγ=2cotβ]]$'],
  lambda: (lambda a, g: (lambda b: cot(a) + cot(g) - 2 * cot(b))(atan(2 * sin(a) * sin(g) / sin(a + g))))(R.uniform(.2, 1.3), R.uniform(.2, 1.3)))

M(5, '36', r'$sinA=\frac{1}{\sqrt{2}}$ এবং $sinB=\frac{1}{\sqrt{3}}$ হলে দেখাও যে, $tan\frac{A+B}{2}\,cot\frac{A-B}{2}=5+2\sqrt{6}$', [
    r'$\frac{sinA+sinB}{sinA-sinB}=\frac{2sin\frac{A+B}{2}cos\frac{A-B}{2}}{2cos\frac{A+B}{2}sin\frac{A-B}{2}}=tan\frac{A+B}{2}cot\frac{A-B}{2}$',
    r'$\frac{sinA+sinB}{sinA-sinB}=\frac{\frac{1}{\sqrt{2}}+\frac{1}{\sqrt{3}}}{\frac{1}{\sqrt{2}}-\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}+\sqrt{2}}{\sqrt{3}-\sqrt{2}}$  (লব-হরকে $\sqrt{6}$ দিয়ে গুণ করে)',
    r'$=\frac{(\sqrt{3}+\sqrt{2})^{2}}{3-2}=3+2+2\sqrt{6}=[[5+2\sqrt{6}]]$'],
  lambda: (lambda A, B: tan((A + B) / 2) / tan((A - B) / 2) - 5 - 2 * sqrt(6))(pi / 4, asin(1 / sqrt(3))))
