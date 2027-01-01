# -*- coding: utf-8 -*-
START = 0
KIND = 'Solve'
XLAB = 'সমস্যা'
TITLE = 'Solve Sheet : লিমিট ও মূল নিয়মে অন্তরীকরণ (বোর্ড প্রশ্ন ২০২১–২০২৫)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৯ : অন্তরীকরণ', 'বোর্ড প্রশ্ন ২০২১–২০২৫']
OUT = 'd9'
D = []
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
BD = {'D': 'ঢাকা', 'B': 'বরিশাল', 'Y': 'যশোর', 'S': 'সিলেট', 'C': 'চট্টগ্রাম', 'K': 'কুমিল্লা', 'J': 'দিনাজপুর',
      'R': 'রাজশাহী', 'M': 'ময়মনসিংহ'}


def T(*refs):
    """refs like 'D25 C7ক' or 'B25 M24'"""
    out = []
    for r in refs:
        b, kind = r.split()
        yr = '20' + b[1:]
        k = 'CQ-' + kind[1:] if kind[0] == 'C' else 'MCQ-' + kind[1:]
        out.append(('%s বোর্ড %s, %s' % (BD[b[0]], yr, k)).translate(BN))
    return ';  '.join(out)


def X(q, lines, tag=''):
    D.append(('X', q, tag, lines))


def MCQ(q, opts, lines, ans, tag):
    o = '    '.join('%s) %s' % (a, b) for a, b in zip('কখগঘ', opts))
    X(q + '      ' + o, lines + ['**সঠিক উত্তর :  %s**' % ans], tag)


L0 = r'\lim_{x\to 0}'
LI = r'\lim_{x\to ∞}'
LH = r'\lim_{h\to 0}'

# =========================================================== সূত্র
D += [('H', 'প্রয়োজনীয় সূত্র ও মৌলিক লিমিট')]

D += [('C', '১.  মৌলিক লিমিট ও তাদের সাধারণ রূপ   (সব ক্ষেত্রে $x\\to 0$, যদি না অন্যভাবে বলা থাকে)')]
D += [('TABW', [1900, 4200, 4898], [
    ['ধরন', 'মৌলিক সূত্র', 'সাধারণ রূপ  ($a,b\\neq 0$)'],
    ['ত্রিকোণমিতিক', r'$' + L0 + r'\frac{sinx}{x}=1$,    $' + L0 + r'\frac{tanx}{x}=1$', r'$' + L0 + r'\frac{sinax}{bx}=\frac{a}{b}$,    $' + L0 + r'\frac{tanax}{sinbx}=\frac{a}{b}$'],
    ['$1-cos$ আকার', r'$' + L0 + r'\frac{1-cosx}{x^{2}}=\frac{1}{2}$', r'$' + L0 + r'\frac{1-cosax}{x^{2}}=\frac{a^{2}}{2}$'],
    ['বিপরীত ত্রিকোণমিতিক', r'$' + L0 + r'\frac{sin^{-1}x}{x}=1$,    $' + L0 + r'\frac{tan^{-1}x}{x}=1$', r'$' + L0 + r'\frac{sin^{-1}ax}{bx}=\frac{a}{b}$,    $' + L0 + r'\frac{tan^{-1}ax}{bx}=\frac{a}{b}$'],
    ['সূচক ($e$)', r'$' + L0 + r'\frac{e^{x}-1}{x}=1$', r'$' + L0 + r'\frac{e^{ax}-1}{bx}=\frac{a}{b}$'],
    ['সূচক ($a^{x}$)', r'$' + L0 + r'\frac{a^{x}-1}{x}=lna$  ($a>0$)', r'$' + L0 + r'\frac{a^{kx}-1}{x}=k\,lna$'],
    ['লগারিদম', r'$' + L0 + r'\frac{ln(1+x)}{x}=1$', r'$' + L0 + r'\frac{ln(1+ax)}{bx}=\frac{a}{b}$'],
    ['$e$ এর সংজ্ঞা', r'$' + LI + r'(1+\frac{1}{x})^{x}=e$,    $' + L0 + r'(1+x)^{\frac{1}{x}}=e$', r'$' + LI + r'(1+\frac{a}{x})^{bx}=e^{ab}$,    $' + L0 + r'(1+ax)^{\frac{b}{x}}=e^{ab}$'],
    ['বীজগাণিতিক', r'$\lim_{x\to a}\frac{x^{n}-a^{n}}{x-a}=na^{n-1}$', r'$\lim_{x\to a}\frac{x^{m}-a^{m}}{x^{n}-a^{n}}=\frac{m}{n}a^{m-n}$'],
    ['ডিগ্রি এককে', r'$x°=\frac{πx}{180}$ রেডিয়ান', r'$' + L0 + r'\frac{sinx°}{x}=\frac{π}{180}$,    $' + L0 + r'\frac{x}{sinx°}=\frac{180}{π}$'],
], 'both')]

D += [('C', '২.  সূত্রগুলো কোথা থেকে আসে')]
D += [('PRF', None, 0, [
    r'**(i)**   $\frac{tanx}{x}=\frac{sinx}{x}·\frac{1}{cosx}\to 1·\frac{1}{1}=1$;      $\frac{sinax}{bx}=\frac{sinax}{ax}·\frac{a}{b}\to \frac{a}{b}$  ($ax\to 0$ বলে)',
    r'**(ii)**   $\frac{1-cosx}{x^{2}}=\frac{2sin^{2}\frac{x}{2}}{4(\frac{x}{2})^{2}}=\frac{1}{2}(\frac{sin\frac{x}{2}}{\frac{x}{2}})^{2}\to \frac{1}{2}$;      একইভাবে $\frac{1-cosax}{x^{2}}=\frac{a^{2}}{2}(\frac{sin\frac{ax}{2}}{\frac{ax}{2}})^{2}\to \frac{a^{2}}{2}$',
    r'**(iii)**   $θ=sin^{-1}x$ ধরলে $x=sinθ$, এবং $x\to 0$ হলে $θ\to 0$   ⇒   $\frac{sin^{-1}x}{x}=\frac{θ}{sinθ}\to 1$   ($tan^{-1}x$ এর জন্য $x=tanθ$)',
    r'**(iv)**   $e^{x}=1+x+\frac{x^{2}}{2!}+…$   ⇒   $\frac{e^{x}-1}{x}=1+\frac{x}{2!}+\frac{x^{2}}{3!}+…\to 1$',
    r'**(v)**   $a^{x}=e^{x\,lna}$   ⇒   $\frac{a^{x}-1}{x}=lna·\frac{e^{x\,lna}-1}{x\,lna}\to lna·1=lna$',
    r'**(vi)**   $\frac{ln(1+x)}{x}=ln(1+x)^{\frac{1}{x}}\to lne=1$',
    r'**(vii)**   $(1+\frac{a}{x})^{bx}$:  $\frac{a}{x}=\frac{1}{t}$ ধরলে $x=at$   ⇒   $(1+\frac{1}{t})^{abt}=\{(1+\frac{1}{t})^{t}\}^{ab}\to e^{ab}$',
    r'**(viii)**   $x^{n}-a^{n}=(x-a)(x^{n-1}+x^{n-2}a+…+a^{n-1})$ — বন্ধনীতে $n$ টি পদ, প্রতিটি $\to a^{n-1}$   ⇒   লিমিট $=na^{n-1}$',
    r'**(ix)**   $\frac{x^{m}-a^{m}}{x^{n}-a^{n}}=\frac{x^{m}-a^{m}}{x-a}÷\frac{x^{n}-a^{n}}{x-a}\to ma^{m-1}÷na^{n-1}=\frac{m}{n}a^{m-n}$',
])]

D += [('C', '৩.  $x\\to ∞$ এ মূলদ ফাংশন  $\\frac{P(x)}{Q(x)}$')]
D += [('TABW', [5000, 5998], [
    ['ঘাতের তুলনা', 'লিমিট'],
    ['লবের ঘাত < হরের ঘাত', r'$0$'],
    ['লবের ঘাত = হরের ঘাত', 'লবের মুখ্য সহগ ÷ হরের মুখ্য সহগ'],
    ['লবের ঘাত > হরের ঘাত', r'$+∞$ বা $-∞$  (সসীম লিমিট নেই)'],
])]
D += [('TIP', r'নিয়মটি আসে লব ও হরকে হরের **সর্বোচ্চ ঘাত** দিয়ে ভাগ করে; তারপর $\frac{1}{x},\frac{1}{x^{2}},…\to 0$ বসালে। বোর্ড পরীক্ষায় এই ভাগ করার ধাপ লিখে দেখাতে হয়।   $a^{x}$ যুক্ত হলে বড় ভিত্তির ঘাত দিয়ে ভাগ করো।')]

D += [('C', '৪.  প্রয়োজনীয় ত্রিকোণমিতিক অভেদ')]
D += [('TABW', [2600, 8398], [
    ['অভেদ', 'সূত্র'],
    ['অর্ধকোণ', r'$1-cosθ=2sin^{2}\frac{θ}{2}$,      $1+cosθ=2cos^{2}\frac{θ}{2}$,      $sin2θ=2sinθ\,cosθ$'],
    ['যোগ থেকে গুণ', r'$sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$,      $cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}$'],
    ['বিয়োগফল', r'$sin(A-B)=sinA\,cosB-cosA\,sinB$,      $tanA-tanB=\frac{sin(A-B)}{cosA\,cosB}$'],
], 'both')]

D += [('C', '৫.  মূল নিয়ম (প্রথম নীতি)')]
D += [('BOX', 0, [r'$f′(x)=' + LH + r'\frac{f(x+h)-f(x)}{h}$',
                  r'$f(x+h)$ লেখো  →  $f(x+h)-f(x)$ সরল করো  →  $h$ দিয়ে ভাগ করে ১ নং টেবিলের কোনো মৌলিক লিমিটের আকারে আনো  →  $h\to 0$ বসাও'])]
D += [('NOTE', r'$\frac{sinx}{x}\to 1$ সহ সব ত্রিকোণমিতিক লিমিট কেবল **রেডিয়ানে** সত্য। কোণ ডিগ্রিতে থাকলে আগে $x°=\frac{πx}{180}$ বসাও।')]

# =========================================================== 1 বীজগাণিতিক
D += [('H', 'বীজগাণিতিক লিমিট (x → a,  0/0 আকার)')]

D += [('BOX', 0, [r'**সূত্র:**   $\lim_{x\to a}\frac{x^{n}-a^{n}}{x-a}=na^{n-1}$     ($n$ যেকোনো মূলদ সংখ্যা)',
                  r'**কৌশল:**  লব ও হর দুটোকেই $(x-a)$ দিয়ে ভাগ করি, তাহলে লব ও হর আলাদা আলাদা ভাবে সূত্রের আকারে আসে।'])]

X(r'$\lim_{x\to a}\frac{x^{\frac{3}{2}}-a^{\frac{3}{2}}}{\sqrt{x}-\sqrt{a}}$ এর মান নির্ণয় কর।', [
    r'$\sqrt{x}=x^{\frac{1}{2}}$,  $\sqrt{a}=a^{\frac{1}{2}}$।   লব ও হরকে $(x-a)$ দিয়ে ভাগ করি:',
    r'প্রদত্ত লিমিট $=\lim_{x\to a}\frac{x^{\frac{3}{2}}-a^{\frac{3}{2}}}{x-a}\;÷\;\lim_{x\to a}\frac{x^{\frac{1}{2}}-a^{\frac{1}{2}}}{x-a}$',
    r'সূত্র প্রয়োগে লব:  $\lim_{x\to a}\frac{x^{\frac{3}{2}}-a^{\frac{3}{2}}}{x-a}=\frac{3}{2}a^{\frac{3}{2}-1}=\frac{3}{2}a^{\frac{1}{2}}$',
    r'সূত্র প্রয়োগে হর:  $\lim_{x\to a}\frac{x^{\frac{1}{2}}-a^{\frac{1}{2}}}{x-a}=\frac{1}{2}a^{\frac{1}{2}-1}=\frac{1}{2}a^{-\frac{1}{2}}$',
    r'লিমিট $=\frac{3}{2}a^{\frac{1}{2}}÷\frac{1}{2}a^{-\frac{1}{2}}=\frac{3}{2}×2×a^{\frac{1}{2}+\frac{1}{2}}=3a$',
    r'∴  নির্ণেয় মান $=[[3a]]$'], T('Y23 C6ক'))

X(r'$\lim_{x\to b}\frac{x^{\frac{9}{2}}-b^{\frac{9}{2}}}{\sqrt{x}-\sqrt{b}}$ নির্ণয় কর।', [
    r'$\sqrt{x}=x^{\frac{1}{2}}$,  $\sqrt{b}=b^{\frac{1}{2}}$।   লব ও হরকে $(x-b)$ দিয়ে ভাগ করি:',
    r'প্রদত্ত লিমিট $=\lim_{x\to b}\frac{x^{\frac{9}{2}}-b^{\frac{9}{2}}}{x-b}\;÷\;\lim_{x\to b}\frac{x^{\frac{1}{2}}-b^{\frac{1}{2}}}{x-b}$',
    r'সূত্র প্রয়োগে লব:  $\lim_{x\to b}\frac{x^{\frac{9}{2}}-b^{\frac{9}{2}}}{x-b}=\frac{9}{2}b^{\frac{9}{2}-1}=\frac{9}{2}b^{\frac{7}{2}}$',
    r'সূত্র প্রয়োগে হর:  $\lim_{x\to b}\frac{x^{\frac{1}{2}}-b^{\frac{1}{2}}}{x-b}=\frac{1}{2}b^{\frac{1}{2}-1}=\frac{1}{2}b^{-\frac{1}{2}}$',
    r'লিমিট $=\frac{9}{2}b^{\frac{7}{2}}÷\frac{1}{2}b^{-\frac{1}{2}}=\frac{9}{2}×2×b^{\frac{7}{2}+\frac{1}{2}}=9b^{4}$',
    r'∴  নির্ণেয় মান $=[[9b^{4}]]$'], T('D21 C5ক'))

MCQ(r'$\lim_{x\to 3}\frac{x^{3}-27}{x^{2}-9}$ এর মান কোনটি?', [r'$∞$', r'$0$', r'$\frac{9}{2}$', r'$6$'], [
    r'$27=3^{3}$,  $9=3^{2}$।   লব ও হরকে $(x-3)$ দিয়ে ভাগ করি:   লিমিট $=\lim_{x\to 3}\frac{x^{3}-3^{3}}{x-3}\;÷\;\lim_{x\to 3}\frac{x^{2}-3^{2}}{x-3}$',
    r'সূত্র প্রয়োগে:   লব $\to 3·3^{2}=27$,    হর $\to 2·3^{1}=6$',
    r'লিমিট $=27÷6=\frac{27}{6}=\frac{9}{2}$'], r'গ) $\frac{9}{2}$', T('S23 M18'))

# =========================================================== 2 অসীম
D += [('H', 'অসীমে লিমিট (x → ∞)')]

MCQ(r'$' + LI + r'\frac{4x^{2}}{4x^{2}-3}=?$', [r'$-1$', r'$-\frac{1}{3}$', r'$1$', r'$16$'], [
    r'লব ও হরকে $x^{2}$ দিয়ে ভাগ করি:   $\frac{4x^{2}}{4x^{2}-3}=\frac{4}{4-\frac{3}{x^{2}}}$',
    r'$x\to ∞$ হলে $\frac{3}{x^{2}}\to 0$   ⇒   লিমিট $=\frac{4}{4-0}=1$'], r'গ) $1$', T('J25 M5'))

MCQ(r'$' + LI + r'\frac{2x^{2}+3x+1}{2x^{2}-4x+2}$ এর মান কত?', [r'$0$', r'$∞$', r'$\frac{1}{2}$', r'$1$'], [
    r'$x^{2}$ দিয়ে ভাগ করে:   $\frac{2+\frac{3}{x}+\frac{1}{x^{2}}}{2-\frac{4}{x}+\frac{2}{x^{2}}}$',
    r'$x\to ∞$:   $\frac{2+0+0}{2-0+0}=1$'], r'ঘ) $1$', T('B23 M6'))

MCQ(r'$' + LI + r'\frac{2x^{2}+6x+7}{3x^{2}-4x+3}$ এর মান—', [r'$-\frac{5}{6}$', r'$-\frac{2}{3}$', r'$\frac{2}{3}$', r'$\frac{3}{5}$'], [
    r'$x^{2}$ দিয়ে ভাগ করে:   $\frac{2+\frac{6}{x}+\frac{7}{x^{2}}}{3-\frac{4}{x}+\frac{3}{x^{2}}}\to \frac{2+0+0}{3-0+0}=\frac{2}{3}$'], r'গ) $\frac{2}{3}$', T('D22 M4'))

MCQ(r'$' + LI + r'\frac{2x+1}{5x^{2}-6}=?$', [r'$\frac{1}{5}$', r'$\frac{2}{5}$', r'$-\frac{1}{6}$', r'$0$'], [
    r'হরের সর্বোচ্চ ঘাত $x^{2}$; লব ও হরকে $x^{2}$ দিয়ে ভাগ করি:   $\frac{\frac{2}{x}+\frac{1}{x^{2}}}{5-\frac{6}{x^{2}}}$',
    r'$x\to ∞$:   $\frac{0+0}{5-0}=0$     (লবের ঘাত < হরের ঘাত হলে লিমিট $0$)'], r'ঘ) $0$', T('J21 M5'))

X(r'মান নির্ণয় কর:  $' + LI + r'\frac{x^{4}+3x^{2}-1}{3x^{4}+x^{3}-2x}$', [
    r'লব ও হরকে $x^{4}$ দিয়ে ভাগ করি:',
    r'$\frac{x^{4}+3x^{2}-1}{3x^{4}+x^{3}-2x}=\frac{1+\frac{3}{x^{2}}-\frac{1}{x^{4}}}{3+\frac{1}{x}-\frac{2}{x^{3}}}$',
    r'$x\to ∞$ হলে $\frac{3}{x^{2}},\frac{1}{x^{4}},\frac{1}{x},\frac{2}{x^{3}}$ সবই $\to 0$',
    r'∴  লিমিট $=\frac{1+0-0}{3+0-0}=[[\frac{1}{3}]]$'], T('C23 C6ক'))

MCQ(r'$' + LI + r'\frac{-x}{\sqrt{x^{2}+3x+4}}$ এর মান কত?', [r'$-∞$', r'$-1$', r'$1$', r'$4$'], [
    r'$x\to ∞$ বলে $x>0$, তাই $\sqrt{x^{2}}=x$ এবং $\sqrt{x^{2}+3x+4}=x\sqrt{1+\frac{3}{x}+\frac{4}{x^{2}}}$',
    r'$\frac{-x}{x\sqrt{1+\frac{3}{x}+\frac{4}{x^{2}}}}=\frac{-1}{\sqrt{1+\frac{3}{x}+\frac{4}{x^{2}}}}\to \frac{-1}{\sqrt{1+0+0}}=-1$'], r'খ) $-1$', T('D21 M13'))

X(r'$' + LI + r'\frac{5^{x}-5^{-x}}{5^{x}+5^{-x}}$ এর মান নির্ণয় কর।', [
    r'লব ও হরকে $5^{x}$ দিয়ে ভাগ করি:   $\frac{5^{x}-5^{-x}}{5^{x}+5^{-x}}=\frac{1-5^{-2x}}{1+5^{-2x}}$',
    r'$5^{-2x}=\frac{1}{25^{x}}$;   $x\to ∞$ হলে $25^{x}\to ∞$, তাই $5^{-2x}\to 0$',
    r'∴  লিমিট $=\frac{1-0}{1+0}=[[1]]$'], T('Y25 C6ক'))

MCQ(r'$\lim_{n\to ∞}\frac{3^{n+1}+5^{n+1}}{3^{n}-5^{n}}$ এর মান কত?', [r'$-3$', r'$3$', r'$-5$', r'$5$'], [
    r'বড় ভিত্তি $5$; লব ও হরকে $5^{n}$ দিয়ে ভাগ করি:',
    r'$\frac{3·3^{n}+5·5^{n}}{3^{n}-5^{n}}=\frac{3(\frac{3}{5})^{n}+5}{(\frac{3}{5})^{n}-1}$',
    r'$0<\frac{3}{5}<1$ বলে $n\to ∞$ হলে $(\frac{3}{5})^{n}\to 0$   ⇒   লিমিট $=\frac{0+5}{0-1}=-5$'], r'গ) $-5$', T('Y25 M24'))

# =========================================================== 3 ত্রিকোণমিতিক
D += [('H', 'ত্রিকোণমিতিক লিমিট (sinx / x = 1 ভিত্তিক)')]

MCQ(r'$' + L0 + r'\frac{sin2x}{5x}=?$', [r'$2$', r'$5$', r'$\frac{5}{2}$', r'$\frac{2}{5}$'], [
    r'$\frac{sin2x}{5x}=\frac{sin2x}{2x}·\frac{2x}{5x}=\frac{sin2x}{2x}·\frac{2}{5}$',
    r'$x\to 0$ হলে $2x\to 0$, তাই $\frac{sin2x}{2x}\to 1$   ⇒   লিমিট $=1·\frac{2}{5}=\frac{2}{5}$'], r'ঘ) $\frac{2}{5}$', T('S25 M18'))

MCQ(r'$' + L0 + r'\frac{sinbx}{x}=?$', [r'$\frac{1}{b}$', r'$b$', r'$0$', r'$∞$'], [
    r'$\frac{sinbx}{x}=b·\frac{sinbx}{bx}$   ($b\neq 0$)',
    r'$x\to 0$ হলে $bx\to 0$   ⇒   লিমিট $=b·1=b$'], r'খ) $b$', T('J25 M16'))

MCQ(r'$' + L0 + r'\frac{sin2x}{tan3x}=?$', [r'$2$', r'$3$', r'$\frac{2}{3}$', r'$\frac{3}{2}$'], [
    r'$\frac{sin2x}{tan3x}=\frac{sin2x}{2x}·\frac{3x}{tan3x}·\frac{2x}{3x}$',
    r'$x\to 0$ হলে $\frac{sin2x}{2x}\to 1$,   $\frac{3x}{tan3x}\to 1$   ⇒   লিমিট $=1·1·\frac{2}{3}=\frac{2}{3}$'], r'গ) $\frac{2}{3}$', T('R25 M12'))

MCQ(r'$' + L0 + r'\frac{sin2x}{2x-x^{2}}=?$', [r'$0$', r'$-1$', r'$1$', r'$\frac{1}{2}$'], [
    r'$2x-x^{2}=x(2-x)$   ⇒   $\frac{sin2x}{x(2-x)}=\frac{sin2x}{2x}·\frac{2}{2-x}$',
    r'$x\to 0$:   $1·\frac{2}{2-0}=1$'], r'গ) $1$', T('M25 M11'))

MCQ(r'$' + L0 + r'\frac{sinx}{sin2x}$ এর মান নিচের কোনটি?', [r'$0$', r'$1$', r'$-1$', r'$\frac{1}{2}$'], [
    r'$sin2x=2sinx\,cosx$   ⇒   $\frac{sinx}{2sinx\,cosx}=\frac{1}{2cosx}$   ($x\neq 0$ বলে $sinx\neq 0$, কাটা যায়)',
    r'$x\to 0$:   $\frac{1}{2cos0}=\frac{1}{2}$'], r'ঘ) $\frac{1}{2}$', T('M23 M11'))

X(r'$' + L0 + r'(\frac{tanax}{sinbx})$ এর মান নির্ণয় কর।', [
    r'$\frac{tanax}{sinbx}=\frac{tanax}{ax}·\frac{bx}{sinbx}·\frac{ax}{bx}=\frac{tanax}{ax}·\frac{bx}{sinbx}·\frac{a}{b}$',
    r'$x\to 0$ হলে $ax\to 0$ ও $bx\to 0$;   তাই $\frac{tanax}{ax}\to 1$  এবং  $\frac{bx}{sinbx}\to 1$',
    r'∴  লিমিট $=1·1·\frac{a}{b}=[[\frac{a}{b}]]$'], T('K21 C6ক'))

X(r'$' + L0 + r'\frac{sinax}{tanbx}$ এর মান নির্ণয় কর।', [
    r'$\frac{sinax}{tanbx}=\frac{sinax}{ax}·\frac{bx}{tanbx}·\frac{a}{b}$',
    r'$x\to 0$ হলে $\frac{sinax}{ax}\to 1$,   $\frac{bx}{tanbx}\to 1$',
    r'∴  লিমিট $=[[\frac{a}{b}]]$'], T('J21 C5ক'))

X(r'$' + L0 + r'\frac{1-cosx}{2x^{2}}$ এর মান নির্ণয় কর।', [
    r'$1-cosx=2sin^{2}\frac{x}{2}$   ⇒   $\frac{1-cosx}{2x^{2}}=\frac{2sin^{2}\frac{x}{2}}{2x^{2}}=\frac{sin^{2}\frac{x}{2}}{x^{2}}$',
    r'হরকে $\frac{x}{2}$ এর আকারে আনি:   $x^{2}=4(\frac{x}{2})^{2}$   ⇒   $\frac{sin^{2}\frac{x}{2}}{x^{2}}=\frac{1}{4}(\frac{sin\frac{x}{2}}{\frac{x}{2}})^{2}$',
    r'$x\to 0$ হলে $\frac{x}{2}\to 0$, তাই $\frac{sin\frac{x}{2}}{\frac{x}{2}}\to 1$',
    r'∴  লিমিট $=\frac{1}{4}·1^{2}=[[\frac{1}{4}]]$'], T('C25 C7ক', 'B23 C6ক'))

MCQ(r'$' + L0 + r'\frac{1-cosx}{x^{2}}$ এর মান কত?', [r'$2$', r'$\frac{1}{2}$', r'$\frac{1}{4}$', r'$-\frac{1}{2}$'], [
    r'$\frac{1-cosx}{x^{2}}=\frac{2sin^{2}\frac{x}{2}}{4(\frac{x}{2})^{2}}=\frac{1}{2}(\frac{sin\frac{x}{2}}{\frac{x}{2}})^{2}\to \frac{1}{2}·1=\frac{1}{2}$'], r'খ) $\frac{1}{2}$', T('J23 M5'))

MCQ(r'$' + L0 + r'\frac{1-cos4x}{2x^{2}}$ এর মান কত?', [r'$\frac{1}{4}$', r'$\frac{1}{2}$', r'$2$', r'$4$'], [
    r'$1-cos4x=2sin^{2}2x$   ⇒   $\frac{2sin^{2}2x}{2x^{2}}=\frac{sin^{2}2x}{x^{2}}$',
    r'$x^{2}=\frac{(2x)^{2}}{4}$   ⇒   $\frac{sin^{2}2x}{x^{2}}=4(\frac{sin2x}{2x})^{2}\to 4·1=4$'], r'ঘ) $4$', T('D25 M13'))

X(r'$' + L0 + r'\frac{1-cos5x}{3x^{2}}$ এর মান নির্ণয় কর।', [
    r'$1-cos5x=2sin^{2}\frac{5x}{2}$   ⇒   $\frac{1-cos5x}{3x^{2}}=\frac{2sin^{2}\frac{5x}{2}}{3x^{2}}$',
    r'$x^{2}=\frac{4}{25}(\frac{5x}{2})^{2}$   ⇒   $\frac{2sin^{2}\frac{5x}{2}}{3·\frac{4}{25}(\frac{5x}{2})^{2}}=\frac{2·25}{3·4}(\frac{sin\frac{5x}{2}}{\frac{5x}{2}})^{2}=\frac{25}{6}(\frac{sin\frac{5x}{2}}{\frac{5x}{2}})^{2}$',
    r'$x\to 0$ হলে $\frac{5x}{2}\to 0$   ⇒   $\frac{sin\frac{5x}{2}}{\frac{5x}{2}}\to 1$',
    r'∴  লিমিট $=\frac{25}{6}·1=[[\frac{25}{6}]]$'], T('D25 C7ক'))

X(r'মান নির্ণয় কর:  $' + L0 + r'\frac{x^{2}}{1-cosax}$', [
    r'$1-cosax=2sin^{2}\frac{ax}{2}$   ⇒   $\frac{x^{2}}{1-cosax}=\frac{x^{2}}{2sin^{2}\frac{ax}{2}}$   ($a\neq 0$)',
    r'$x^{2}=\frac{4}{a^{2}}(\frac{ax}{2})^{2}$   ⇒   $\frac{x^{2}}{2sin^{2}\frac{ax}{2}}=\frac{4}{2a^{2}}(\frac{\frac{ax}{2}}{sin\frac{ax}{2}})^{2}=\frac{2}{a^{2}}(\frac{\frac{ax}{2}}{sin\frac{ax}{2}})^{2}$',
    r'$x\to 0$ হলে $\frac{ax}{2}\to 0$   ⇒   $\frac{\frac{ax}{2}}{sin\frac{ax}{2}}\to 1$',
    r'∴  লিমিট $=[[\frac{2}{a^{2}}]]$'], T('S23 C7ক'))

X(r'$h(x)=cosx$ হলে দেখাও যে,  $' + L0 + r'\frac{h(0)-2h(x)+h(2x)}{x^{2}}=-1$', [
    r'$h(0)=cos0=1$,   $h(x)=cosx$,   $h(2x)=cos2x=2cos^{2}x-1$',
    r'লব $=1-2cosx+2cos^{2}x-1=2cos^{2}x-2cosx=-2cosx(1-cosx)$',
    r'$1-cosx=2sin^{2}\frac{x}{2}$   ⇒   লব $=-4cosx\,sin^{2}\frac{x}{2}$',
    r'$\frac{-4cosx\,sin^{2}\frac{x}{2}}{x^{2}}=\frac{-4cosx\,sin^{2}\frac{x}{2}}{4(\frac{x}{2})^{2}}=-cosx(\frac{sin\frac{x}{2}}{\frac{x}{2}})^{2}$',
    r'$x\to 0$:   $-cos0·1^{2}=-1$',
    r'∴  $' + L0 + r'\frac{h(0)-2h(x)+h(2x)}{x^{2}}=[[-1]]$   (দেখানো হলো)'], T('K22 C6খ'))

MCQ(r'$' + L0 + r'\frac{\sqrt{1-cos2x}}{x}$ এর মান কত?', [r'$2\sqrt{2}$', r'$\sqrt{2}$', r'$\frac{1}{\sqrt{2}}$', r'$0$'], [
    r'$1-cos2x=2sin^{2}x$   ⇒   $\sqrt{1-cos2x}=\sqrt{2}|sinx|$',
    r'$x\to 0^{+}$ (ডান দিক):  $sinx>0$  ⇒  $\frac{\sqrt{2}sinx}{x}\to \sqrt{2}$',
    r'**লক্ষ করো:**  $x\to 0^{-}$ (বাম দিক) হলে $|sinx|=-sinx$, মান $-\sqrt{2}$; তাই দুই-পার্শ্বিক লিমিট আসলে বিদ্যমান নয়। বোর্ডের উত্তর ডানপক্ষীয় মান $\sqrt{2}$ ধরে দেওয়া।'], r'খ) $\sqrt{2}$', T('K21 M5'))

MCQ(r'$' + L0 + r'\frac{\sqrt{1+sinx}-\sqrt{1-sinx}}{x}$ এর মান কত?', [r'$\frac{1}{2}$', r'$-2$', r'$2$', r'$1$'], [
    r'লব ও হরকে অনুবন্ধী $\sqrt{1+sinx}+\sqrt{1-sinx}$ দিয়ে গুণ করি:',
    r'লব $=(1+sinx)-(1-sinx)=2sinx$   ⇒   রাশি $=\frac{sinx}{x}·\frac{2}{\sqrt{1+sinx}+\sqrt{1-sinx}}$',
    r'$x\to 0$:   $1·\frac{2}{1+1}=1$'], r'ঘ) $1$', T('S22 M21'))

MCQ(r'$' + L0 + r'\frac{sinx°}{x}$ এর মান কত?', [r'$1$', r'$-1$', r'$\frac{π}{180}$', r'$\frac{180}{π}$'], [
    r'লিমিটের সূত্র কেবল রেডিয়ানে খাটে। $x°=\frac{πx}{180}$ রেডিয়ান।',
    r'$\frac{sin\frac{πx}{180}}{x}=\frac{π}{180}·\frac{sin\frac{πx}{180}}{\frac{πx}{180}}$;   $x\to 0$ হলে $\frac{πx}{180}\to 0$',
    r'∴  লিমিট $=\frac{π}{180}·1=\frac{π}{180}$     (বরিশাল ২০২৫ MCQ-২৪ এ একই প্রশ্ন; সেখানে উত্তর ঘ) $\frac{π}{180}$)'], r'গ) $\frac{π}{180}$', T('K25 M10', 'B25 M24'))

MCQ(r'$' + L0 + r'\frac{x}{sinx°}$ এর মান নিচের কোনটি?', [r'$0$', r'$\frac{180}{π}$', r'$\frac{π}{180}$', r'$1$'], [
    r'$sinx°=sin\frac{πx}{180}$   ⇒   $\frac{x}{sin\frac{πx}{180}}=\frac{180}{π}·\frac{\frac{πx}{180}}{sin\frac{πx}{180}}\to \frac{180}{π}·1$'], r'খ) $\frac{180}{π}$', T('J21 M22'))

X(r'$f(x)=sinx$ হলে $\lim_{x\to \frac{π}{2}}\frac{1-f(x)}{f′(x)}$ এর মান নির্ণয় কর।', [
    r'$f(x)=sinx$  ⇒  $f′(x)=cosx$।   $x=\frac{π}{2}$ বসালে $\frac{1-1}{0}=\frac{0}{0}$ আকার।',
    r'$\frac{1-sinx}{cosx}=\frac{(1-sinx)(1+sinx)}{cosx(1+sinx)}=\frac{1-sin^{2}x}{cosx(1+sinx)}=\frac{cos^{2}x}{cosx(1+sinx)}=\frac{cosx}{1+sinx}$',
    r'$x\to \frac{π}{2}$:   $\frac{cos\frac{π}{2}}{1+sin\frac{π}{2}}=\frac{0}{2}=0$',
    r'∴  নির্ণেয় মান $=[[0]]$'], T('M23 C6ক'))

MCQ(r'$\lim_{x\to -\frac{π}{2}}\frac{sin2x}{cosx}=?$', [r'$-2$', r'$0$', r'$2$', r'$∞$'], [
    r'$\frac{sin2x}{cosx}=\frac{2sinx\,cosx}{cosx}=2sinx$   ($cosx\neq 0$ যখন $x\neq -\frac{π}{2}$)',
    r'$x\to -\frac{π}{2}$:   $2sin(-\frac{π}{2})=2(-1)=-2$'], r'ক) $-2$', T('D21 M14'))

X(r'$' + LI + r'7^{x}sin\frac{a}{7^{x}}$ এর মান নির্ণয় কর।', [
    r'ধরি, $θ=\frac{a}{7^{x}}$।   $x\to ∞$ হলে $7^{x}\to ∞$, তাই $θ\to 0$;   আবার $7^{x}=\frac{a}{θ}$  ($a\neq 0$)',
    r'$7^{x}sin\frac{a}{7^{x}}=\frac{a}{θ}·sinθ=a·\frac{sinθ}{θ}$',
    r'$\lim_{θ\to 0}a·\frac{sinθ}{θ}=a·1$     ($a=0$ হলে রাশিটি সর্বদা $0=a$)',
    r'∴  নির্ণেয় মান $=[[a]]$'], T('J23 C6ক'))

# =========================================================== 4 বিপরীত ত্রিকোণমিতিক
D += [('H', 'বিপরীত ত্রিকোণমিতিক লিমিট')]

X(r'$' + L0 + r'\frac{sin^{-1}(5x)}{x}$ এর মান নির্ণয় কর।', [
    r'ধরি, $θ=sin^{-1}(5x)$   ⇒   $5x=sinθ$   ⇒   $x=\frac{sinθ}{5}$',
    r'$x\to 0$ হলে $θ=sin^{-1}(5x)\to sin^{-1}0=0$',
    r'$\frac{sin^{-1}(5x)}{x}=\frac{θ}{\frac{sinθ}{5}}=5·\frac{θ}{sinθ}$',
    r'∴  লিমিট $=5\lim_{θ\to 0}\frac{θ}{sinθ}=5·1=[[5]]$'], T('S25 C6ক'))

MCQ(r'$' + L0 + r'\frac{tan^{-1}(\frac{x}{2})}{3x}=?$', [r'$\frac{1}{6}$', r'$\frac{1}{3}$', r'$\frac{1}{2}$', r'$\frac{3}{2}$'], [
    r'ধরি, $θ=tan^{-1}\frac{x}{2}$  ⇒  $x=2tanθ$;   $x\to 0$ হলে $θ\to 0$',
    r'$\frac{θ}{3·2tanθ}=\frac{1}{6}·\frac{θ}{tanθ}\to \frac{1}{6}·1=\frac{1}{6}$'], r'ক) $\frac{1}{6}$', T('K23 M2'))

MCQ(r'$' + L0 + r'\frac{tan^{-1}2x}{3x}$ এর মান কত?', [r'$0$', r'$\frac{1}{3}$', r'$\frac{2}{3}$', r'$1$'], [
    r'ধরি, $θ=tan^{-1}2x$  ⇒  $x=\frac{tanθ}{2}$;   $x\to 0$ হলে $θ\to 0$',
    r'$\frac{θ}{3·\frac{tanθ}{2}}=\frac{2}{3}·\frac{θ}{tanθ}\to \frac{2}{3}$'], r'গ) $\frac{2}{3}$', T('J22 M5'))

# =========================================================== 5 সূচক ও লগ
D += [('H', 'সূচক ও লগারিদমিক লিমিট')]

MCQ(r'$' + L0 + r'\frac{e^{x}-1}{x}=?$', [r'$0$', r'$∞$', r'$1$', r'$-1$'], [
    r'$e^{x}=1+x+\frac{x^{2}}{2!}+\frac{x^{3}}{3!}+…$   ⇒   $e^{x}-1=x+\frac{x^{2}}{2!}+…$',
    r'$\frac{e^{x}-1}{x}=1+\frac{x}{2!}+\frac{x^{2}}{3!}+…$;   $x\to 0$ হলে $x$ যুক্ত সব পদ $\to 0$   ⇒   লিমিট $=1$'], r'গ) $1$', T('D22 M21'))

MCQ(r'$' + L0 + r'\frac{e^{2x}-1}{2x}=?$', [r'$-1$', r'$0$', r'$1$', r'$\frac{1}{2}$'], [
    r'ধরি, $t=2x$;  $x\to 0$ হলে $t\to 0$   ⇒   $\lim_{t\to 0}\frac{e^{t}-1}{t}=1$'], r'গ) $1$', T('B22 M10'))

X(r'$' + L0 + r'\frac{e^{2x}-1}{ax}$ এর মান নির্ণয় কর।', [
    r'$\frac{e^{2x}-1}{ax}=\frac{e^{2x}-1}{2x}·\frac{2x}{ax}=\frac{2}{a}·\frac{e^{2x}-1}{2x}$   ($a\neq 0$)',
    r'$x\to 0$ হলে $2x\to 0$, তাই $\frac{e^{2x}-1}{2x}\to 1$',
    r'∴  লিমিট $=\frac{2}{a}·1=[[\frac{2}{a}]]$'], T('K25 C7ক'))

X(r'মান নির্ণয় কর:  $' + L0 + r'\frac{e^{-2x}-1}{sinx}$', [
    r'$\frac{e^{-2x}-1}{sinx}=\frac{e^{-2x}-1}{-2x}·\frac{-2x}{sinx}=-2·\frac{e^{-2x}-1}{-2x}·\frac{x}{sinx}$',
    r'$x\to 0$ হলে $-2x\to 0$:   $\frac{e^{-2x}-1}{-2x}\to 1$,   $\frac{x}{sinx}\to 1$',
    r'∴  লিমিট $=-2·1·1=[[-2]]$'], T('M25 C7ক'))

MCQ(r'$f(x)=e^{-2x}$ হলে $' + L0 + r'\frac{f(x)-1}{x}=?$', [r'$-2$', r'$0$', r'$2$', r'$∞$'], [
    r'$\frac{e^{-2x}-1}{x}=-2·\frac{e^{-2x}-1}{-2x}$;   $x\to 0$ হলে $-2x\to 0$   ⇒   লিমিট $=-2·1=-2$'], r'ক) $-2$', T('K23 M17'))

X(r'$' + L0 + r'\frac{2e^{-sinx}-2}{sinx}$ এর মান নির্ণয় কর।', [
    r'ধরি, $t=-sinx$।   $x\to 0$ হলে $t\to -sin0=0$',
    r'$\frac{2e^{-sinx}-2}{sinx}=\frac{2(e^{t}-1)}{-t}=-2·\frac{e^{t}-1}{t}$',
    r'∴  লিমিট $=-2\lim_{t\to 0}\frac{e^{t}-1}{t}=-2·1=[[-2]]$'], T('J22 C6ক'))

MCQ(r'$' + L0 + r'\frac{ln(1-3x)}{3x}=?$', [r'$1$', r'$\frac{1}{3}$', r'$-1$', r'$-3$'], [
    r'ধরি, $t=-3x$;  $x\to 0$ হলে $t\to 0$   ⇒   $\frac{ln(1+t)}{-t}=-\frac{ln(1+t)}{t}$',
    r'$\frac{ln(1+t)}{t}=ln(1+t)^{\frac{1}{t}}\to lne=1$   ⇒   লিমিট $=-1$'], r'গ) $-1$', T('C23 M24'))

MCQ(r'$f(x)=x^{2}$ এবং $g(x)=lnx$ হলে—  (i) $∫\frac{1}{f(x)}dx=-\frac{1}{x^{3}}+c$   (ii) $g′(\frac{1}{x})=-\frac{1}{x}$   (iii) $' + L0 + r'\frac{g(1-3x)}{2x}=-\frac{3}{2}$;  নিচের কোনটি সঠিক?',
    [r'i ও ii', r'i ও iii', r'ii ও iii', r'i, ii ও iii'], [
    r'(i)  $∫\frac{dx}{x^{2}}=∫x^{-2}dx=\frac{x^{-1}}{-1}+c=-\frac{1}{x}+c$;   প্রদত্ত $-\frac{1}{x^{3}}+c$ নয়   ⇒   (i) **ভুল**',
    r'(ii)  এখানে বোঝানো হয়েছে $\frac{d}{dx}\{g(\frac{1}{x})\}$:   $g(\frac{1}{x})=ln\frac{1}{x}=-lnx$   ⇒   অন্তরজ $=-\frac{1}{x}$   ⇒   (ii) **সঠিক**',
    r'(iii)  $\frac{ln(1-3x)}{2x}=\frac{-3}{2}·\frac{ln(1-3x)}{-3x}$;   $t=-3x\to 0$  ⇒  $\frac{ln(1+t)}{t}\to 1$   ⇒   লিমিট $=-\frac{3}{2}$   ⇒   (iii) **সঠিক**'],
    'গ) ii ও iii', T('D25 M19'))

# =========================================================== 6 e আকার
D += [('H', 'e এর সংজ্ঞাভিত্তিক লিমিট')]

MCQ(r'$' + LI + r'(1+\frac{1}{x})^{x+5}=?$', [r'$\frac{1}{e}$', r'$e$', r'$e^{5}$', r'$∞$'], [
    r'$(1+\frac{1}{x})^{x+5}=(1+\frac{1}{x})^{x}·(1+\frac{1}{x})^{5}$',
    r'$x\to ∞$:   $(1+\frac{1}{x})^{x}\to e$   এবং   $(1+\frac{1}{x})^{5}\to (1+0)^{5}=1$   ⇒   লিমিট $=e·1=e$'], r'খ) $e$', T('Y23 M15'))

MCQ(r'$' + LI + r'(1+\frac{3}{x})^{4x}=?$', [r'$e^{\frac{4}{3}}$', r'$e^{12}$', r'$3e^{12}$', r'$1$'], [
    r'ধরি, $\frac{3}{x}=\frac{1}{t}$  ⇒  $x=3t$;   $x\to ∞$ হলে $t\to ∞$',
    r'$(1+\frac{3}{x})^{4x}=(1+\frac{1}{t})^{12t}=\{(1+\frac{1}{t})^{t}\}^{12}\to e^{12}$'], r'খ) $e^{12}$', T('S23 M1'))

# =========================================================== 7 অবিচ্ছিন্নতা
D += [('H', 'লিমিটের সাহায্যে অবিচ্ছিন্নতা')]

X(r'$f(x)=x^{2}$ যখন $x<0$;   $f(x)=x$ যখন $0≤x≤1$।   দেখাও যে, $x=0$ বিন্দুতে $f(x)$ অবিচ্ছিন্ন।', [
    r'শর্ত: $\lim_{x\to 0^{-}}f(x)=\lim_{x\to 0^{+}}f(x)=f(0)$ হলে $f$ বিন্দুটিতে অবিচ্ছিন্ন।',
    r'বামপক্ষীয় লিমিট ($x<0$, তাই $f(x)=x^{2}$):   $\lim_{x\to 0^{-}}x^{2}=0$',
    r'ডানপক্ষীয় লিমিট ($x>0$, তাই $f(x)=x$):   $\lim_{x\to 0^{+}}x=0$',
    r'ফাংশনের মান:  $x=0$ এ $0≤x≤1$ খাটে  ⇒  $f(0)=0$',
    r'∴  $\lim_{x\to 0^{-}}f(x)=\lim_{x\to 0^{+}}f(x)=f(0)=0$   ⇒   [[$x=0$ বিন্দুতে $f(x)$ অবিচ্ছিন্ন]]'], T('K21 C5খ'))

# =========================================================== 8 মূল নিয়ম
D += [('H', 'মূল নিয়মে (লিমিটের সাহায্যে) অন্তরীকরণ')]
D += [('BOX', 0, [r'**সূত্র:**   $f′(x)=' + LH + r'\frac{f(x+h)-f(x)}{h}$',
                  r'**ধাপ:**  ১) $f(x+h)$ লিখি   ২) $f(x+h)-f(x)$ সরল করি   ৩) $h$ দিয়ে ভাগ করে মৌলিক লিমিটের আকারে আনি   ৪) $h\to 0$'])]

X(r'$f(x)=x^{2}$ হলে $' + LH + r'\frac{f(x+h)-f(x)}{h}$ এর মান নির্ণয় কর।', [
    r'$f(x+h)=(x+h)^{2}=x^{2}+2xh+h^{2}$',
    r'$f(x+h)-f(x)=2xh+h^{2}=h(2x+h)$',
    r'$\frac{f(x+h)-f(x)}{h}=2x+h$     ($h\neq 0$)',
    r'∴  $' + LH + r'(2x+h)=[[2x]]$'], T('B25 C7ক'))

X(r'$f(θ)=cosθ$ হলে মূল নিয়মে $f(3θ)$ এর অন্তরজ নির্ণয় কর।', [
    r'ধরি, $F(θ)=f(3θ)=cos3θ$   ⇒   $F(θ+h)=cos(3θ+3h)$',
    r'$cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}$ সূত্রে  $C=3θ+3h$,  $D=3θ$:',
    r'$F(θ+h)-F(θ)=-2sin(3θ+\frac{3h}{2})sin\frac{3h}{2}$',
    r'$\frac{F(θ+h)-F(θ)}{h}=-2sin(3θ+\frac{3h}{2})·\frac{sin\frac{3h}{2}}{\frac{3h}{2}}·\frac{3}{2}=-3sin(3θ+\frac{3h}{2})·\frac{sin\frac{3h}{2}}{\frac{3h}{2}}$',
    r'$h\to 0$ হলে $\frac{3h}{2}\to 0$:   $\frac{sin\frac{3h}{2}}{\frac{3h}{2}}\to 1$,   $sin(3θ+\frac{3h}{2})\to sin3θ$',
    r'∴  $\frac{d}{dθ}f(3θ)=[[-3sin3θ]]$'], T('D25 C7খ'))

X(r'$f(x)=cosecx$ হলে মূল নিয়মে $f(\frac{π}{2}+x)$ এর অন্তরজ নির্ণয় কর।', [
    r'$f(\frac{π}{2}+x)=cosec(\frac{π}{2}+x)=\frac{1}{sin(\frac{π}{2}+x)}=\frac{1}{cosx}=secx$।   ধরি, $F(x)=secx$',
    r'$F(x+h)-F(x)=\frac{1}{cos(x+h)}-\frac{1}{cosx}=\frac{cosx-cos(x+h)}{cosx\,cos(x+h)}$',
    r'লব:  $cosx-cos(x+h)=-2sin\frac{2x+h}{2}sin\frac{-h}{2}=2sin(x+\frac{h}{2})sin\frac{h}{2}$',
    r'$\frac{F(x+h)-F(x)}{h}=\frac{2sin(x+\frac{h}{2})sin\frac{h}{2}}{h\,cosx\,cos(x+h)}=\frac{sin(x+\frac{h}{2})}{cosx\,cos(x+h)}·\frac{sin\frac{h}{2}}{\frac{h}{2}}$',
    r'$h\to 0$:   $\frac{sinx}{cosx·cosx}·1=\frac{1}{cosx}·\frac{sinx}{cosx}=secx\,tanx$',
    r'∴  $\frac{d}{dx}f(\frac{π}{2}+x)=[[secx\,tanx]]$'], T('Y25 C6খ'))

X(r'$f(y)=e^{y}$ হলে মূল নিয়মে $f(\sqrt{3}x)$ এর অন্তরজ নির্ণয় কর।', [
    r'ধরি, $F(x)=f(\sqrt{3}x)=e^{\sqrt{3}x}$   ⇒   $F(x+h)=e^{\sqrt{3}x+\sqrt{3}h}=e^{\sqrt{3}x}·e^{\sqrt{3}h}$',
    r'$F(x+h)-F(x)=e^{\sqrt{3}x}(e^{\sqrt{3}h}-1)$',
    r'$\frac{F(x+h)-F(x)}{h}=e^{\sqrt{3}x}·\frac{e^{\sqrt{3}h}-1}{\sqrt{3}h}·\sqrt{3}$',
    r'$h\to 0$ হলে $\sqrt{3}h\to 0$  ⇒  $\frac{e^{\sqrt{3}h}-1}{\sqrt{3}h}\to 1$',
    r'∴  $\frac{d}{dx}f(\sqrt{3}x)=[[\sqrt{3}e^{\sqrt{3}x}]]$'], T('S25 C6খ'))

X(r'$f(x)=e^{x}$ হলে মূল নিয়মে $x$ এর সাপেক্ষে $f(mx)$ এর অন্তরজ নির্ণয় কর।', [
    r'ধরি, $F(x)=f(mx)=e^{mx}$   ⇒   $F(x+h)=e^{mx}·e^{mh}$',
    r'$\frac{F(x+h)-F(x)}{h}=\frac{e^{mx}(e^{mh}-1)}{h}=m\,e^{mx}·\frac{e^{mh}-1}{mh}$   ($m\neq 0$)',
    r'$h\to 0$ হলে $mh\to 0$  ⇒  $\frac{e^{mh}-1}{mh}\to 1$     ($m=0$ হলে $F=1$, অন্তরজ $0=m\,e^{mx}$)',
    r'∴  $\frac{d}{dx}f(mx)=[[m\,e^{mx}]]$'], T('D22 C7খ'))

X(r'$g(x)=3^{x}$ হলে মূল নিয়মে $x$ এর সাপেক্ষে $g(-x)$ অন্তরীকরণ কর।', [
    r'ধরি, $F(x)=g(-x)=3^{-x}$   ⇒   $F(x+h)=3^{-x-h}=3^{-x}·3^{-h}$',
    r'$\frac{F(x+h)-F(x)}{h}=\frac{3^{-x}(3^{-h}-1)}{h}=-3^{-x}·\frac{3^{-h}-1}{-h}$',
    r'$t=-h$ ধরলে $h\to 0$ হলে $t\to 0$ এবং $\frac{3^{t}-1}{t}=ln3·\frac{e^{t\,ln3}-1}{t\,ln3}\to ln3$',
    r'∴  $\frac{d}{dx}g(-x)=[[-3^{-x}ln3]]$'], T('M25 C6খ'))

X(r'$f(x)=a^{5x}$ হলে লিমিটের সাহায্যে $f(x)$ এর অন্তরজ নির্ণয় কর।', [
    r'$f(x+h)=a^{5x+5h}=a^{5x}·a^{5h}$   ⇒   $f(x+h)-f(x)=a^{5x}(a^{5h}-1)$',
    r'$\frac{f(x+h)-f(x)}{h}=5a^{5x}·\frac{a^{5h}-1}{5h}$',
    r'$a^{5h}=e^{5h\,lna}$   ⇒   $\frac{a^{5h}-1}{5h}=lna·\frac{e^{5h\,lna}-1}{5h\,lna}\to lna·1$   ($h\to 0$)',
    r'∴  $f′(x)=[[5a^{5x}lna]]$'], T('Y23 C6খ'))

X(r'$f(x)=ln(x)$ হলে মূল নিয়মে $f(x)$ এর অন্তরজ নির্ণয় কর।', [
    r'$f(x+h)-f(x)=ln(x+h)-lnx=ln\frac{x+h}{x}=ln(1+\frac{h}{x})$     ($x>0$)',
    r'$\frac{f(x+h)-f(x)}{h}=\frac{1}{h}ln(1+\frac{h}{x})=\frac{1}{x}·\frac{ln(1+\frac{h}{x})}{\frac{h}{x}}$',
    r'ধরি, $t=\frac{h}{x}$;  $h\to 0$ হলে $t\to 0$:   $\frac{ln(1+t)}{t}=ln(1+t)^{\frac{1}{t}}\to lne=1$',
    r'∴  $f′(x)=\frac{1}{x}·1=[[\frac{1}{x}]]$'], T('K23 C7খ'))

X(r'$f(x)=sinx$ হলে মূল নিয়মে $\frac{f(\frac{π}{2}-2x)}{f(2x)}$ এর অন্তরজ নির্ণয় কর।', [
    r'$\frac{f(\frac{π}{2}-2x)}{f(2x)}=\frac{sin(\frac{π}{2}-2x)}{sin2x}=\frac{cos2x}{sin2x}=cot2x$।   ধরি, $F(x)=cot2x$',
    r'$F(x+h)-F(x)=\frac{cos(2x+2h)}{sin(2x+2h)}-\frac{cos2x}{sin2x}=\frac{cos(2x+2h)sin2x-cos2x\,sin(2x+2h)}{sin(2x+2h)sin2x}$',
    r'লব $=sin\{2x-(2x+2h)\}=sin(-2h)=-sin2h$     [$sinA\,cosB-cosA\,sinB=sin(A-B)$]',
    r'$\frac{F(x+h)-F(x)}{h}=\frac{-sin2h}{h\,sin(2x+2h)sin2x}=\frac{-2}{sin(2x+2h)sin2x}·\frac{sin2h}{2h}$',
    r'$h\to 0$:   $\frac{-2}{sin2x·sin2x}·1=\frac{-2}{sin^{2}2x}$',
    r'∴  নির্ণেয় অন্তরজ $=[[-2cosec^{2}2x]]$'], T('J23 C6খ', 'J22 C6খ'))

X(r'$f(x)=sinx$ হলে মূল নিয়মে $x$ এর সাপেক্ষে $\frac{1}{f(3x)}$ এর অন্তরজ নির্ণয় কর।', [
    r'ধরি, $F(x)=\frac{1}{sin3x}$   ⇒   $F(x+h)-F(x)=\frac{1}{sin(3x+3h)}-\frac{1}{sin3x}=\frac{sin3x-sin(3x+3h)}{sin3x\,sin(3x+3h)}$',
    r'লব:  $sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$,  $C=3x$,  $D=3x+3h$   ⇒   $2cos(3x+\frac{3h}{2})sin(-\frac{3h}{2})=-2cos(3x+\frac{3h}{2})sin\frac{3h}{2}$',
    r'$\frac{F(x+h)-F(x)}{h}=\frac{-2cos(3x+\frac{3h}{2})}{sin3x\,sin(3x+3h)}·\frac{3}{2}·\frac{sin\frac{3h}{2}}{\frac{3h}{2}}=\frac{-3cos(3x+\frac{3h}{2})}{sin3x\,sin(3x+3h)}·\frac{sin\frac{3h}{2}}{\frac{3h}{2}}$',
    r'$h\to 0$:   $\frac{-3cos3x}{sin3x·sin3x}·1=-3·\frac{1}{sin3x}·\frac{cos3x}{sin3x}$',
    r'∴  $\frac{d}{dx}\{\frac{1}{f(3x)}\}=[[-3cosec3x\,cot3x]]$'], T('M23 C6খ'))

X(r'$f(u)=tan3u$ হলে $' + LH + r'\frac{f(x+h)-f(x)}{h}$ নির্ণয় কর।', [
    r'$f(x+h)-f(x)=tan(3x+3h)-tan3x$',
    r'$tanA-tanB=\frac{sinA}{cosA}-\frac{sinB}{cosB}=\frac{sinA\,cosB-cosA\,sinB}{cosA\,cosB}=\frac{sin(A-B)}{cosA\,cosB}$',
    r'$A=3x+3h$,  $B=3x$   ⇒   $f(x+h)-f(x)=\frac{sin3h}{cos(3x+3h)cos3x}$',
    r'$\frac{f(x+h)-f(x)}{h}=\frac{3}{cos(3x+3h)cos3x}·\frac{sin3h}{3h}$',
    r'$h\to 0$:   $\frac{3}{cos3x·cos3x}·1=\frac{3}{cos^{2}3x}$',
    r'∴  নির্ণেয় মান $=[[3sec^{2}3x]]$'], T('D21 C6খ'))


# =========================================================== ENHANCE: কৌশল বক্স, সূত্রে যাচাই, উত্তরমালা
import re as _re
KB = {
 'অসীমে লিমিট': [r'**চেনার উপায়:**  $x\to ∞$ বা $n\to ∞$;  লব-হরে বহুপদী বা $a^{x}$',
                 r'**কৌশল:**  হরের সর্বোচ্চ ঘাত (বা বড় ভিত্তির ঘাত) দিয়ে ভাগ  →  $\frac{k}{x^{p}}\to 0$  ও  $(\frac{3}{5})^{n}\to 0$ বসাও'],
 'ত্রিকোণমিতিক লিমিট': [r'**চেনার উপায়:**  $x\to 0$ এবং রাশিতে $sin,\,tan,\,1-cos$',
                 r'**কৌশল:**  প্রতিটি $sin\,ax$ এর নিচে $ax$ বানাও: $\frac{sinax}{ax}\to 1$;   $1-cos\,ax=2sin^{2}\frac{ax}{2}$;   $x\to \frac{π}{2}$ হলে অভেদ দিয়ে সরল করো'],
 'বিপরীত ত্রিকোণমিতিক': [r'**চেনার উপায়:**  $sin^{-1}(ax)$ বা $tan^{-1}(ax)$, $x\to 0$',
                 r'**কৌশল:**  $θ=sin^{-1}(ax)$ ধরে $x$ কে $θ$ দিয়ে প্রকাশ করো  →  $\frac{θ}{sinθ}\to 1$'],
 'সূচক ও লগারিদমিক': [r'**চেনার উপায়:**  $e^{ax}-1$,  $a^{x}-1$  বা  $ln(1+ax)$, $x\to 0$',
                 r'**কৌশল:**  হরে ঠিক সূচকটি ($ax$) বানাও:  $\frac{e^{ax}-1}{ax}\to 1$,   $\frac{ln(1+ax)}{ax}\to 1$'],
 'e এর সংজ্ঞাভিত্তিক': [r'**চেনার উপায়:**  $(1+\frac{a}{x})^{bx}$ আকার — ভিত্তি $\to 1$, ঘাত $\to ∞$  ($1^{∞}$ আকার)',
                 r'**কৌশল:**  $\frac{a}{x}=\frac{1}{t}$ বসিয়ে $\{(1+\frac{1}{t})^{t}\}^{ab}$ আকারে আনো  →  $e^{ab}$'],
 'অবিচ্ছিন্নতা': [r'**শর্ত:**  $\lim_{x\to a^{-}}f(x)=\lim_{x\to a^{+}}f(x)=f(a)$  — তিনটি মান আলাদা করে বের করে মেলাও'],
}
QC = {
 'S25 M18': r'$\frac{sinax}{bx}=\frac{a}{b}$  ⇒  $\frac{2}{5}$',
 'J25 M16': r'$\frac{sinbx}{1·x}=\frac{b}{1}=b$',
 'R25 M12': r'$\frac{sinax}{tanbx}\to \frac{a}{b}$  ⇒  $\frac{2}{3}$',
 'M25 M11': r'হর $\approx 2x$ ($x^{2}$ নগণ্য)  ⇒  $\frac{sin2x}{2x}\to 1$',
 'M23 M11': r'$\frac{sinax}{sinbx}\to \frac{a}{b}=\frac{1}{2}$',
 'K21 C6ক': r'$\frac{tanax}{sinbx}\to \frac{a}{b}$',
 'J21 C5ক': r'$\frac{sinax}{tanbx}\to \frac{a}{b}$',
 'C25 C7ক': r'$\frac{1-cosax}{x^{2}}=\frac{a^{2}}{2}$, $a=1$  ⇒  $\frac{1}{2}·\frac{1}{2}=\frac{1}{4}$',
 'J23 M5': r'$\frac{a^{2}}{2}$, $a=1$  ⇒  $\frac{1}{2}$',
 'D25 M13': r'$\frac{1}{2}·\frac{a^{2}}{2}$, $a=4$  ⇒  $\frac{1}{2}·8=4$',
 'D25 C7ক': r'$\frac{1}{3}·\frac{a^{2}}{2}$, $a=5$  ⇒  $\frac{1}{3}·\frac{25}{2}=\frac{25}{6}$',
 'S23 C7ক': r'$\frac{x^{2}}{1-cosax}$ হলো $\frac{a^{2}}{2}$ এর উল্টো  ⇒  $\frac{2}{a^{2}}$',
 'K25 M10': r'$\frac{sinx°}{x}=\frac{π}{180}$',
 'J21 M22': r'$\frac{x}{sinx°}=\frac{180}{π}$',
 'S25 C6ক': r'$\frac{sin^{-1}ax}{bx}=\frac{a}{b}=\frac{5}{1}$',
 'K23 M2': r'$\frac{tan^{-1}ax}{bx}=\frac{a}{b}$, $a=\frac{1}{2}$, $b=3$  ⇒  $\frac{1}{6}$',
 'J22 M5': r'$\frac{tan^{-1}ax}{bx}=\frac{a}{b}=\frac{2}{3}$',
 'B22 M10': r'$\frac{e^{ax}-1}{bx}=\frac{a}{b}=\frac{2}{2}=1$',
 'K25 C7ক': r'$\frac{e^{ax}-1}{bx}=\frac{2}{a}$  (এখানে হরের সহগ $a$)',
 'K23 M17': r'$\frac{e^{ax}-1}{bx}=\frac{-2}{1}$',
 'C23 M24': r'$\frac{ln(1+ax)}{bx}=\frac{a}{b}=\frac{-3}{3}=-1$',
 'Y23 M15': r'$(1+\frac{a}{x})^{bx}=e^{ab}$, $a=b=1$; বাড়তি $(1+\frac{1}{x})^{5}\to 1$',
 'S23 M1': r'$(1+\frac{a}{x})^{bx}=e^{ab}$, $a=3$, $b=4$  ⇒  $e^{12}$',
 'S23 M18': r'$\frac{x^{m}-a^{m}}{x^{n}-a^{n}}\to \frac{m}{n}a^{m-n}=\frac{3}{2}·3^{1}=\frac{9}{2}$',
 'Y23 C6ক': r'$\frac{m}{n}a^{m-n}$, $m=\frac{3}{2}$, $n=\frac{1}{2}$  ⇒  $3a^{1}=3a$',
 'D21 C5ক': r'$\frac{m}{n}b^{m-n}$, $m=\frac{9}{2}$, $n=\frac{1}{2}$  ⇒  $9b^{4}$',
 'J25 M5': r'ঘাত সমান  ⇒  মুখ্য সহগের অনুপাত $\frac{4}{4}=1$',
 'B23 M6': r'ঘাত সমান  ⇒  $\frac{2}{2}=1$',
 'D22 M4': r'ঘাত সমান  ⇒  $\frac{2}{3}$',
 'J21 M5': r'লবের ঘাত ($1$) < হরের ঘাত ($2$)  ⇒  $0$',
 'C23 C6ক': r'ঘাত সমান ($4$)  ⇒  $\frac{1}{3}$',
}
def _key(tag):
    for k in QC:
        if T(k).split(';')[0] == tag.split(';')[0]: return k
_new = []
for it in D:
    if it[0] == 'X':
        k = _key(it[2])
        if k:
            ls = list(it[3]); line = '**সূত্রে যাচাই :**  ' + QC[k]
            if ls[-1].startswith('**সঠিক উত্তর'): ls.insert(len(ls) - 1, line)
            else: ls.append(line)
            it = ('X', it[1], it[2], ls)
    _new.append(it)
    if it[0] == 'H':
        for kk, v in KB.items():
            if kk in it[1]: _new.append(('BOX', 0, v))
D[:] = _new
assert sum(1 for it in D if it[0] == 'X' and any('সূত্রে যাচাই' in l for l in it[3])) == len(QC), 'QC miss'

# উত্তরমালা
_rows = []; _t = START - 1; _n = 0
for it in D:
    if it[0] == 'H': _t += 1; _n = 0
    if it[0] != 'X': continue
    _n += 1
    last = it[3][-1] if not it[3][-1].startswith('**সূত্রে') else it[3][-2]
    for l in reversed(it[3]):
        if '[[' in l or l.startswith('**সঠিক উত্তর'): last = l; break
    if last.startswith('**সঠিক উত্তর'):
        a = last.replace('**সঠিক উত্তর :  ', '').rstrip('*')
    else:
        c = _re.findall(r'\[\[(.*?)\]\]', last)[-1]
        a = c if '$' in c else '$' + c + '$'
    src = it[2].split(';')[0].replace(' বোর্ড', '')
    for _f, _sh in (('ময়মনসিংহ','ম.'),('দিনাজপুর','দি.'),('চট্টগ্রাম','চ.'),('কুমিল্লা','কু.'),('রাজশাহী','রা.'),('বরিশাল','ব.'),('সিলেট','সি.'),('যশোর','য.'),('ঢাকা','ঢা.')):
        src = src.replace(_f, _sh)
    src = src.replace(', ', ' ')
    if 'অবিচ্ছিন্ন' in a: a = 'অবিচ্ছিন্ন'
    _rows.append([('%d.%d' % (_t, _n)).translate(BN), src, a])
_half = (len(_rows) + 1) // 2
_tab = [['সমস্যা', 'উৎস', 'উত্তর', 'সমস্যা', 'উৎস', 'উত্তর']]
for i in range(_half):
    r = _rows[i] + (_rows[i + _half] if i + _half < len(_rows) else ['', '', ''])
    _tab.append(r)
D += [('H', 'উত্তরমালা — এক নজরে')]
D += [('L', 'ঢা. = ঢাকা,  ব. = বরিশাল,  য. = যশোর,  সি. = সিলেট,  চ. = চট্টগ্রাম,  কু. = কুমিল্লা,  দি. = দিনাজপুর,  রা. = রাজশাহী,  ম. = ময়মনসিংহ বোর্ড', 1)]
D += [('TABW', [760, 2300, 2439, 760, 2300, 2439], _tab)]
