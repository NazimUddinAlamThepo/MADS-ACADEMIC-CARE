# -*- coding: utf-8 -*-
# Split the T-01..T-03 lecture sheet into one module per type; the practice-only items get full solutions.
import ch7
D0, SREF = ch7.D, dict(ch7.SREF)
NEW = {
 # T-01
 ('after', 'MCQ 6'): [('MCQ 3', r'$n∈ℤ$ হলে $tan\{\frac{nπ}{2}+(-1)^{n}\frac{π}{4}\}=?$    (a) $-1$   (b) $1$   (c) $0$   (d) $2$', '', [
   r'**n জোড়,**  $n=2k$:   $tan\{kπ+\frac{π}{4}\}=tan\frac{π}{4}=1$   ($tan$ এর পর্যায় $π$)',
   r'**n বিজোড়,**  $n=2k+1$:   $tan\{kπ+\frac{π}{2}-\frac{π}{4}\}=tan\{kπ+\frac{π}{4}\}=tan\frac{π}{4}=1$',
   r'⇒  সব পূর্ণসংখ্যা $n$ এর জন্য মান $[[1]]$    ⇒  **(b)**']),
  ('MCQ 7', r"$tanθ=\frac{5}{12}$ এবং $cosθ$ ধনাত্মক হলে $\frac{sinθ+cos(-θ)}{sec(-θ)+tanθ}$ এর মান—    (a) $\frac{34}{39}$   (b) $\frac{34}{40}$   (c) $\frac{30}{39}$   (d) $\frac{35}{50}$", "BUET'11-12", [
   r'$tanθ>0$ ও $cosθ>0$  ⇒  $θ$ ১ম চতুর্ভাগে;   অতিভুজ $=\sqrt{5^{2}+12^{2}}=13$',
   r'⇒  $sinθ=\frac{5}{13}$,   $cosθ=\frac{12}{13}$,   $secθ=\frac{13}{12}$',
   r'$cos(-θ)=cosθ$,   $sec(-θ)=secθ$  ⇒  রাশি $=\frac{sinθ+cosθ}{secθ+tanθ}=\frac{\frac{5}{13}+\frac{12}{13}}{\frac{13}{12}+\frac{5}{12}}=\frac{\frac{17}{13}}{\frac{18}{12}}$',
   r'$=\frac{17}{13}×\frac{12}{18}=\frac{17}{13}×\frac{2}{3}=[[\frac{34}{39}]]$    ⇒  **(a)**'])],
 # T-02
 ('after', 'লিখিত 4'): [('লিখিত 5', r'দেখাও যে, (i) $tan\frac{π}{20}tan\frac{3π}{20}tan\frac{5π}{20}tan\frac{7π}{20}tan\frac{9π}{20}=1$   (ii) $cot\frac{π}{20}cot\frac{3π}{20}cot\frac{5π}{20}cot\frac{7π}{20}cot\frac{9π}{20}=1$', 'ব. বো. ০৩', [
   r'**পূরক জোড়া:**   $\frac{π}{20}+\frac{9π}{20}=\frac{π}{2}$,   $\frac{3π}{20}+\frac{7π}{20}=\frac{π}{2}$,   মাঝের পদ $\frac{5π}{20}=\frac{π}{4}$',
   r'$tan\frac{9π}{20}=tan\left(\frac{π}{2}-\frac{π}{20}\right)=cot\frac{π}{20}$;      $tan\frac{7π}{20}=tan\left(\frac{π}{2}-\frac{3π}{20}\right)=cot\frac{3π}{20}$',
   r'**(i)**  বামপক্ষ $=\left(tan\frac{π}{20}cot\frac{π}{20}\right)\left(tan\frac{3π}{20}cot\frac{3π}{20}\right)tan\frac{π}{4}=1·1·1=[[1]]$ = ডানপক্ষ',
   r'**(ii)**  প্রতিটি $cot=\frac{1}{tan}$  ⇒  বামপক্ষ $=\frac{1}{tan\frac{π}{20}tan\frac{3π}{20}tan\frac{5π}{20}tan\frac{7π}{20}tan\frac{9π}{20}}=\frac{1}{1}=[[1]]$ = ডানপক্ষ'])],
 ('before', 'MCQ 2'): [('MCQ 1', r'$cos^{2}10°+cos^{2}20°+cos^{2}30°+…+cos^{2}80°=?$    (a) $1$   (b) $4$   (c) $8$   (d) $2$', '', [
   r'পদসংখ্যা $=\frac{80-10}{10}+1=8$;   জোড়া:  $(10°, 80°), (20°, 70°), (30°, 60°), (40°, 50°)$',
   r'$cos^{2}80°=cos^{2}(90°-10°)=sin^{2}10°$  ⇒  $cos^{2}10°+cos^{2}80°=cos^{2}10°+sin^{2}10°=1$',
   r'প্রতিটি জোড়া $=1$,  জোড়া $4$টি  ⇒  যোগফল $=[[4]]$    ⇒  **(b)**'])],
 # T-03
 ('after', 'লিখিত 16'): [('লিখিত 17', r'প্রমাণ কর যে, $sin(n+1)x\,cos(n-1)x-cos(n+1)x\,sin(n-1)x=sin2x$', '', [
   r'ধরি $P=(n+1)x$,  $Q=(n-1)x$',
   r'বামপক্ষ $=sinP\,cosQ-cosP\,sinQ=sin(P-Q)$   [$sin(A-B)$ সূত্র]',
   r'$P-Q=(n+1)x-(n-1)x=nx+x-nx+x=2x$',
   r'⇒  বামপক্ষ $=[[sin2x]]$ = ডানপক্ষ'])],
 ('after', 'লিখিত 23'): [('লিখিত 24', r'প্রমাণ কর যে, $\frac{tan(3θ-2φ)+tan2φ}{1-tan(3θ-2φ)tan2φ}=tan3θ$', '', [
   r'ধরি $A=3θ-2φ$,  $B=2φ$',
   r'বামপক্ষ $=\frac{tanA+tanB}{1-tanA\,tanB}=tan(A+B)$   [$tan(A+B)$ সূত্র]',
   r'$A+B=3θ-2φ+2φ=3θ$',
   r'⇒  বামপক্ষ $=[[tan3θ]]$ = ডানপক্ষ'])],
}
REC = ch7.D[95]

def build(t):
    hs = [i for i, d in enumerate(D0) if d[0] == 'H'] + [94]
    seg = list(D0[hs[t - 1]:hs[t]])
    seg = [d for d in seg if d[0] != 'P']
    out = []
    for d in seg:
        ref = SREF.get(d[1]) if d[0] == 'X' else None
        for (pos, r), items in NEW.items():
            if pos == 'before' and r == ref and any_in(items, t):
                out += mk(items)
        out.append(d)
        for (pos, r), items in NEW.items():
            if pos == 'after' and r == ref and any_in(items, t):
                out += mk(items)
    rows = {1: [1, 2], 2: [3, 4], 3: [5, 6, 7, 8]}[t]
    out += [('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'), ('REC', [REC[1][0]] + [REC[1][i] for i in rows])]
    return out

OWN = {1: {'MCQ 3', 'MCQ 7'}, 2: {'লিখিত 5', 'MCQ 1'}, 3: {'লিখিত 17', 'লিখিত 24'}}
CUR = [0]
def any_in(items, t): return all(i[0] in OWN[t] for i in items)
def mk(items):
    res = []
    for ref, q, tag, lines in items:
        SREF[q] = ref; res.append(('X', q, tag, lines))
    return res
