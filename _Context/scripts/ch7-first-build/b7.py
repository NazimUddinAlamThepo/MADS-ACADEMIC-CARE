# -*- coding: utf-8 -*-
import re as _re
import core
import engine as _eng
_eng.CMD.update({'sum': 'Σ', 'prod': 'Π', 'parallel': '∥', 'angle': '∠', 'perp': '⊥'})
from core import P, BRD, BN, tag, X, DUPS
import pa, pbq, pc, pd  # noqa: F401  (fill P)
import exa, exb, exc, exd, exf  # noqa: F401  (fill X, DUPS)

START = 1
KIND = 'Solve'
XLAB = 'সমস্যা'
TITLE = 'Board & Admission Question Sheet : টাইপভিত্তিক সমাধান'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'বোর্ড + ভর্তি পরীক্ষা — T-01 থেকে T-14']
OUT = 'b7'
D = []

TYPES = {
    1: 'সংযুক্ত কোণ ও কোণের পরিবর্তন',
    2: 'ধারা সংক্রান্ত ত্রিকোণমিতিক সমস্যা',
    3: 'যৌগিক কোণের সূত্র: মান নির্ণয় ও প্রমাণ',
    4: 'যোগফল ↔ গুণফল রূপান্তর',
    5: 'যৌগিক কোণ — শর্তসাপেক্ষ প্রমাণ',
    6: 'গুণিতক কোণ: 2A ও 3A সূত্রের প্রয়োগ',
    7: 'গুণিতক কোণ: বিশেষ কোণের গুণফল ও মান',
    8: 'গুণিতক কোণ — শর্তসাপেক্ষ প্রমাণ',
    9: 'উপগুণিতক কোণের ত্রিকোণমিতিক অনুপাত',
    10: 'A + B + C = π : sin ও cos সম্বলিত অভেদ',
    11: 'A + B + C = π : tan ও cot সম্বলিত অভেদ',
    12: 'ত্রিভুজের কোণ ও বাহু নির্ণয় (সাইন ও কোসাইন সূত্র)',
    13: 'ত্রিভুজের ক্ষেত্রফল, পরিব্যাসার্ধ ও অন্তর্ব্যাসার্ধ',
    14: 'ত্রিভুজের প্রকৃতি নির্ণয় ও শর্তসাপেক্ষ প্রমাণ',
}

KB = {
    1: [r'**চেনার উপায়:** $-θ$, $\frac{π}{2}±θ$, $π±θ$ বা বড় কোণ;  একটি অনুপাত ও চতুর্ভাগ দেওয়া থাকে।',
        r'$sin(-θ)=-sinθ$,  $cos(-θ)=cosθ$,  $tan(-θ)=-tanθ$,  $cosec(-θ)=-cosecθ$,  $sec(-θ)=secθ$',
        r'চিহ্ন: ১ম ভাগে সব $+$, ২য় ভাগে sin/cosec $+$, ৩য় ভাগে tan/cot $+$, ৪র্থ ভাগে cos/sec $+$;    বৃত্তচাপ $s=rθ$ (রেডিয়ান)'],
    2: [r'**চেনার উপায়:** অনেকগুলো পদের যোগফল বা গুণফল (ধারা), যেখানে প্রথম ও শেষ পদের কোণের যোগফল $90°$ বা $180°$।',
        r'$sin^{2}θ+sin^{2}(90°-θ)=1$,   $cos^{2}θ+cos^{2}(90°-θ)=1$,   $tanθ·tan(90°-θ)=1$',
        r'$sin(180°-θ)=sinθ$,   $cos^{2}(180°-θ)=cos^{2}θ$;    আগে পদসংখ্যা গোনো — বিজোড় হলে মাঝের পদ আলাদা থাকে'],
    3: [r'**চেনার উপায়:** কোণের যোগফল/অন্তর $45°$, $60°$, $90°$ হয়;  বা $75°$, $15°$ এর মান।',
        r'$sin(A±B)=sinAcosB±cosAsinB$,      $cos(A±B)=cosAcosB∓sinAsinB$',
        r'$tan(A±B)=\frac{tanA±tanB}{1∓tanAtanB}$',
        r'$A+B=45°$ হলে $tanA+tanB+tanAtanB=1$;    $sin^{2}A-sin^{2}B=sin(A+B)sin(A-B)$'],
    4: [r'**চেনার উপায়:** দুইটি sin/cos এর যোগ-বিয়োগ বা গুণফল;  $sinθ+cosθ$ আকার।',
        r'$sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$,   $sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$',
        r'$cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}$,   $cosC-cosD=-2sin\frac{C+D}{2}sin\frac{C-D}{2}$',
        r'$2cosAcosB=cos(A+B)+cos(A-B)$;    $sinθ+cosθ=sinθ+sin(90°-θ)$',
        r'$sin(θ+120°)+sin(θ+240°)=2sin(θ+180°)cos60°=-sinθ$'],
    5: [r'**চেনার উপায়:** দুইটি সমীকরণ/শর্ত দিয়ে অন্য একটি সম্পর্ক দেখাতে বলা।',
        r'যোগফল দুইটি দিলে: ভাগ করে $tan\frac{x+y}{2}$;   বর্গ করে যোগ করলে $cos(x-y)$',
        r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}$,   $1+cosθ=2cos^{2}\frac{θ}{2}$,   $1-cosθ=2sin^{2}\frac{θ}{2}$;   যোজন-বিয়োজন'],
    6: [r'$sin2A=2sinAcosA=\frac{2tanA}{1+tan^{2}A}$,   $cos2A=\frac{1-tan^{2}A}{1+tan^{2}A}$,   $tan2A=\frac{2tanA}{1-tan^{2}A}$',
        r'$sin3A=3sinA-4sin^{3}A$,   $cos3A=4cos^{3}A-3cosA$,   $tan3A=\frac{3tanA-tan^{3}A}{1-3tan^{2}A}$',
        r'৬০°/১২০° ব্যবধানের কোণ:  $cos^{2}θ=\frac{1+cos2θ}{2}$,   $4cos^{3}θ=3cosθ+cos3θ$,   $cos(2θ+120°)+cos(2θ-120°)=-cos2θ$'],
    7: [r'**চেনার উপায়:** $20°, 40°, 80°$ বা $10°, 50°, 70°$ জাতীয় কোণের গুণফল;  $\frac{\sqrt{3}}{sin}-\frac{1}{cos}$ আকার।',
        r'$sinθsin(60°-θ)sin(60°+θ)=\frac{1}{4}sin3θ$,   $cosθcos(60°-θ)cos(60°+θ)=\frac{1}{4}cos3θ$',
        r'$tanθtan(60°-θ)tan(60°+θ)=tan3θ$;    $\sqrt{3}cosθ-sinθ=2sin(60°-θ)$'],
    8: [r'**চেনার উপায়:** $tanθ$ বা $tan^{2}θ$ এর শর্ত দিয়ে $cos2θ$, $sin2θ$ যুক্ত সম্পর্ক।',
        r'$cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}$,   $sin2θ=\frac{2tanθ}{1+tan^{2}θ}$  — শর্তটি সরাসরি বসাও'],
    9: [r'**চেনার উপায়:** $\frac{θ}{2}$, $\frac{θ}{4}$ কোণ;  বারবার বর্গমূল ($\sqrt{2+\sqrt{2+…}}$)।',
        r'$2+2cos2θ=4cos^{2}θ$  ⇒  $\sqrt{2+2cos2θ}=2cosθ$;    $2-2cos2θ=4sin^{2}θ$',
        r'$tan^{2}\frac{θ}{2}=\frac{1-cosθ}{1+cosθ}$,   $cosθ=\frac{1-tan^{2}\frac{θ}{2}}{1+tan^{2}\frac{θ}{2}}$,   $1+sinθ=(sin\frac{θ}{2}+cos\frac{θ}{2})^{2}$'],
    10: [r'**কৌশল:** প্রথম দুইটি পদ জোড়া করে যোগ→গুণ; $A+B=π-C$ বসিয়ে সাধারণ উৎপাদক বের করো।',
         r'$sin(A+B)=sinC$,  $cos(A+B)=-cosC$,  $sin\frac{A+B}{2}=cos\frac{C}{2}$,  $cos\frac{A+B}{2}=sin\frac{C}{2}$',
         r'$\sum sin2A=4\prod sinA$,   $\sum cos^{2}A+2\prod cosA=1$,   $\sum sin^{2}A=2+2\prod cosA$'],
    11: [r'$A+B+C=π$:   $tanA+tanB+tanC=tanAtanBtanC$,   $cotAcotB+cotBcotC+cotCcotA=1$',
         r'$A+B+C=\frac{π}{2}$:   $tanAtanB+tanBtanC+tanCtanA=1$',
         r'সমান প্রমাণে:  $\sum x^{2}-\sum xy=\frac{1}{2}\sum (x-y)^{2}=0$  ⇒  $x=y=z$'],
    12: [r'সাইন সূত্র:  $\frac{a}{sinA}=\frac{b}{sinB}=\frac{c}{sinC}=2R$;    কোসাইন সূত্র:  $cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}$',
         r'ট্যানজেন্ট সূত্র:  $tan\frac{A-B}{2}=\frac{a-b}{a+b}cot\frac{C}{2}$;    $(a+b+c)(b+c-a)=3bc$  ⇒  $A=60°$'],
    13: [r'$Δ=\frac{1}{2}bcsinA=\sqrt{s(s-a)(s-b)(s-c)}=\frac{a^{2}sinBsinC}{2sinA}$',
         r'$R=\frac{abc}{4Δ}$,   $r=\frac{Δ}{s}$;    বৃত্তকলা $=\frac{1}{2}r^{2}θ$'],
    14: [r'$\frac{b+c}{a}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$,   $\frac{b-c}{a}=\frac{sin\frac{B-C}{2}}{cos\frac{A}{2}}$   (সাইন সূত্র + যোগ→গুণ)',
         r'প্রক্ষেপণ সূত্র:  $a=bcosC+ccosB$;    $\frac{A}{2}+B=\frac{π}{2}+\frac{B-C}{2}$',
         r'$cosA+cosB=sinC$ ধরনের শর্তে কোণের অর্ধেক নিয়ে কাটাকাটি ⇒ সমকোণী'],
}



NUM = {}
ANS = []          # (number, source, answer) for every value-type problem


def _score(lines):
    return sum(len(_re.sub(r'\\[a-zA-Z]+|[{}$^_\[\]]', '', l)) for l in lines)


def _isproof(text):
    return bool(_re.search(r'প্রমাণ কর|দেখাও', text))


def _ans(lines):
    hl = [c for l in lines for c in _re.findall(r'\[\[(.*?)\]\]', l)]
    a = hl[-1] if hl else ''
    return a if ('$' in a or not a) else '$' + a + '$'


from grp import G, LV
from exd import NK
from exf import REMOVED
import cases as _cs
G0 = G
# teacher's style: plain ' for minutes (38°15') instead of the prime sign
_pr = lambda v: v.replace('′', "'") if isinstance(v, str) else ([_pr(x) for x in v] if isinstance(v, list) else v)
for _t in P: P[_t][:] = [tuple(_pr(x) for x in e) for e in P[_t]]
for _t in X: X[_t][:] = [tuple(_pr(x) for x in e) for e in X[_t]]
G = {t: [(ttl, ' '.join(NK.get(k, k) for k in keys.split())) for ttl, keys in g] for t, g in G.items()}
LVN = {'E': 'সহজ', 'M': 'মাঝারি', 'A': 'উচ্চতর'}
MARK = {0: '২', 1: '৪', 2: '৪'}
UNI = {}
for _t in DUPS:
    for _src, _key in DUPS[_t]:
        _h = _src.split('  (')[0].strip()
        UNI.setdefault(_key, [])
        if _h not in UNI[_key]: UNI[_key].append(_h)
TOC = []
_toc_at = len(D)
for t in range(1, 15):
    D.append(('H', 'টাইপ %s : %s' % (str(t).translate(BN), TYPES[t])))
    D.append(('BOX', 0, KB[t]))
    n = 0
    pool = {'B%d%s' % (e[0], 'কখগ'[e[1]]): ('B', e) for e in P[t]}
    pool.update({'X%d' % i: ('X', e) for i, e in enumerate(X[t])})
    for (_t, _i) in REMOVED:
        if _t == t: pool.pop('X%d' % _i)
    _its = [[(k_, NK.get(v_, v_) if k_ == 'K' else v_) for k_, v_ in _cs.items(t, gi, keys)] for gi, (ttl, keys) in enumerate(G0[t])]
    used = [v_ for g_ in _its for k_, v_ in g_ if k_ == 'K'] + [k_ for (t_, k_) in _cs.APPENDIX if t_ == t]
    assert sorted(used) == sorted(pool), (t, set(pool) ^ set(used), len(used), len(set(used)), sorted(used), sorted(pool))
    for gi, (ttl, keys) in enumerate(G[t]):
        lv = LVN[LV[t][gi]]
        D.append(('C', ttl))
        keys = ' '.join(v_ for k_, v_ in _its[gi] if k_ == 'K')
        _n0 = n + 1; _nb = sum(1 for k_ in keys.split() if k_[0] == 'B')
        for _kk, key in _its[gi]:
            if _kk != 'K':
                D.append((_kk, key)); continue
            kind, e = pool[key]
            n += 1; num = '%d.%d' % (t, n)
            if kind == 'B':
                q, k, text, lines, fig, cm = e
                NUM[(q, k)] = num
                _tg = BRD[q] + ('  •  ' + '; '.join(UNI[(q, k)]) if (q, k) in UNI else '')
                D.append(('X', text, _tg, lines) + ((fig, cm) if fig else ()))
                if not _isproof(text):
                    ANS.append((num, BRD[q], _ans(lines)))
            else:
                _k, src, text, lines, _c = e
                srcb = _re.sub(r'\(([0-9a-z()]+)\)$', lambda m: '(' + m.group(1).translate(BN) + ')', src) if _k == 'M' else src
                srcb = __import__('exd')._full(srcb)
                D.append(('X', text, srcb, lines))
                if not _isproof(text):
                    ANS.append((num, src.split(';')[0].replace(' (MCQ)', '') if _k == 'U' else 'মেইন শিট', _ans(lines)))
        TOC.append((t, lv, ttl, _n0, n, _nb))

# ---- appendix: chapter-6 (circular measure) problem kept at the end, as in the teacher's question sheet
D.append(('H', 'পরিশিষ্ট : অধ্যায় ৬ (বৃত্তীয় পরিমাপ) এর সমস্যা', 'প'))
for _i, (t, key) in enumerate(_cs.APPENDIX, 1):
    q, k, text, lines, fig, cm = next(e for e in P[t] if 'B%d%s' % (e[0], 'কখগ'[e[1]]) == key)
    NUM[(q, k)] = 'প.%d' % _i
    D.append(('X', text, BRD[q] + ('  •  ' + '; '.join(UNI[(q, k)]) if (q, k) in UNI else ''), lines) + ((fig, cm) if fig else ()))
    if not _isproof(text):
        ANS.append((NUM[(q, k)], BRD[q], _ans(lines)))

# resolve "same question" boxes now that every board number is known
_D2 = []
for it in D:
    if it[0] == 'DUPMARK':
        t = it[1]
        txt = ';    '.join('%s → সমস্যা %s' % (src, NUM[key].translate(BN)) for src, key in DUPS[t])
        _D2.append(('TIP', txt, 'এই প্রশ্নগুলো ভর্তি পরীক্ষায়ও এসেছে (ওপরে সমাধান করা)'))
    else:
        _D2.append(it)
D[:] = _D2

_toc = [('C', 'সূচিপত্র ও লেকচার পরিকল্পনা — কোন টাইপে কোন ধারণা, কোন সমস্যা নম্বরে')]
for blk in ((1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11), (12, 13, 14)):
    _tab = [['টাইপ', 'স্তর', 'উপ-গ্রুপ (ধারণা)', 'সমস্যা নম্বর', 'মোট', 'বোর্ড']]
    for t in blk:
        first = True
        for (tt, lv, ttl, a, b, nb) in TOC:
            if tt != t: continue
            rng = ('%d.%d' % (t, a)) if a == b else ('%d.%d – %d.%d' % (t, a, t, b))
            _tab.append([('T-%02d' % t) if first else '', lv, ttl, rng.translate(BN), str(b - a + 1).translate(BN), str(nb).translate(BN)])
            first = False
    _toc.append(('TABW', [950, 1050, 5150, 2000, 850, 998], _tab, 'both'))

# ---- every part present exactly once
_all = [(q, k) for t in P for (q, k, *_r) in P[t]]
assert len(_all) == len(set(_all)) == 165, (len(_all), len(set(_all)),
                                             sorted(set((q, k) for q in range(1, 56) for k in range(3)) - set(_all)))

# ---- প্রশ্নসূচি
D += [('H', 'প্রশ্নসূচি — কোন প্রশ্নের কোন অংশ কোথায়')]
D += [('L', 'ঘরের সংখ্যা = এই শিটের সমস্যা নম্বর (যেমন ৫.৩ = টাইপ ৫ এর ৩ নং সমস্যা)', 1)]
_rows = []
for q in range(1, 56):
    _rows.append([str(q).translate(BN), BRD[q].replace(' বোর্ড', '')] + [NUM[(q, k)].translate(BN) for k in range(3)])
_h = (len(_rows) + 1) // 2
_tab = [['প্রশ্ন', 'বোর্ড', 'ক', 'খ', 'গ'] * 2]
for i in range(_h):
    _tab.append(_rows[i] + (_rows[i + _h] if i + _h < len(_rows) else [''] * 5))
D += [('TABW', [650, 2399, 820, 820, 810] * 2, _tab)]

# ---- উত্তরমালা (মান নির্ণয়ের সমস্যা)
D += [('H', 'উত্তরমালা — মান নির্ণয়ের সমস্যা')]
_rows = [[a.translate(BN), b.replace('-', '\u2011').replace(' ', '\u00a0'), c] for a, b, c in ANS]
_h = (len(_rows) + 1) // 2
_tab = [['সমস্যা', 'উৎস', 'উত্তর'] * 2]
for i in range(_h):
    _tab.append(_rows[i] + (_rows[i + _h] if i + _h < len(_rows) else [''] * 3))
D += [('TABW', [700, 1600, 3199] * 2, _tab)]
