# -*- coding: utf-8 -*-
# Main-sheet problems that carry a board / admission tag but were not yet in the sheet.
# A(t, name, src, text, lines, chk): name is used as a key in grp.py
from math import *
import cmath, random
from core import X
R = random.Random(23)
d = radians
sec = lambda x: 1 / cos(x); cosec = lambda x: 1 / sin(x); cot = lambda x: 1 / tan(x)
NK = {}


import re as _re
_BN = {'ঢা': 'ঢাকা', 'রা': 'রাজশাহী', 'কু': 'কুমিল্লা', 'য': 'যশোর', 'চ': 'চট্টগ্রাম', 'ব': 'বরিশাল', 'সি': 'সিলেট', 'দি': 'দিনাজপুর', 'মা': 'মাদ্রাসা'}


def _full(src):
    """'ঢা. বো. ১৬, ০৩' -> 'ঢাকা ২০১৬, ২০০৩' (same style as the board tags)"""
    def rep(m):
        ys = _re.findall(r'[০-৯]{2}', m.group(2))
        return _BN[m.group(1)] + ' ' + ', '.join('২০' + y for y in ys)
    return _re.sub(r'(ঢা|রা|কু|য|চ|ব|সি|দি|মা)\. বো\. ((?:[০-৯]{2}(?:, )?)+)', rep, src).rstrip(', ')


def A(t, name, src, text, lines, chk=None):
    src = _full(src)
    X[t].append(('U', src, text, lines, chk))
    NK[name] = 'X%d' % (len(X[t]) - 1)


def tri():
    a_ = R.uniform(.2, 2.2); b_ = R.uniform(.2, pi - a_ - .2); c_ = pi - a_ - b_
    k = R.uniform(1, 3); return a_, b_, c_, k * sin(a_), k * sin(b_), k * sin(c_), k / 2


def mx(*v): return max(abs(x) for x in v)


# ======================================================= T-01
A(1, 't1w8', 'কু. বো. ২৩', r'(i) $secθ=\frac{13}{12}$ এবং $270°<θ<360°$ হলে $cosecθ$ ও $tanθ$ এর মান নির্ণয় কর।   (ii) একই শর্তে দেখাও যে, $tanθ-cosecθ=\frac{131}{60}$', [
    r'$270°<θ<360°$  ⇒  $θ$ চতুর্থ চতুর্ভাগে;  সেখানে শুধু cos ও sec ধনাত্মক, sin ঋণাত্মক',
    r'$cosθ=\frac{1}{secθ}=\frac{12}{13}$;    $sinθ=-\sqrt{1-cos^{2}θ}=-\sqrt{1-\frac{144}{169}}=-\sqrt{\frac{25}{169}}=-\frac{5}{13}$',
    r'(i)  $cosecθ=\frac{1}{sinθ}=[[-\frac{13}{5}]]$,    $tanθ=\frac{sinθ}{cosθ}=\frac{-\frac{5}{13}}{\frac{12}{13}}=[[-\frac{5}{12}]]$',
    r'(ii)  $tanθ-cosecθ=-\frac{5}{12}-(-\frac{13}{5})=-\frac{5}{12}+\frac{13}{5}=\frac{-25+156}{60}=[[\frac{131}{60}]]$ = ডানপক্ষ'],
  lambda: (lambda th: mx(cosec(th) + 13 / 5, tan(th) + 5 / 12, tan(th) - cosec(th) - 131 / 60))(2 * pi - acos(12 / 13)))

# ======================================================= T-02
A(2, 't2w3', 'ঢা. বো. ১৩; চ. বো. ০২; ঢা. বো. ০০; য. বো. ০০; মা. বো. ০৫', r'মান নির্ণয় কর:  (i) $cos^{2}25°+cos^{2}35°+cos^{2}45°+cos^{2}55°+cos^{2}65°$   (ii) $sin^{2}10°+sin^{2}20°+sin^{2}30°+…+sin^{2}80°$   (iii) $sin^{2}\frac{π}{4}+sin^{2}\frac{3π}{4}+sin^{2}\frac{5π}{4}+sin^{2}\frac{7π}{4}$   (v) $cos^{2}\frac{π}{12}+cos^{2}\frac{3π}{12}+cos^{2}\frac{5π}{12}+cos^{2}\frac{7π}{12}+cos^{2}\frac{9π}{12}+cos^{2}\frac{11π}{12}$', [
    r'মূল সূত্র:  $cos(90°-x)=sinx$,   $sin(90°-x)=cosx$,   $sin^{2}x+cos^{2}x=1$,   $cos(180°-x)=-cosx$',
    r'(i)  $cos65°=cos(90°-25°)=sin25°$,   $cos55°=sin35°$   ⇒   রাশি $=(cos^{2}25°+sin^{2}25°)+(cos^{2}35°+sin^{2}35°)+cos^{2}45°=1+1+\frac{1}{2}=\frac{5}{2}$',
    r'(ii)  ৮টি পদ;  $sin80°=cos10°$, $sin70°=cos20°$, $sin60°=cos30°$, $sin50°=cos40°$',
    r'রাশি $=(sin^{2}10°+cos^{2}10°)+(sin^{2}20°+cos^{2}20°)+(sin^{2}30°+cos^{2}30°)+(sin^{2}40°+cos^{2}40°)=4$',
    r'(iii)  $sin\frac{3π}{4}=sin(π-\frac{π}{4})=sin\frac{π}{4}$,   $sin\frac{5π}{4}=sin(π+\frac{π}{4})=-sin\frac{π}{4}$,   $sin\frac{7π}{4}=sin(2π-\frac{π}{4})=-sin\frac{π}{4}$',
    r'বর্গ নিলে চিহ্ন যায়  ⇒  রাশি $=4sin^{2}\frac{π}{4}=4·\frac{1}{2}=2$',
    r'(v)  $cos\frac{11π}{12}=cos(π-\frac{π}{12})=-cos\frac{π}{12}$,   $cos\frac{9π}{12}=-cos\frac{3π}{12}$,   $cos\frac{7π}{12}=-cos\frac{5π}{12}$',
    r'রাশি $=2(cos^{2}\frac{π}{12}+cos^{2}\frac{3π}{12}+cos^{2}\frac{5π}{12})$;    $cos\frac{5π}{12}=cos(\frac{π}{2}-\frac{π}{12})=sin\frac{π}{12}$,   $cos^{2}\frac{3π}{12}=cos^{2}\frac{π}{4}=\frac{1}{2}$',
    r'রাশি $=2(cos^{2}\frac{π}{12}+sin^{2}\frac{π}{12}+\frac{1}{2})=2×\frac{3}{2}=3$',
    r'∴  (i) $[[\frac{5}{2}]]$   (ii) $[[4]]$   (iii) $[[2]]$   (v) $[[3]]$'],
  lambda: mx(sum(cos(d(x)) ** 2 for x in (25, 35, 45, 55, 65)) - 2.5, sum(sin(d(10 * k)) ** 2 for k in range(1, 9)) - 4,
             sum(sin(k * pi / 4) ** 2 for k in (1, 3, 5, 7)) - 2, sum(cos(k * pi / 12) ** 2 for k in (1, 3, 5, 7, 9, 11)) - 3))

A(2, 't2w4', 'মেইন শিট T-02 (৪(ii))', r'$θ=\frac{π}{20}$ হলে দেখাও যে, $tanθ\,tan3θ\,tan5θ…tan19θ=-1$', [
    r'$θ=\frac{180°}{20}=9°$  ⇒  কোণগুলো $9°, 27°, 45°, 63°, 81°, 99°, 117°, 135°, 153°, 171°$  (১০টি)',
    r'$tan(180°-x)=-tanx$:   $tan171°=-tan9°$,  $tan153°=-tan27°$,  $tan135°=-tan45°$,  $tan117°=-tan63°$,  $tan99°=-tan81°$',
    r'⇒  বামপক্ষ $=(-1)^{5}(tan9°tan27°tan45°tan63°tan81°)^{2}$',
    r'$tan81°=tan(90°-9°)=cot9°$ ⇒ $tan9°tan81°=1$;   একইভাবে $tan27°tan63°=1$;   $tan45°=1$',
    r'∴  বামপক্ষ $=(-1)×1^{2}=[[-1]]$ = ডানপক্ষ'],
  lambda: prod(tan((2 * k + 1) * pi / 20) for k in range(10)) + 1)

A(2, 't2w7', 'মেইন শিট T-02 (৭(ii))', r'মান নির্ণয় কর:  $cos^{2}\frac{π}{24}+cos^{2}\frac{19π}{24}+cos^{2}\frac{31π}{24}+cos^{2}\frac{37π}{24}$', [
    r'$cos\frac{19π}{24}=cos(π-\frac{5π}{24})=-cos\frac{5π}{24}$;    $cos\frac{31π}{24}=cos(π+\frac{7π}{24})=-cos\frac{7π}{24}$',
    r'$cos\frac{37π}{24}=cos(π+\frac{13π}{24})=-cos\frac{13π}{24}$;    $cos\frac{13π}{24}=cos(\frac{π}{2}+\frac{π}{24})=-sin\frac{π}{24}$',
    r'$cos\frac{7π}{24}=cos(\frac{π}{2}-\frac{5π}{24})=sin\frac{5π}{24}$   (কারণ $\frac{π}{2}=\frac{12π}{24}$)',
    r'বর্গ নিলে চিহ্ন যায়  ⇒  রাশি $=(cos^{2}\frac{π}{24}+sin^{2}\frac{π}{24})+(cos^{2}\frac{5π}{24}+sin^{2}\frac{5π}{24})=1+1=[[2]]$'],
  lambda: sum(cos(k * pi / 24) ** 2 for k in (1, 19, 31, 37)) - 2)

# ======================================================= T-03
A(3, 't3w9', 'দি. বো. ১১; মা. বো. ০৪; সি. বো. ০৪; ঢা. বো. ১৬, ০৩, ০১; ব. বো. ০২; রা. বো. ০৪', r'প্রমাণ কর যে, $sin(A+B)=sinA\,cosB+cosA\,sinB$  (A, B ও A+B সূক্ষ্মকোণ)', [
    r'অঙ্কন: $∠XOY=A$, $∠YOZ=B$ ⇒ $∠XOZ=A+B$।  $OZ$ এর উপর বিন্দু $P$ নিই;  $PQ\perp OX$, $PR\perp OY$, $RS\perp OX$, $RT\perp PQ$',
    r'$RT\parallel OX$ বলে $∠TRO=∠ROX=A$ ⇒ $∠TRP=90°-A$ ⇒ $∠TPR=A$;   আর $TQ=RS$ (আয়তক্ষেত্র $RSQT$)',
    r'$sin(A+B)=\frac{PQ}{OP}=\frac{QT+TP}{OP}=\frac{RS}{OP}+\frac{TP}{OP}=\frac{RS}{OR}·\frac{OR}{OP}+\frac{TP}{PR}·\frac{PR}{OP}$',
    r'$ΔORS$ এ $\frac{RS}{OR}=sinA$;   $ΔOPR$ এ $\frac{OR}{OP}=cosB$, $\frac{PR}{OP}=sinB$;   $ΔPTR$ এ $\frac{TP}{PR}=cos∠TPR=cosA$',
    r'∴  $[[sin(A+B)=sinA\,cosB+cosA\,sinB]]$'],
  lambda: (lambda a, b: sin(a + b) - sin(a) * cos(b) - cos(a) * sin(b))(R.uniform(0, 1), R.uniform(0, .5)))

A(3, 't3w10', 'ঢা. বো. ০৯, ০৪; দি. বো. ১৫; রা. বো. ০৯; কু. বো. ১০, ০৪; ব. বো. ০৯; সি. বো. ১০', r'প্রমাণ কর যে, $cos(A+B)=cosA\,cosB-sinA\,sinB$  (A, B ও A+B সূক্ষ্মকোণ)', [
    r'আগের সমস্যার অঙ্কন ($∠XOY=A$, $∠YOZ=B$, $PQ\perp OX$, $PR\perp OY$, $RS\perp OX$, $RT\perp PQ$, $∠TPR=A$) ব্যবহার করি',
    r'$QS=TR$ (আয়তক্ষেত্র $RSQT$)   ⇒   $OQ=OS-QS=OS-TR$',
    r'$cos(A+B)=\frac{OQ}{OP}=\frac{OS}{OP}-\frac{TR}{OP}=\frac{OS}{OR}·\frac{OR}{OP}-\frac{TR}{PR}·\frac{PR}{OP}$',
    r'$\frac{OS}{OR}=cosA$,   $\frac{OR}{OP}=cosB$,   $\frac{TR}{PR}=sin∠TPR=sinA$,   $\frac{PR}{OP}=sinB$',
    r'∴  $[[cos(A+B)=cosA\,cosB-sinA\,sinB]]$'],
  lambda: (lambda a, b: cos(a + b) - cos(a) * cos(b) + sin(a) * sin(b))(R.uniform(0, 1), R.uniform(0, .5)))

A(3, 't3w4', 'চ. বো. ১৭', r'$sin(A-B+C)$ কে বিস্তৃত কর।', [
    r'$sin(A-B+C)=sin\{(A-B)+C\}=sin(A-B)cosC+cos(A-B)sinC$',
    r'$sin(A-B)=sinAcosB-cosAsinB$,    $cos(A-B)=cosAcosB+sinAsinB$  বসিয়ে:',
    r'$=(sinAcosB-cosAsinB)cosC+(cosAcosB+sinAsinB)sinC$',
    r'$=[[sinAcosBcosC-cosAsinBcosC+cosAcosBsinC+sinAsinBsinC]]$'],
  lambda: (lambda a, b, c: sin(a - b + c) - (sin(a) * cos(b) * cos(c) - cos(a) * sin(b) * cos(c) + cos(a) * cos(b) * sin(c) + sin(a) * sin(b) * sin(c)))(R.uniform(-2, 2), R.uniform(-2, 2), R.uniform(-2, 2)))

A(3, 't3w7', 'ব. বো. ২৫ (i); দি. বো. ২২ (vi)', r'মান নির্ণয় কর:  (i) $sin15°$   (iii) $sin105°$   (iv) $tan105°$   (v) $sec165°$   (vi) $cos15°$', [
    r'(i)  $sin15°=sin(45°-30°)=sin45°cos30°-cos45°sin30°=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}-\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}-1}{2\sqrt{2}}$',
    r'(iii)  $sin105°=sin(60°+45°)=\frac{\sqrt{3}}{2}·\frac{1}{\sqrt{2}}+\frac{1}{2}·\frac{1}{\sqrt{2}}=\frac{\sqrt{3}+1}{2\sqrt{2}}$',
    r'(iv)  $tan105°=tan(60°+45°)=\frac{tan60°+tan45°}{1-tan60°tan45°}=\frac{\sqrt{3}+1}{1-\sqrt{3}}=\frac{(\sqrt{3}+1)^{2}}{(1-\sqrt{3})(1+\sqrt{3})}=\frac{4+2\sqrt{3}}{-2}=-(2+\sqrt{3})$',
    r'(vi)  $cos15°=cos(45°-30°)=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}+\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}+1}{2\sqrt{2}}=\frac{\sqrt{6}+\sqrt{2}}{4}$',
    r'(v)  $cos165°=cos(180°-15°)=-cos15°=-\frac{\sqrt{3}+1}{2\sqrt{2}}$  ⇒  $sec165°=-\frac{2\sqrt{2}}{\sqrt{3}+1}=-\frac{2\sqrt{2}(\sqrt{3}-1)}{2}=-(\sqrt{6}-\sqrt{2})$',
    r'∴  (i) $[[\frac{\sqrt{3}-1}{2\sqrt{2}}]]$   (iii) $[[\frac{\sqrt{3}+1}{2\sqrt{2}}]]$   (iv) $[[-(2+\sqrt{3})]]$   (v) $[[-(\sqrt{6}-\sqrt{2})]]$   (vi) $[[\frac{\sqrt{6}+\sqrt{2}}{4}]]$'],
  lambda: mx(sin(d(15)) - (sqrt(3) - 1) / (2 * sqrt(2)), sin(d(105)) - (sqrt(3) + 1) / (2 * sqrt(2)), tan(d(105)) + 2 + sqrt(3),
             sec(d(165)) + sqrt(6) - sqrt(2), cos(d(15)) - (sqrt(6) + sqrt(2)) / 4))

A(3, 't3w8', 'য. বো. ১৯ (ii); সি. বো. ১৭ (iii)', r'মান নির্ণয় কর:  (ii) $cos38°15′sin68°15′-cos51°45′sin21°45′$   (iii) $cos74°33′cos14°33′+cos75°27′cos15°27′$   (iv) $\frac{tan68°35′-cot66°25′}{1+tan68°35′cot66°25′}$', [
    r'(ii)  $51°45′=90°-38°15′$ ⇒ $cos51°45′=sin38°15′$;    $21°45′=90°-68°15′$ ⇒ $sin21°45′=cos68°15′$',
    r'রাশি $=sin68°15′cos38°15′-cos68°15′sin38°15′=sin(68°15′-38°15′)=sin30°=\frac{1}{2}$',
    r'(iii)  $cos75°27′=cos(90°-14°33′)=sin14°33′$;    $cos15°27′=cos(90°-74°33′)=sin74°33′$',
    r'রাশি $=cos74°33′cos14°33′+sin74°33′sin14°33′=cos(74°33′-14°33′)=cos60°=\frac{1}{2}$',
    r'(iv)  $cot66°25′=tan(90°-66°25′)=tan23°35′$   ⇒   রাশি $=\frac{tan68°35′-tan23°35′}{1+tan68°35′tan23°35′}=tan(68°35′-23°35′)=tan45°=1$',
    r'∴  (ii) $[[\frac{1}{2}]]$   (iii) $[[\frac{1}{2}]]$   (iv) $[[1]]$'],
  lambda: (lambda m: mx(cos(m(38, 15)) * sin(m(68, 15)) - cos(m(51, 45)) * sin(m(21, 45)) - .5,
                        cos(m(74, 33)) * cos(m(14, 33)) + cos(m(75, 27)) * cos(m(15, 27)) - .5,
                        (tan(m(68, 35)) - cot(m(66, 25))) / (1 + tan(m(68, 35)) * cot(m(66, 25))) - 1))(lambda dg, mn: d(dg + mn / 60)))

A(3, 't3w30', 'সি. বো. ১৯ (i)', r'প্রমাণ কর যে, (i) $tan65°=tan25°+2tan40°$   (iii) $tan54°=tan36°+2tan18°$', [
    r'(i)  $65°=25°+40°$  ⇒  $tan65°=\frac{tan25°+tan40°}{1-tan25°tan40°}$  ⇒  $tan65°-tan65°tan25°tan40°=tan25°+tan40°$',
    r'$tan25°=tan(90°-65°)=cot65°$  ⇒  $tan65°tan25°=1$   ⇒   $tan65°-tan40°=tan25°+tan40°$   ⇒   $[[tan65°=tan25°+2tan40°]]$',
    r'(iii)  $54°=36°+18°$  ⇒  $tan54°-tan54°tan36°tan18°=tan36°+tan18°$;   $tan36°=cot54°$ ⇒ $tan54°tan36°=1$',
    r'⇒  $tan54°-tan18°=tan36°+tan18°$   ⇒   $[[tan54°=tan36°+2tan18°]]$'],
  lambda: mx(tan(d(65)) - tan(d(25)) - 2 * tan(d(40)), tan(d(54)) - tan(d(36)) - 2 * tan(d(18))))

A(3, 't3w31', 'দি. বো. ২৫; চ. বো. ২২ (iii)', r'প্রমাণ কর যে, (i) $tan36°+tan9°+tan36°tan9°=1$   (iii) $tan\frac{π}{20}+tan\frac{π}{5}+tan\frac{π}{20}tan\frac{π}{5}=1$', [
    r'(i)  $36°+9°=45°$  ⇒  $tan(36°+9°)=tan45°$  ⇒  $\frac{tan36°+tan9°}{1-tan36°tan9°}=1$',
    r'⇒  $tan36°+tan9°=1-tan36°tan9°$   ⇒   $[[tan36°+tan9°+tan36°tan9°=1]]$',
    r'(iii)  $\frac{π}{20}+\frac{π}{5}=\frac{π+4π}{20}=\frac{π}{4}$  ⇒  $\frac{tan\frac{π}{20}+tan\frac{π}{5}}{1-tan\frac{π}{20}tan\frac{π}{5}}=tan\frac{π}{4}=1$',
    r'⇒  $[[tan\frac{π}{20}+tan\frac{π}{5}+tan\frac{π}{20}tan\frac{π}{5}=1]]$'],
  lambda: mx(tan(d(36)) + tan(d(9)) + tan(d(36)) * tan(d(9)) - 1, tan(pi / 20) + tan(pi / 5) + tan(pi / 20) * tan(pi / 5) - 1))

A(3, 't3w32', 'মেইন শিট T-03 (৩২)', r'প্রমাণ কর যে, (i) $\frac{cos8°+sin8°}{cos8°-sin8°}=tan53°$   (ii) $\frac{cos10°-sin10°}{cos10°+sin10°}=tan35°$', [
    r'(i)  লব ও হরকে $cos8°$ দিয়ে ভাগ করি:   বামপক্ষ $=\frac{1+tan8°}{1-tan8°}=\frac{tan45°+tan8°}{1-tan45°tan8°}=tan(45°+8°)=[[tan53°]]$',
    r'(ii)  লব ও হরকে $cos10°$ দিয়ে ভাগ করি:   বামপক্ষ $=\frac{1-tan10°}{1+tan10°}=\frac{tan45°-tan10°}{1+tan45°tan10°}=tan(45°-10°)=[[tan35°]]$'],
  lambda: mx((cos(d(8)) + sin(d(8))) / (cos(d(8)) - sin(d(8))) - tan(d(53)), (cos(d(10)) - sin(d(10))) / (cos(d(10)) + sin(d(10))) - tan(d(35))))

A(3, 't3w21', 'সি. বো. ১৩', r'প্রমাণ কর যে, $tan(A+60°)+tan(A-60°)=\frac{4sin2A}{1-4sin^{2}A}$', [
    r'$tanx+tany=\frac{sinxcosy+cosxsiny}{cosxcosy}=\frac{sin(x+y)}{cosxcosy}$  ⇒  বামপক্ষ $=\frac{sin2A}{cos(A+60°)cos(A-60°)}$',
    r'$cos(A+60°)cos(A-60°)=(cosAcos60°)^{2}-(sinAsin60°)^{2}=\frac{1}{4}cos^{2}A-\frac{3}{4}sin^{2}A$',
    r'$=\frac{1}{4}(1-sin^{2}A)-\frac{3}{4}sin^{2}A=\frac{1-4sin^{2}A}{4}$',
    r'∴  বামপক্ষ $=\frac{sin2A}{\frac{1-4sin^{2}A}{4}}=[[\frac{4sin2A}{1-4sin^{2}A}]]$ = ডানপক্ষ'],
  lambda: (lambda a: tan(a + d(60)) + tan(a - d(60)) - 4 * sin(2 * a) / (1 - 4 * sin(a) ** 2))(R.uniform(.1, .4)))

A(3, 't6w15', 'ব. বো. ২৫; রা. বো. ১০; সি. বো. ০৫', r'প্রমাণ কর যে, $sin^{2}(\frac{π}{8}+\frac{θ}{2})-sin^{2}(\frac{π}{8}-\frac{θ}{2})=\frac{1}{\sqrt{2}}sinθ$', [
    r'সূত্র:  $sin(A+B)sin(A-B)=(sinAcosB)^{2}-(cosAsinB)^{2}=sin^{2}A(1-sin^{2}B)-(1-sin^{2}A)sin^{2}B=sin^{2}A-sin^{2}B$',
    r'$A=\frac{π}{8}+\frac{θ}{2}$, $B=\frac{π}{8}-\frac{θ}{2}$  ⇒  $A+B=\frac{π}{4}$,   $A-B=θ$',
    r'বামপক্ষ $=sin\frac{π}{4}·sinθ=[[\frac{1}{\sqrt{2}}sinθ]]$ = ডানপক্ষ'],
  lambda: (lambda t: sin(pi / 8 + t / 2) ** 2 - sin(pi / 8 - t / 2) ** 2 - sin(t) / sqrt(2))(R.uniform(-3, 3)))

# ======================================================= T-04
A(4, 't4w25', 'মেইন শিট T-04 (২৫(iv))', r'প্রমাণ কর যে, $cos85°+sin85°=\sqrt{2}cos40°$', [
    r'$sin85°=sin(90°-5°)=cos5°$   ⇒   বামপক্ষ $=cos85°+cos5°$',
    r'$cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}$  ⇒  $=2cos45°cos40°=2·\frac{1}{\sqrt{2}}cos40°=[[\sqrt{2}cos40°]]$ = ডানপক্ষ'],
  lambda: cos(d(85)) + sin(d(85)) - sqrt(2) * cos(d(40)))

A(4, 't4w6', 'মা. বো. ০৩; চ. বো. ২৩', r'প্রমাণ কর যে, $\frac{sin75°-sin15°}{sin75°+sin15°}=\frac{1}{\sqrt{3}}$', [
    r'$sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$,   $sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$',
    r'বামপক্ষ $=\frac{2cos45°sin30°}{2sin45°cos30°}=\frac{cos45°}{sin45°}·\frac{sin30°}{cos30°}=1·tan30°=[[\frac{1}{\sqrt{3}}]]$ = ডানপক্ষ'],
  lambda: (sin(d(75)) - sin(d(15))) / (sin(d(75)) + sin(d(15))) - 1 / sqrt(3))

A(4, 't4w17', 'য. বো. ২২ (iii)', r'প্রমাণ কর যে, (i) $sinA+sin(A+120°)+sin(A-120°)=0$   (ii) $cosθ+cos(120°-θ)+cos(120°+θ)=0$   (iii) $cos(120°+θ)+cos(240°+θ)+cosθ=0$', [
    r'(i)  $sin(A+120°)+sin(A-120°)=2sin\frac{2A}{2}cos\frac{240°}{2}=2sinAcos120°=2sinA(-\frac{1}{2})=-sinA$   ⇒   বামপক্ষ $=sinA-sinA=[[0]]$',
    r'(ii)  $cos(120°-θ)+cos(120°+θ)=2cos120°cosθ=-cosθ$   ⇒   বামপক্ষ $=cosθ-cosθ=[[0]]$',
    r'(iii)  $cos(120°+θ)+cos(240°+θ)=2cos(180°+θ)cos60°=2(-cosθ)·\frac{1}{2}=-cosθ$   ⇒   বামপক্ষ $=-cosθ+cosθ=[[0]]$'],
  lambda: (lambda a: mx(sin(a) + sin(a + d(120)) + sin(a - d(120)), cos(a) + cos(d(120) - a) + cos(d(120) + a), cos(d(120) + a) + cos(d(240) + a) + cos(a)))(R.uniform(-3, 3)))

# ======================================================= T-05
A(5, 't5w8', 'সি. বো. ১৬; রা. বো. ২২', r'$cosαcosβ-sinαsinβ=1$ হলে প্রমাণ কর যে, $1+cotα\,tanβ=0$', [
    r'শর্ত:  $cos(α+β)=1$   ⇒   $α+β=2nπ$   ⇒   $α=2nπ-β$',
    r'$cotα=cot(2nπ-β)=cot(-β)=-cotβ$',
    r'বামপক্ষ $=1+(-cotβ)tanβ=1-cotβ·tanβ=1-1=[[0]]$ = ডানপক্ষ'],
  lambda: (lambda b: 1 + cot(2 * pi - b) * tan(b))(R.uniform(.2, 1.3)))

A(5, 't5w9', 'কু. বো. ১৯; ব. বো. ১৯, ১২; চ. বো. ১০; দি. বো. ১০; সি. বো. ০৯', r'$sinA+cosA=sinB+cosB$ হলে দেখাও যে, $A+B=\frac{π}{2}$  (যেখানে $A\ne B$)', [
    r'$sinA-sinB=cosB-cosA$   ⇒   $2cos\frac{A+B}{2}sin\frac{A-B}{2}=2sin\frac{A+B}{2}sin\frac{A-B}{2}$',
    r'$A\ne B$ বলে $sin\frac{A-B}{2}\ne 0$;  উভয়পক্ষ থেকে কেটে:   $cos\frac{A+B}{2}=sin\frac{A+B}{2}$   ⇒   $tan\frac{A+B}{2}=1=tan\frac{π}{4}$',
    r'⇒  $\frac{A+B}{2}=\frac{π}{4}$  (মুখ্য মান)   ⇒   $[[A+B=\frac{π}{2}]]$'],
  lambda: (lambda a: sin(a) + cos(a) - sin(pi / 2 - a) - cos(pi / 2 - a))(R.uniform(0, 1.5)))

A(5, 't5w7', 'ঢা. বো. ০৫', r'$a\,cos(x+α)=b\,cos(x-α)$ হলে প্রমাণ কর যে, $(a+b)tanx=(a-b)cotα$', [
    r'শর্ত:  $\frac{cos(x-α)}{cos(x+α)}=\frac{a}{b}$;   যোজন-বিয়োজন করে:  $\frac{cos(x-α)+cos(x+α)}{cos(x-α)-cos(x+α)}=\frac{a+b}{a-b}$',
    r'লব $=2cosx\,cosα$;    হর $=2sinx\,sinα$   ($cosC-cosD=2sin\frac{C+D}{2}sin\frac{D-C}{2}$)',
    r'⇒  $\frac{cosx\,cosα}{sinx\,sinα}=\frac{a+b}{a-b}$   ⇒   $cotx·cotα=\frac{a+b}{a-b}$',
    r'⇒  $(a-b)cotα=(a+b)\frac{1}{cotx}$   ⇒   $[[(a+b)tanx=(a-b)cotα]]$'],
  lambda: (lambda x, al, a: (lambda b: (a + b) * tan(x) - (a - b) * cot(al))(a * cos(x + al) / cos(x - al)))(R.uniform(.1, .6), R.uniform(.1, .6), R.uniform(1, 3)))

A(5, 't5w20', 'য. বো. ০৫', r'$a\,sin(θ+α)=b\,sin(θ+β)$ হলে প্রমাণ কর যে, $cotθ=\frac{a\,cosα-b\,cosβ}{b\,sinβ-a\,sinα}$', [
    r'বিস্তার করে:  $a(sinθcosα+cosθsinα)=b(sinθcosβ+cosθsinβ)$',
    r'sinθ ও cosθ এর পদ আলাদা করে:   $sinθ(a\,cosα-b\,cosβ)=cosθ(b\,sinβ-a\,sinα)$',
    r'উভয়পক্ষকে $sinθ(b\,sinβ-a\,sinα)$ দিয়ে ভাগ করে:   $[[cotθ=\frac{a\,cosα-b\,cosβ}{b\,sinβ-a\,sinα}]]$'],
  lambda: (lambda th, al, be, a: (lambda b: cot(th) - (a * cos(al) - b * cos(be)) / (b * sin(be) - a * sin(al)))(a * sin(th + al) / sin(th + be)))(R.uniform(.2, 1), R.uniform(.1, .9), R.uniform(1, 1.5), R.uniform(1, 3)))

# ======================================================= T-06
A(6, 't6w22', 'সি. বো. ২২', r'প্রমাণ কর যে, $\frac{sinθ+cosθ}{\sqrt{1+sin2θ}}=1$', [
    r'$1+sin2θ=sin^{2}θ+cos^{2}θ+2sinθcosθ=(sinθ+cosθ)^{2}$',
    r'⇒  $\sqrt{1+sin2θ}=sinθ+cosθ$   ($sinθ+cosθ>0$ ধরে)',
    r'বামপক্ষ $=\frac{sinθ+cosθ}{sinθ+cosθ}=[[1]]$ = ডানপক্ষ'],
  lambda: (lambda t: (sin(t) + cos(t)) / sqrt(1 + sin(2 * t)) - 1)(R.uniform(0, 1.5)))

A(6, 't6w37', 'ঢা. বো. ২৫; দি. বো. ২৩', r'প্রমাণ কর যে, $\frac{tan^{2}(θ+\frac{π}{4})-1}{tan^{2}(θ+\frac{π}{4})+1}=sin2θ$', [
    r'ধরি $φ=θ+\frac{π}{4}$;   সূত্র:  $cos2φ=\frac{1-tan^{2}φ}{1+tan^{2}φ}$   ⇒   $\frac{tan^{2}φ-1}{tan^{2}φ+1}=-cos2φ$',
    r'বামপক্ষ $=-cos(2θ+\frac{π}{2})$;    $cos(\frac{π}{2}+2θ)=-sin2θ$',
    r'∴  বামপক্ষ $=-(-sin2θ)=[[sin2θ]]$ = ডানপক্ষ'],
  lambda: (lambda t: (lambda u: (u - 1) / (u + 1) - sin(2 * t))(tan(t + pi / 4) ** 2))(R.uniform(-.7, .7)))

A(6, 't7w4', 'ব. বো. ০৪', r'প্রমাণ কর যে, $\frac{cos(45°+A)}{cos(45°-A)}=sec2A-tan2A$', [
    r'বামপক্ষ $=\frac{cos45°cosA-sin45°sinA}{cos45°cosA+sin45°sinA}=\frac{cosA-sinA}{cosA+sinA}$',
    r'লব ও হরকে $(cosA-sinA)$ দিয়ে গুণ করি:   $=\frac{(cosA-sinA)^{2}}{cos^{2}A-sin^{2}A}=\frac{1-2sinAcosA}{cos2A}=\frac{1-sin2A}{cos2A}$',
    r'$=\frac{1}{cos2A}-\frac{sin2A}{cos2A}=[[sec2A-tan2A]]$ = ডানপক্ষ'],
  lambda: (lambda a: cos(d(45) + a) / cos(d(45) - a) - sec(2 * a) + tan(2 * a))(R.uniform(-.6, .6)))

A(6, 't6w13', 'সি. বো. ২৩', r'প্রমাণ কর যে, $sin5θ=16sin^{5}θ-20sin^{3}θ+5sinθ$', [
    r'ধরি $s=sinθ$, $c=cosθ$।   $sin5θ=sin(3θ+2θ)=sin3θcos2θ+cos3θsin2θ$',
    r'$sin3θ=3s-4s^{3}$,  $cos2θ=1-2s^{2}$   ⇒   $sin3θcos2θ=(3s-4s^{3})(1-2s^{2})=3s-10s^{3}+8s^{5}$',
    r'$cos3θ=4c^{3}-3c$,  $sin2θ=2sc$   ⇒   $cos3θsin2θ=2sc^{2}(4c^{2}-3)=2s(1-s^{2})(4-4s^{2}-3)=2s(1-s^{2})(1-4s^{2})$',
    r'$=2s(1-5s^{2}+4s^{4})=2s-10s^{3}+8s^{5}$',
    r'যোগ করে:   $sin5θ=3s-10s^{3}+8s^{5}+2s-10s^{3}+8s^{5}=[[16sin^{5}θ-20sin^{3}θ+5sinθ]]$'],
  lambda: (lambda t: sin(5 * t) - (16 * sin(t) ** 5 - 20 * sin(t) ** 3 + 5 * sin(t)))(R.uniform(-3, 3)))

A(6, 't6w27', 'য. বো. ০৩', r'প্রমাণ কর যে, $cos^{3}A\,cos3A+sin^{3}A\,sin3A=cos^{3}2A$', [
    r'$cos3A=4cos^{3}A-3cosA$ ⇒ $cos^{3}A=\frac{3cosA+cos3A}{4}$;    $sin3A=3sinA-4sin^{3}A$ ⇒ $sin^{3}A=\frac{3sinA-sin3A}{4}$',
    r'বামপক্ষ $=\frac{1}{4}[(3cosA+cos3A)cos3A+(3sinA-sin3A)sin3A]$',
    r'$=\frac{1}{4}[3(cos3AcosA+sin3AsinA)+(cos^{2}3A-sin^{2}3A)]=\frac{1}{4}[3cos(3A-A)+cos6A]=\frac{1}{4}[3cos2A+cos6A]$',
    r'$cos6A=cos3(2A)=4cos^{3}2A-3cos2A$   ⇒   বামপক্ষ $=\frac{1}{4}·4cos^{3}2A=[[cos^{3}2A]]$ = ডানপক্ষ'],
  lambda: (lambda a: cos(a) ** 3 * cos(3 * a) + sin(a) ** 3 * sin(3 * a) - cos(2 * a) ** 3)(R.uniform(-3, 3)))

A(6, 't9w17', 'য. বো. ১২', r'প্রমাণ কর যে, $sin^{2}\frac{α}{2}+sin^{2}(\frac{α}{2}+60°)+sin^{2}(\frac{α}{2}-60°)=\frac{3}{2}$', [
    r'ধরি $θ=\frac{α}{2}$।   $sin^{2}x=\frac{1-cos2x}{2}$ সূত্রে:',
    r'$sin^{2}(θ+60°)+sin^{2}(θ-60°)=1-\frac{1}{2}[cos(2θ+120°)+cos(2θ-120°)]=1-\frac{1}{2}·2cos2θcos120°=1+\frac{1}{2}cos2θ$',
    r'$sin^{2}θ=\frac{1}{2}-\frac{1}{2}cos2θ$   ⇒   বামপক্ষ $=1+\frac{1}{2}cos2θ+\frac{1}{2}-\frac{1}{2}cos2θ=[[\frac{3}{2}]]$ = ডানপক্ষ'],
  lambda: (lambda t: sin(t) ** 2 + sin(t + d(60)) ** 2 + sin(t - d(60)) ** 2 - 1.5)(R.uniform(-3, 3)))

# ======================================================= T-07
A(7, 't7w12', 'মেইন শিট T-07 (১২)', r'প্রমাণ কর যে, (ii) $cosθ\,cos(60°-θ)\,cos(60°+θ)=\frac{1}{4}cos3θ$   (iii) $4cosθ\,cos(\frac{2π}{3}+θ)\,cos(\frac{4π}{3}+θ)=cos3θ$', [
    r'সূত্র:  $cos(A+B)cos(A-B)=cos^{2}Acos^{2}B-sin^{2}Asin^{2}B=cos^{2}A(1-sin^{2}B)-(1-cos^{2}A)sin^{2}B=cos^{2}A-sin^{2}B$',
    r'(ii)  $cos(60°+θ)cos(60°-θ)=cos^{2}60°-sin^{2}θ=\frac{1}{4}-(1-cos^{2}θ)=cos^{2}θ-\frac{3}{4}$',
    r'বামপক্ষ $=cosθ(cos^{2}θ-\frac{3}{4})=\frac{1}{4}(4cos^{3}θ-3cosθ)=[[\frac{1}{4}cos3θ]]$',
    r'(iii)  $cos(\frac{4π}{3}+θ)=cos\{2π-(\frac{2π}{3}-θ)\}=cos(\frac{2π}{3}-θ)$',
    r'বামপক্ষ $=4cosθ(cos^{2}\frac{2π}{3}-sin^{2}θ)=4cosθ(\frac{1}{4}-1+cos^{2}θ)=4cos^{3}θ-3cosθ=[[cos3θ]]$'],
  lambda: (lambda t: mx(cos(t) * cos(d(60) - t) * cos(d(60) + t) - cos(3 * t) / 4, 4 * cos(t) * cos(2 * pi / 3 + t) * cos(4 * pi / 3 + t) - cos(3 * t)))(R.uniform(-3, 3)))

A(7, 't7w13', 'মেইন শিট T-07 (১৩(ii))', r'প্রমাণ কর যে, $cos20°cos40°cos60°cos80°=\frac{1}{16}$', [
    r'$cos40°=cos(60°-20°)$,   $cos80°=cos(60°+20°)$;   সূত্র:  $cosθcos(60°-θ)cos(60°+θ)=\frac{1}{4}cos3θ$  (আগের সমস্যা)',
    r'$cos20°cos40°cos80°=\frac{1}{4}cos60°=\frac{1}{4}·\frac{1}{2}=\frac{1}{8}$',
    r'বামপক্ষ $=cos60°×\frac{1}{8}=\frac{1}{2}×\frac{1}{8}=[[\frac{1}{16}]]$ = ডানপক্ষ'],
  lambda: cos(d(20)) * cos(d(40)) * cos(d(60)) * cos(d(80)) - 1 / 16)

# ======================================================= T-08
A(8, 't8w18', 'সি. বো. ২২ (ii)', r'$cosθ=\frac{1}{2}(x+\frac{1}{x})$ হলে প্রমাণ কর যে, (i) $cos2θ=\frac{1}{2}(x^{2}+\frac{1}{x^{2}})$   (ii) $cos3θ=\frac{1}{2}(x^{3}+\frac{1}{x^{3}})$', [
    r'(i)  $cos2θ=2cos^{2}θ-1=2·\frac{1}{4}(x+\frac{1}{x})^{2}-1=\frac{1}{2}(x^{2}+2+\frac{1}{x^{2}})-1=[[\frac{1}{2}(x^{2}+\frac{1}{x^{2}})]]$',
    r'(ii)  $cos3θ=4cos^{3}θ-3cosθ=4·\frac{1}{8}(x+\frac{1}{x})^{3}-\frac{3}{2}(x+\frac{1}{x})=\frac{1}{2}[(x+\frac{1}{x})^{3}-3(x+\frac{1}{x})]$',
    r'$(x+\frac{1}{x})^{3}=x^{3}+\frac{1}{x^{3}}+3(x+\frac{1}{x})$   ⇒   $cos3θ=[[\frac{1}{2}(x^{3}+\frac{1}{x^{3}})]]$'],
  lambda: (lambda t: (lambda z: mx(cos(2 * t) - ((z ** 2 + z ** -2) / 2).real, cos(3 * t) - ((z ** 3 + z ** -3) / 2).real))(cmath.exp(1j * t)))(R.uniform(-3, 3)))

# ======================================================= T-09
A(9, 't9w19', 'য. বো. ১২', r'প্রমাণ কর যে, (i) $(cosα+cosβ)^{2}+(sinα-sinβ)^{2}=4cos^{2}\frac{α+β}{2}$   (ii) $(cosα-cosβ)^{2}+(sinα-sinβ)^{2}=4sin^{2}\frac{α-β}{2}$', [
    r'(i)  বামপক্ষ $=cos^{2}α+cos^{2}β+2cosαcosβ+sin^{2}α+sin^{2}β-2sinαsinβ=2+2(cosαcosβ-sinαsinβ)$',
    r'$=2+2cos(α+β)=2\{1+cos(α+β)\}=2·2cos^{2}\frac{α+β}{2}=[[4cos^{2}\frac{α+β}{2}]]$   ($1+cosx=2cos^{2}\frac{x}{2}$)',
    r'(ii)  বামপক্ষ $=2-2(cosαcosβ+sinαsinβ)=2-2cos(α-β)=2·2sin^{2}\frac{α-β}{2}=[[4sin^{2}\frac{α-β}{2}]]$   ($1-cosx=2sin^{2}\frac{x}{2}$)'],
  lambda: (lambda a, b: mx((cos(a) + cos(b)) ** 2 + (sin(a) - sin(b)) ** 2 - 4 * cos((a + b) / 2) ** 2, (cos(a) - cos(b)) ** 2 + (sin(a) - sin(b)) ** 2 - 4 * sin((a - b) / 2) ** 2))(R.uniform(-3, 3), R.uniform(-3, 3)))

A(9, 't6w42', 'য. বো. ২৩, ০৫; ঢা. বো. ১৯, ১৪', r'প্রমাণ কর যে, (i) $secx=\frac{2}{\sqrt{2+\sqrt{2+2cos4x}}}$   (ii) $secx=\frac{2}{\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2+2cos16x}}}}}$', [
    r'মূল সূত্র:  $2+2cos2y=2(1+cos2y)=4cos^{2}y$   ⇒   $\sqrt{2+2cos2y}=2cosy$   (cos ধনাত্মক ধরে)',
    r'(i)  $\sqrt{2+2cos4x}=2cos2x$   ⇒   $\sqrt{2+\sqrt{2+2cos4x}}=\sqrt{2+2cos2x}=2cosx$   ⇒   ডানপক্ষ $=\frac{2}{2cosx}=[[secx]]$',
    r'(ii)  $\sqrt{2+2cos16x}=2cos8x$,   $\sqrt{2+2cos8x}=2cos4x$,   $\sqrt{2+2cos4x}=2cos2x$,   $\sqrt{2+2cos2x}=2cosx$',
    r'⇒  হর $=2cosx$   ⇒   ডানপক্ষ $=\frac{2}{2cosx}=[[secx]]$'],
  lambda: (lambda x: mx(2 / sqrt(2 + sqrt(2 + 2 * cos(4 * x))) - sec(x), 2 / sqrt(2 + sqrt(2 + sqrt(2 + sqrt(2 + 2 * cos(16 * x))))) - sec(x)))(R.uniform(.01, .09)))

A(9, 't9w21', 'কু. বো. ১৩, ০৭; চ. বো. ০১; রা. বো. ০৫, ১২ (i)', r'প্রমাণ কর যে, (i) $2cos\frac{π}{16}=2cos11°15′=\sqrt{2+\sqrt{2+\sqrt{2}}}$   (iv) $2sin\frac{π}{64}=\sqrt{2-\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}}$', [
    r'মূল সূত্র:  $2cosy=\sqrt{2+2cos2y}$,   $2siny=\sqrt{2-2cos2y}$   ($y$ সূক্ষ্মকোণ);    $\frac{π}{16}=\frac{180°}{16}=11°15′$',
    r'(i)  $2cos\frac{π}{4}=\sqrt{2}$   ⇒   $2cos\frac{π}{8}=\sqrt{2+2cos\frac{π}{4}}=\sqrt{2+\sqrt{2}}$   ⇒   $2cos\frac{π}{16}=\sqrt{2+2cos\frac{π}{8}}=[[\sqrt{2+\sqrt{2+\sqrt{2}}}]]$',
    r'(iv)  একইভাবে  $2cos\frac{π}{32}=\sqrt{2+2cos\frac{π}{16}}=\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}$',
    r'$2sin\frac{π}{64}=\sqrt{2-2cos\frac{π}{32}}=[[\sqrt{2-\sqrt{2+\sqrt{2+\sqrt{2+\sqrt{2}}}}}]]$'],
  lambda: mx(2 * cos(pi / 16) - sqrt(2 + sqrt(2 + sqrt(2))), 2 * sin(pi / 64) - sqrt(2 - sqrt(2 + sqrt(2 + sqrt(2 + sqrt(2)))))))

# ======================================================= T-10
A(10, 't10w9', 'রা. বো. ১৭', r'$α+β+γ=2π$ হলে প্রমাণ কর যে, $cos^{2}α+cos^{2}β+cos^{2}γ-2cosαcosβcosγ=1$', [
    r'$cos^{2}α+cos^{2}β=1+\frac{1}{2}(cos2α+cos2β)=1+cos(α+β)cos(α-β)$',
    r'$α+β=2π-γ$  ⇒  $cos(α+β)=cosγ$   ⇒   $cos^{2}α+cos^{2}β=1+cosγcos(α-β)$;    $cos^{2}γ=cosγcos(α+β)$',
    r'$cos^{2}α+cos^{2}β+cos^{2}γ=1+cosγ[cos(α-β)+cos(α+β)]=1+cosγ·2cosαcosβ$',
    r'⇒  $[[cos^{2}α+cos^{2}β+cos^{2}γ-2cosαcosβcosγ=1]]$'],
  lambda: (lambda a, b: (lambda g: cos(a) ** 2 + cos(b) ** 2 + cos(g) ** 2 - 2 * cos(a) * cos(b) * cos(g) - 1)(2 * pi - a - b))(R.uniform(0, 3), R.uniform(0, 3)))

A(10, 't10w10', 'য. বো. ২৫', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cos^{2}2A+cos^{2}2B+cos^{2}2C=1+2cos2Acos2Bcos2C$', [
    r'$cos^{2}2A+cos^{2}2B=1+\frac{1}{2}(cos4A+cos4B)=1+cos(2A+2B)cos(2A-2B)$',
    r'$2A+2B=2π-2C$  ⇒  $cos(2A+2B)=cos2C$   ⇒   $cos^{2}2A+cos^{2}2B=1+cos2Ccos(2A-2B)$',
    r'$cos^{2}2C=cos2C·cos(2A+2B)$   ⇒   যোগফল $=1+cos2C[cos(2A-2B)+cos(2A+2B)]=1+cos2C·2cos2Acos2B$',
    r'∴  $[[cos^{2}2A+cos^{2}2B+cos^{2}2C=1+2cos2Acos2Bcos2C]]$'],
  lambda: (lambda T: (lambda a, b, c: cos(2 * a) ** 2 + cos(2 * b) ** 2 + cos(2 * c) ** 2 - 1 - 2 * cos(2 * a) * cos(2 * b) * cos(2 * c))(*T[:3]))(tri()))

A(10, 't10w16', 'রা. বো. ০২', r'$A+B+C=π$ হলে প্রমাণ কর যে, $sinA+sinB+sinC=4cos\frac{A}{2}cos\frac{B}{2}cos\frac{C}{2}$', [
    r'$sinA+sinB=2sin\frac{A+B}{2}cos\frac{A-B}{2}$;   $\frac{A+B}{2}=\frac{π}{2}-\frac{C}{2}$  ⇒  $sin\frac{A+B}{2}=cos\frac{C}{2}$',
    r'$sinC=2sin\frac{C}{2}cos\frac{C}{2}$;   $sin\frac{C}{2}=cos\frac{A+B}{2}$   ⇒   $sinC=2cos\frac{C}{2}cos\frac{A+B}{2}$',
    r'বামপক্ষ $=2cos\frac{C}{2}[cos\frac{A-B}{2}+cos\frac{A+B}{2}]=2cos\frac{C}{2}·2cos\frac{A}{2}cos\frac{B}{2}=[[4cos\frac{A}{2}cos\frac{B}{2}cos\frac{C}{2}]]$'],
  lambda: (lambda T: (lambda a, b, c: sin(a) + sin(b) + sin(c) - 4 * cos(a / 2) * cos(b / 2) * cos(c / 2))(*T[:3]))(tri()))

A(10, 't10w15', 'য. বো. ০৮', r'$A+B+C=π$ হলে প্রমাণ কর যে, $sinA+sinB-sinC=4sin\frac{A}{2}sin\frac{B}{2}cos\frac{C}{2}$', [
    r'$sinA+sinB=2sin\frac{A+B}{2}cos\frac{A-B}{2}=2cos\frac{C}{2}cos\frac{A-B}{2}$',
    r'$sinC=2sin\frac{C}{2}cos\frac{C}{2}=2cos\frac{C}{2}cos\frac{A+B}{2}$   ($sin\frac{C}{2}=cos\frac{A+B}{2}$)',
    r'বামপক্ষ $=2cos\frac{C}{2}[cos\frac{A-B}{2}-cos\frac{A+B}{2}]=2cos\frac{C}{2}·2sin\frac{A}{2}sin\frac{B}{2}=[[4sin\frac{A}{2}sin\frac{B}{2}cos\frac{C}{2}]]$'],
  lambda: (lambda T: (lambda a, b, c: sin(a) + sin(b) - sin(c) - 4 * sin(a / 2) * sin(b / 2) * cos(c / 2))(*T[:3]))(tri()))

A(10, 't10w17', 'সি. বো. ১৯, ১৩; ঢা. বো. ১২, ০১; কু. বো. ০৬; চ. বো. ০৬; ব. বো. ১২', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cosA+cosB+cosC=1+4sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}$', [
    r'$cosA+cosB=2cos\frac{A+B}{2}cos\frac{A-B}{2}=2sin\frac{C}{2}cos\frac{A-B}{2}$   ($cos\frac{A+B}{2}=sin\frac{C}{2}$)',
    r'$cosC=1-2sin^{2}\frac{C}{2}=1-2sin\frac{C}{2}cos\frac{A+B}{2}$',
    r'বামপক্ষ $=1+2sin\frac{C}{2}[cos\frac{A-B}{2}-cos\frac{A+B}{2}]=1+2sin\frac{C}{2}·2sin\frac{A}{2}sin\frac{B}{2}=[[1+4sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]$'],
  lambda: (lambda T: (lambda a, b, c: cos(a) + cos(b) + cos(c) - 1 - 4 * sin(a / 2) * sin(b / 2) * sin(c / 2))(*T[:3]))(tri()))

A(10, 't10w24', 'য. বো. ২২', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cos^{2}\frac{A}{2}+cos^{2}\frac{B}{2}+cos^{2}\frac{C}{2}=2+2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}$', [
    r'$cos^{2}\frac{A}{2}+cos^{2}\frac{B}{2}=1+\frac{1}{2}(cosA+cosB)=1+cos\frac{A+B}{2}cos\frac{A-B}{2}=1+sin\frac{C}{2}cos\frac{A-B}{2}$',
    r'$cos^{2}\frac{C}{2}=1-sin^{2}\frac{C}{2}=1-sin\frac{C}{2}cos\frac{A+B}{2}$',
    r'বামপক্ষ $=2+sin\frac{C}{2}[cos\frac{A-B}{2}-cos\frac{A+B}{2}]=2+sin\frac{C}{2}·2sin\frac{A}{2}sin\frac{B}{2}=[[2+2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]$'],
  lambda: (lambda T: (lambda a, b, c: cos(a / 2) ** 2 + cos(b / 2) ** 2 + cos(c / 2) ** 2 - 2 - 2 * sin(a / 2) * sin(b / 2) * sin(c / 2))(*T[:3]))(tri()))

# ======================================================= T-11
A(11, 't11w4', 'য. বো. ০৯, ০৩', r'$A+B+C=π$ এবং $cosA=cosBcosC$ হলে প্রমাণ কর যে, $cotBcotC=\frac{1}{2}$ অথবা $tanBtanC=2$', [
    r'$A=π-(B+C)$  ⇒  $cosA=-cos(B+C)=sinBsinC-cosBcosC$',
    r'শর্ত বসিয়ে:  $cosBcosC=sinBsinC-cosBcosC$   ⇒   $2cosBcosC=sinBsinC$',
    r'উভয়পক্ষকে $cosBcosC$ দিয়ে ভাগ:   $tanBtanC=2$   ⇒   $cotBcotC=\frac{1}{2}$   ⇒   $[[tanBtanC=2]]$'],
  lambda: (lambda b: (lambda c: (lambda a: mx(a + b + c - pi, cos(a) - cos(b) * cos(c)) if a > 0 else 0)(acos(cos(b) * cos(c))))(atan(2 / tan(b))))(R.uniform(.3, 1.2)))

# ======================================================= T-12
A(12, 't12w15', 'ব. বো. ২৫ (i)', r'$ABC$ ত্রিভুজের (i) বাহুগুলোর দৈর্ঘ্য $3, 5, 6$ হলে ক্ষুদ্রতম কোণ নির্ণয় কর।   (ii) বাহুগুলোর দৈর্ঘ্য $9.3, 6.2, 12.7$ হলে বৃহত্তম কোণ নির্ণয় কর।', [
    r'ক্ষুদ্রতম বাহুর বিপরীতে ক্ষুদ্রতম কোণ, বৃহত্তম বাহুর বিপরীতে বৃহত্তম কোণ;   কোসাইন সূত্র: $cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}$',
    r'(i)  $a=3$ এর বিপরীত কোণ:   $cosA=\frac{5^{2}+6^{2}-3^{2}}{2·5·6}=\frac{25+36-9}{60}=\frac{52}{60}=\frac{13}{15}$   ⇒   $A=cos^{-1}\frac{13}{15}≈29.93°≈[[29°56′]]$',
    r'(ii)  $c=12.7$ এর বিপরীত কোণ:   $cosC=\frac{9.3^{2}+6.2^{2}-12.7^{2}}{2·9.3·6.2}=\frac{86.49+38.44-161.29}{115.32}=\frac{-36.36}{115.32}≈-0.3153$',
    r'$cosC<0$ ⇒ $C$ স্থূলকোণ;   $C=cos^{-1}(-0.3153)≈108.38°≈[[108°23′]]$'],
  lambda: mx(round(degrees(acos(13 / 15)), 2) - 29.93, round(degrees(acos((9.3 ** 2 + 6.2 ** 2 - 12.7 ** 2) / (2 * 9.3 * 6.2))), 2) - 108.38))

A(12, 't12w16', 'ব. বো. ১৯', r'$ABC$ ত্রিভুজে $a=\sqrt{3}b$ এবং $A=2B$ হলে ত্রিভুজটির কোণগুলো নির্ণয় কর।', [
    r'সাইন সূত্র:  $\frac{a}{b}=\frac{sinA}{sinB}=\frac{sin2B}{sinB}=\frac{2sinBcosB}{sinB}=2cosB$',
    r'$\frac{a}{b}=\sqrt{3}$  ⇒  $2cosB=\sqrt{3}$  ⇒  $cosB=\frac{\sqrt{3}}{2}$  ⇒  $B=30°$',
    r'$A=2B=60°$,   $C=180°-60°-30°=90°$   ⇒   $[[A=60°, B=30°, C=90°]]$'],
  lambda: sin(d(60)) / sin(d(30)) - sqrt(3))

# ======================================================= T-13
A(13, 't13w2', 'সি. বো. ২৩ (i); কু. বো. ২৫ (ii)', r'ত্রিভুজের ক্ষেত্রফল নির্ণয় কর যেখানে (i) $b=7.8$, $c=8.6$, $A=45°$   (ii) $a=2.5$, $c=3.5$, $B=100°$', [
    r'দুই বাহু ও অন্তর্ভুক্ত কোণ দেওয়া  ⇒  $Δ=\frac{1}{2}bc\,sinA=\frac{1}{2}ca\,sinB$',
    r'(i)  $Δ=\frac{1}{2}×7.8×8.6×sin45°=33.54×0.7071≈[[23.72]]$ বর্গ একক',
    r'(ii)  $Δ=\frac{1}{2}×2.5×3.5×sin100°=4.375×0.9848≈[[4.31]]$ বর্গ একক'],
  lambda: mx(round(.5 * 7.8 * 8.6 * sin(d(45)), 2) - 23.72, round(.5 * 2.5 * 3.5 * sin(d(100)), 2) - 4.31))

A(13, 't13w3', 'ঢা. বো. ১৪; সি. বো. ০৭', r'ত্রিভুজের ক্ষেত্রফল নির্ণয় কর যেখানে $a=\frac{y}{z}+\frac{z}{x}$, $b=\frac{z}{x}+\frac{x}{y}$, $c=\frac{x}{y}+\frac{y}{z}$', [
    r'ধরি $p=\frac{x}{y}$, $q=\frac{y}{z}$, $r=\frac{z}{x}$  ⇒  $pqr=1$;   $a=q+r$,  $b=r+p$,  $c=p+q$',
    r'$s=\frac{a+b+c}{2}=p+q+r$;    $s-a=p$,   $s-b=q$,   $s-c=r$',
    r'হেরনের সূত্র:  $Δ=\sqrt{s(s-a)(s-b)(s-c)}=\sqrt{(p+q+r)pqr}=\sqrt{p+q+r}$',
    r'∴  $Δ=[[\sqrt{\frac{x}{y}+\frac{y}{z}+\frac{z}{x}}]]$ বর্গ একক'],
  lambda: (lambda x, y, z: (lambda a, b, c: (lambda s: sqrt(s * (s - a) * (s - b) * (s - c)) - sqrt(x / y + y / z + z / x))((a + b + c) / 2))(y / z + z / x, z / x + x / y, x / y + y / z))(R.uniform(1, 2), R.uniform(1, 2), R.uniform(1, 2)))

# ======================================================= T-14
A(14, 't14w2', 'ব. বো. ১৩; সি. বো. ০৫; ঢা. বো. ২৩; য. বো. ১০; চ. বো. ০৭', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $a=b\,cosC+c\,cosB$  (প্রক্ষেপণ সূত্র)', [
    r'অঙ্কন: $A$ থেকে $BC$ (বা বর্ধিত $BC$) এর উপর লম্ব $AD$ আঁকি',
    r'$B$ ও $C$ সূক্ষ্মকোণ হলে $D$ বিন্দু $BC$ এর উপর:   $ΔABD$ এ $BD=c\,cosB$,   $ΔACD$ এ $DC=b\,cosC$   ⇒   $a=BD+DC=c\,cosB+b\,cosC$',
    r'$C$ স্থূলকোণ হলে $D$ বিন্দু বর্ধিত $BC$ এর উপর:   $CD=b\,cos(180°-C)=-b\,cosC$   ⇒   $a=BD-CD=c\,cosB+b\,cosC$',
    r'$C=90°$ হলে $D=C$, $cosC=0$:   $a=c\,cosB=b\,cosC+c\,cosB$',
    r'∴  সব ক্ষেত্রে  $[[a=b\,cosC+c\,cosB]]$'],
  lambda: (lambda T: T[3] - T[4] * cos(T[2]) - T[5] * cos(T[1]))(tri()))

A(14, 't14w3', 'য. বো. ১৪, ১১, ০৮, ০১; ব. বো. ১১, ০৭; চ. বো. ১৩, ১০, ০১', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}$  (কোসাইন সূত্র)', [
    r'প্রক্ষেপণ সূত্র (আগের সমস্যা):  $a=b\,cosC+c\,cosB$,   $b=c\,cosA+a\,cosC$,   $c=a\,cosB+b\,cosA$',
    r'যথাক্রমে $a$, $b$, $c$ দিয়ে গুণ:  $a^{2}=ab\,cosC+ca\,cosB$,   $b^{2}=bc\,cosA+ab\,cosC$,   $c^{2}=ca\,cosB+bc\,cosA$',
    r'$b^{2}+c^{2}-a^{2}=bc\,cosA+ab\,cosC+ca\,cosB+bc\,cosA-ab\,cosC-ca\,cosB=2bc\,cosA$',
    r'∴  $[[cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}]]$'],
  lambda: (lambda T: cos(T[0]) - (T[4] ** 2 + T[5] ** 2 - T[3] ** 2) / (2 * T[4] * T[5]))(tri()))

A(14, 't14w4', 'রা. বো. ১২, ০৮, ০৬, ০৪; চ. বো. ১৪, ১২, ০৯, ০৫; কু. বো. ১৫, ১০, ০৬', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $\frac{a}{sinA}=\frac{b}{sinB}=\frac{c}{sinC}=2R$, যেখানে $R$ পরিব্যাসার্ধ  (সাইন সূত্র)', [
    r'অঙ্কন: পরিকেন্দ্র $O$;  $B$ থেকে ব্যাস $BD$ আঁকি ($BD=2R$) এবং $C$, $D$ যোগ করি;  অর্ধবৃত্তস্থ কোণ বলে $∠BCD=90°$',
    r'$A$ সূক্ষ্মকোণ হলে $∠BDC=∠BAC=A$ (একই চাপ $BC$ এর উপর বৃত্তস্থ কোণ);  $ΔBCD$ এ  $sinA=\frac{BC}{BD}=\frac{a}{2R}$',
    r'$A$ স্থূলকোণ হলে $ABDC$ বৃত্তস্থ চতুর্ভুজ ⇒ $∠BDC=180°-A$ ⇒ $\frac{a}{2R}=sin(180°-A)=sinA$;   $A=90°$ হলে $a=2R$, $sinA=1$',
    r'⇒  $\frac{a}{sinA}=2R$;   একইভাবে $\frac{b}{sinB}=2R$,  $\frac{c}{sinC}=2R$   ⇒   $[[\frac{a}{sinA}=\frac{b}{sinB}=\frac{c}{sinC}=2R]]$'],
  lambda: (lambda T: mx(T[3] / sin(T[0]) - 2 * T[6], T[4] / sin(T[1]) - 2 * T[6]))(tri()))

A(14, 't14w5', 'ঢা. বো. ১২, ০৫; ব. বো. ১২, ১০', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, ক্ষেত্রফল $Δ=\sqrt{s(s-a)(s-b)(s-c)}$, পরিব্যাসার্ধ $R=\frac{abc}{4Δ}$ এবং অন্তর্ব্যাসার্ধ $r=\frac{Δ}{s}$', [
    r'$2sin^{2}\frac{A}{2}=1-cosA=1-\frac{b^{2}+c^{2}-a^{2}}{2bc}=\frac{a^{2}-(b-c)^{2}}{2bc}=\frac{(a-b+c)(a+b-c)}{2bc}=\frac{2(s-b)·2(s-c)}{2bc}$  ⇒  $sin\frac{A}{2}=\sqrt{\frac{(s-b)(s-c)}{bc}}$',
    r'$2cos^{2}\frac{A}{2}=1+cosA=\frac{(b+c)^{2}-a^{2}}{2bc}=\frac{2s·2(s-a)}{2bc}$  ⇒  $cos\frac{A}{2}=\sqrt{\frac{s(s-a)}{bc}}$',
    r'$Δ=\frac{1}{2}bc\,sinA=\frac{1}{2}bc·2sin\frac{A}{2}cos\frac{A}{2}=bc\sqrt{\frac{(s-b)(s-c)}{bc}·\frac{s(s-a)}{bc}}=[[\sqrt{s(s-a)(s-b)(s-c)}]]$',
    r'$R$:  সাইন সূত্রে $sinA=\frac{a}{2R}$  ⇒  $Δ=\frac{1}{2}bc·\frac{a}{2R}=\frac{abc}{4R}$  ⇒  $[[R=\frac{abc}{4Δ}]]$',
    r'$r$:  অন্তঃকেন্দ্র $I$ থেকে প্রতিটি বাহুর দূরত্ব $r$  ⇒  $Δ=ΔIBC+ΔICA+ΔIAB=\frac{1}{2}ar+\frac{1}{2}br+\frac{1}{2}cr=rs$  ⇒  $[[r=\frac{Δ}{s}]]$'],
  lambda: (lambda T: (lambda s: sqrt(s * (s - T[3]) * (s - T[4]) * (s - T[5])) - .5 * T[4] * T[5] * sin(T[0]))((T[3] + T[4] + T[5]) / 2))(tri()))

A(14, 't14w12', 'ব. বো. ০৫; মা. বো. ০০', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $sinA+sinB+sinC=\frac{s}{R}$', [
    r'সাইন সূত্র:  $a=2R\,sinA$  ⇒  $sinA=\frac{a}{2R}$;   একইভাবে $sinB=\frac{b}{2R}$,  $sinC=\frac{c}{2R}$',
    r'বামপক্ষ $=\frac{a+b+c}{2R}=\frac{2s}{2R}=[[\frac{s}{R}]]$ = ডানপক্ষ'],
  lambda: (lambda T: sin(T[0]) + sin(T[1]) + sin(T[2]) - (T[3] + T[4] + T[5]) / 2 / T[6])(tri()))

A(14, 't14w22', 'রা. বো. ০৭, ০২; য. বো. ১২, ০৭', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $a^{2}(cos^{2}B-cos^{2}C)+b^{2}(cos^{2}C-cos^{2}A)+c^{2}(cos^{2}A-cos^{2}B)=0$', [
    r'$cos^{2}B-cos^{2}C=(1-sin^{2}B)-(1-sin^{2}C)=sin^{2}C-sin^{2}B$;   $a=2R\,sinA$  ⇒  $a^{2}=4R^{2}sin^{2}A$',
    r'বামপক্ষ $=4R^{2}[sin^{2}A(sin^{2}C-sin^{2}B)+sin^{2}B(sin^{2}A-sin^{2}C)+sin^{2}C(sin^{2}B-sin^{2}A)]$',
    r'$=4R^{2}[sin^{2}Asin^{2}C-sin^{2}Asin^{2}B+sin^{2}Bsin^{2}A-sin^{2}Bsin^{2}C+sin^{2}Csin^{2}B-sin^{2}Csin^{2}A]=4R^{2}×0=[[0]]$'],
  lambda: (lambda T: T[3] ** 2 * (cos(T[1]) ** 2 - cos(T[2]) ** 2) + T[4] ** 2 * (cos(T[2]) ** 2 - cos(T[0]) ** 2) + T[5] ** 2 * (cos(T[0]) ** 2 - cos(T[1]) ** 2))(tri()))

A(14, 't14w33', 'রা. বো. ০৫', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $a\,sin\frac{A}{2}sin\frac{B-C}{2}+b\,sin\frac{B}{2}sin\frac{C-A}{2}+c\,sin\frac{C}{2}sin\frac{A-B}{2}=0$', [
    r'$\frac{A}{2}=\frac{π}{2}-\frac{B+C}{2}$  ⇒  $sin\frac{A}{2}=cos\frac{B+C}{2}$;    $2cosXsinY=sin(X+Y)-sin(X-Y)$',
    r'$sin\frac{A}{2}sin\frac{B-C}{2}=cos\frac{B+C}{2}sin\frac{B-C}{2}=\frac{1}{2}(sinB-sinC)$;   $a=2R\,sinA$',
    r'⇒  প্রথম পদ $=R\,sinA(sinB-sinC)$;   একইভাবে দ্বিতীয় পদ $=R\,sinB(sinC-sinA)$,  তৃতীয় পদ $=R\,sinC(sinA-sinB)$',
    r'বামপক্ষ $=R[sinAsinB-sinAsinC+sinBsinC-sinBsinA+sinCsinA-sinCsinB]=[[0]]$'],
  lambda: (lambda T: T[3] * sin(T[0] / 2) * sin((T[1] - T[2]) / 2) + T[4] * sin(T[1] / 2) * sin((T[2] - T[0]) / 2) + T[5] * sin(T[2] / 2) * sin((T[0] - T[1]) / 2))(tri()))

A(14, 't14w21', 'চ. বো. ১৩; য. বো. ১৩, ১০; ঢা. বো. ১২, ০২; ব. বো. ০৩; মা. বো. ১১', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $\frac{b+c}{a}sin\frac{A}{2}=cos\frac{B-C}{2}$', [
    r'সাইন সূত্র:  $\frac{b+c}{a}=\frac{sinB+sinC}{sinA}=\frac{2sin\frac{B+C}{2}cos\frac{B-C}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}$',
    r'$sin\frac{B+C}{2}=sin(\frac{π}{2}-\frac{A}{2})=cos\frac{A}{2}$   ⇒   $\frac{b+c}{a}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$',
    r'উভয়পক্ষকে $sin\frac{A}{2}$ দিয়ে গুণ:   $[[\frac{b+c}{a}sin\frac{A}{2}=cos\frac{B-C}{2}]]$'],
  lambda: (lambda T: (T[4] + T[5]) / T[3] * sin(T[0] / 2) - cos((T[1] - T[2]) / 2))(tri()))

A(14, 't14w32', 'ঢা. বো. ১১', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $a\,sin(\frac{A}{2}+C)=(b+c)sin\frac{A}{2}$', [
    r'$\frac{A}{2}+C=\frac{π-B-C}{2}+C=\frac{π}{2}-\frac{B-C}{2}$   ⇒   $sin(\frac{A}{2}+C)=cos\frac{B-C}{2}$',
    r'আগের সমস্যা থেকে:  $\frac{b+c}{a}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$  ⇒  $a\,cos\frac{B-C}{2}=(b+c)sin\frac{A}{2}$',
    r'∴  $[[a\,sin(\frac{A}{2}+C)=(b+c)sin\frac{A}{2}]]$'],
  lambda: (lambda T: T[3] * sin(T[0] / 2 + T[2]) - (T[4] + T[5]) * sin(T[0] / 2))(tri()))

A(14, 't14w25', 'মা. বো. ০১', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $(b-c)cot\frac{A}{2}+(c-a)cot\frac{B}{2}+(a-b)cot\frac{C}{2}=0$', [
    r'$tan\frac{A}{2}=\frac{sin\frac{A}{2}}{cos\frac{A}{2}}=\sqrt{\frac{(s-b)(s-c)}{s(s-a)}}=\frac{\sqrt{s(s-a)(s-b)(s-c)}}{s(s-a)}=\frac{Δ}{s(s-a)}$  ⇒  $cot\frac{A}{2}=\frac{s(s-a)}{Δ}$',
    r'একইভাবে $cot\frac{B}{2}=\frac{s(s-b)}{Δ}$,   $cot\frac{C}{2}=\frac{s(s-c)}{Δ}$',
    r'বামপক্ষ $=\frac{s}{Δ}[(b-c)(s-a)+(c-a)(s-b)+(a-b)(s-c)]=\frac{s}{Δ}[s(b-c+c-a+a-b)-\{a(b-c)+b(c-a)+c(a-b)\}]$',
    r'$a(b-c)+b(c-a)+c(a-b)=ab-ac+bc-ab+ac-bc=0$   ⇒   বামপক্ষ $=\frac{s}{Δ}[0-0]=[[0]]$'],
  lambda: (lambda T: (T[4] - T[5]) * cot(T[0] / 2) + (T[5] - T[3]) * cot(T[1] / 2) + (T[3] - T[4]) * cot(T[2] / 2))(tri()))

A(14, 't14w15', 'ঢা. বো. ০৮, ২৩; কু. বো. ২২; ব. বো. ১৩; চ. বো. ১৩, ০৯', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $a(cosB+cosC)=2(b+c)sin^{2}\frac{A}{2}$', [
    r'$a=2R\,sinA=4R\,sin\frac{A}{2}cos\frac{A}{2}$;    $cosB+cosC=2cos\frac{B+C}{2}cos\frac{B-C}{2}=2sin\frac{A}{2}cos\frac{B-C}{2}$',
    r'বামপক্ষ $=8R\,sin^{2}\frac{A}{2}cos\frac{A}{2}cos\frac{B-C}{2}$',
    r'$b+c=2R(sinB+sinC)=4R\,sin\frac{B+C}{2}cos\frac{B-C}{2}=4R\,cos\frac{A}{2}cos\frac{B-C}{2}$',
    r'ডানপক্ষ $=2·4R\,cos\frac{A}{2}cos\frac{B-C}{2}·sin^{2}\frac{A}{2}=8R\,sin^{2}\frac{A}{2}cos\frac{A}{2}cos\frac{B-C}{2}$ = বামপক্ষ   ⇒   $[[a(cosB+cosC)=2(b+c)sin^{2}\frac{A}{2}]]$'],
  lambda: (lambda T: T[3] * (cos(T[1]) + cos(T[2])) - 2 * (T[4] + T[5]) * sin(T[0] / 2) ** 2)(tri()))

A(14, 't14w17', 'কু. বো. ০৯', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $c^{2}=(a-b)^{2}cos^{2}\frac{C}{2}+(a+b)^{2}sin^{2}\frac{C}{2}$', [
    r'ডানপক্ষ $=(a^{2}+b^{2})(cos^{2}\frac{C}{2}+sin^{2}\frac{C}{2})-2ab(cos^{2}\frac{C}{2}-sin^{2}\frac{C}{2})$',
    r'$cos^{2}\frac{C}{2}+sin^{2}\frac{C}{2}=1$,    $cos^{2}\frac{C}{2}-sin^{2}\frac{C}{2}=cosC$   ⇒   ডানপক্ষ $=a^{2}+b^{2}-2ab\,cosC$',
    r'কোসাইন সূত্র:  $c^{2}=a^{2}+b^{2}-2ab\,cosC$   ⇒   $[[c^{2}=(a-b)^{2}cos^{2}\frac{C}{2}+(a+b)^{2}sin^{2}\frac{C}{2}]]$'],
  lambda: (lambda T: T[5] ** 2 - (T[3] - T[4]) ** 2 * cos(T[2] / 2) ** 2 - (T[3] + T[4]) ** 2 * sin(T[2] / 2) ** 2)(tri()))
