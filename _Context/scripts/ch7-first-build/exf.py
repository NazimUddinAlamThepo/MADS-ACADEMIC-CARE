# -*- coding: utf-8 -*-
# Split multi-part problems so each part sits under its own Case (no math removed: every part kept with full steps)
from math import sin, cos, tan, sqrt, radians as rd, pi
import random as R
import exa, exb, exc, exd
from core import X
from exd import A, NK, mx

_s1 = X[1][0][1]        # T1 X0 tag (KUET/BUTEX)
_s2 = X[2][int(NK['t2w3'][1:])][1]
REMOVED = {(1, 0), (2, int(NK['t2w3'][1:]))}

A(1, 'sp1a', _s1, r'মান নির্ণয় কর:  (i) $sin930°$   (ii) $cosec(-1125°)$   (iii) $cos690°$   (iv) $cosec1140°$', [
    r'(i)  $930°=10×90°+30°$;  $10$ জোড় ⇒ sin ই থাকে;  $930°=720°+210°$ ⇒ ৩য় চতুর্ভাগ, sin ঋণাত্মক  ⇒  $sin930°=-sin30°=-\frac{1}{2}$',
    r'(ii)  $cosec(-1125°)=-cosec1125°$;  $1125°=3×360°+45°$ ⇒ ১ম চতুর্ভাগ  ⇒  $-cosec45°=-\sqrt{2}$',
    r'(iii)  $690°=8×90°-30°$;  ৮ জোড়;  $690°=720°-30°$ ⇒ ৪র্থ চতুর্ভাগ, cos ধনাত্মক  ⇒  $cos30°=\frac{\sqrt{3}}{2}$',
    r'(iv)  $1140°=3×360°+60°$ ⇒ ১ম চতুর্ভাগ  ⇒  $cosec60°=\frac{2}{\sqrt{3}}$',
    r'∴  $[[-\frac{1}{2},\; -\sqrt{2},\; \frac{\sqrt{3}}{2},\; \frac{2}{\sqrt{3}}]]$'],
  lambda: mx(sin(rd(930)) + .5, 1 / sin(rd(-1125)) + sqrt(2), cos(rd(690)) - sqrt(3) / 2, 1 / sin(rd(1140)) - 2 / sqrt(3)))

def _c1b():
    t = R.uniform(.1, 1.4)
    return mx(cos(rd(990) + t) - sin(t), 1 / tan(t - rd(1170)) + tan(t))
A(1, 'sp1b', _s1, r'মান নির্ণয় কর:  (i) $cos(990°+θ)$   (ii) $cot(θ-1170°)$', [
    r'(i)  $990°+θ=11×90°+θ$;  ১১ বিজোড় ⇒ cos→sin;  $990°+θ=720°+(270°+θ)$ ⇒ ৪র্থ চতুর্ভাগ, cos ধনাত্মক  ⇒  $cos(990°+θ)=sinθ$',
    r'(ii)  $cot(θ-1170°)=-cot(1170°-θ)$;  $1170°-θ=13×90°-θ$;  ১৩ বিজোড় ⇒ cot→tan;  $1170°-θ=1080°+(90°-θ)$ ⇒ ১ম চতুর্ভাগ, cot ধনাত্মক',
    r'⇒  $cot(1170°-θ)=tanθ$   ⇒   $cot(θ-1170°)=-tanθ$',
    r'∴  $[[sinθ,\; -tanθ]]$'], _c1b)

A(2, 'sp2i', _s2, r'মান নির্ণয় কর:  $cos^{2}25°+cos^{2}35°+cos^{2}45°+cos^{2}55°+cos^{2}65°$', [
    r'মূল সূত্র:  $cos(90°-x)=sinx$,   $sin^{2}x+cos^{2}x=1$',
    r'প্রথম ও শেষ পদের কোণের যোগফল $25°+65°=90°$;  পদসংখ্যা ৫ (বিজোড়) ⇒ মাঝের পদ $cos^{2}45°$ একা থাকে',
    r'$cos65°=cos(90°-25°)=sin25°$,   $cos55°=cos(90°-35°)=sin35°$',
    r'রাশি $=(cos^{2}25°+sin^{2}25°)+(cos^{2}35°+sin^{2}35°)+cos^{2}45°=1+1+\frac{1}{2}=[[\frac{5}{2}]]$'],
  lambda: sum(cos(rd(a)) ** 2 for a in (25, 35, 45, 55, 65)) - 2.5)

A(2, 'sp2ii', _s2, r'মান নির্ণয় কর:  $sin^{2}10°+sin^{2}20°+sin^{2}30°+…+sin^{2}80°$', [
    r'মূল সূত্র:  $sin(90°-x)=cosx$,   $sin^{2}x+cos^{2}x=1$',
    r'প্রথম ও শেষ পদের কোণের যোগফল $10°+80°=90°$;  পদসংখ্যা ৮ (জোড়) ⇒ ৪ জোড়া পদ',
    r'$sin80°=cos10°$,   $sin70°=cos20°$,   $sin60°=cos30°$,   $sin50°=cos40°$',
    r'রাশি $=(sin^{2}10°+cos^{2}10°)+(sin^{2}20°+cos^{2}20°)+(sin^{2}30°+cos^{2}30°)+(sin^{2}40°+cos^{2}40°)=1+1+1+1=[[4]]$'],
  lambda: sum(sin(rd(a)) ** 2 for a in range(10, 81, 10)) - 4)

A(2, 'sp2iii', _s2, r'মান নির্ণয় কর:  $sin^{2}\frac{π}{4}+sin^{2}\frac{3π}{4}+sin^{2}\frac{5π}{4}+sin^{2}\frac{7π}{4}$', [
    r'এখানে জোড়া করে $90°$ বা $180°$ হয় না;  প্রতিটি কোণকে $\frac{π}{4}$ এর সংযুক্ত কোণে লিখি',
    r'$sin\frac{3π}{4}=sin(π-\frac{π}{4})=sin\frac{π}{4}$,   $sin\frac{5π}{4}=sin(π+\frac{π}{4})=-sin\frac{π}{4}$,   $sin\frac{7π}{4}=sin(2π-\frac{π}{4})=-sin\frac{π}{4}$',
    r'বর্গ নিলে চিহ্ন যায়  ⇒  রাশি $=4sin^{2}\frac{π}{4}=4·(\frac{1}{\sqrt{2}})^{2}=4·\frac{1}{2}=[[2]]$'],
  lambda: sum(sin(k * pi / 4) ** 2 for k in (1, 3, 5, 7)) - 2)

A(2, 'sp2v', _s2, r'মান নির্ণয় কর:  $cos^{2}\frac{π}{12}+cos^{2}\frac{3π}{12}+cos^{2}\frac{5π}{12}+cos^{2}\frac{7π}{12}+cos^{2}\frac{9π}{12}+cos^{2}\frac{11π}{12}$', [
    r'মূল সূত্র:  $cos(π-x)=-cosx$,   $cos(\frac{π}{2}-x)=sinx$,   $sin^{2}x+cos^{2}x=1$',
    r'প্রথম ও শেষ পদের কোণের যোগফল $\frac{π}{12}+\frac{11π}{12}=π$;  পদসংখ্যা ৬ (জোড়)',
    r'$cos\frac{11π}{12}=cos(π-\frac{π}{12})=-cos\frac{π}{12}$,   $cos\frac{9π}{12}=-cos\frac{3π}{12}$,   $cos\frac{7π}{12}=-cos\frac{5π}{12}$',
    r'বর্গ নিলে চিহ্ন যায়  ⇒  রাশি $=2(cos^{2}\frac{π}{12}+cos^{2}\frac{3π}{12}+cos^{2}\frac{5π}{12})$',
    r'আবার $cos\frac{5π}{12}=cos(\frac{π}{2}-\frac{π}{12})=sin\frac{π}{12}$,   $cos^{2}\frac{3π}{12}=cos^{2}\frac{π}{4}=\frac{1}{2}$',
    r'রাশি $=2(cos^{2}\frac{π}{12}+sin^{2}\frac{π}{12}+\frac{1}{2})=2×\frac{3}{2}=[[3]]$'],
  lambda: sum(cos(k * pi / 12) ** 2 for k in (1, 3, 5, 7, 9, 11)) - 3)
