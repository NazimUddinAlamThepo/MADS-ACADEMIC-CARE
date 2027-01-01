import sys, re, copy
src = open(sys.path[0] + '/addtop.py', encoding='utf8').read().split('d = docx.Document(SRC)')[0]
exec(src)      # helpers + ADD (problem statements); SRC, DST, MODE from argv

LEC = "d:/HSC/Math By MAD's Academy/1st Paper/m-1-1/01 Higher Math 1st Paper/Ch06-07 Trigonometry/Trigonometry Chapter 7 - Lecture Sheet ({}).docx"
# (type key, new num, ADD-entry index, [(lecture sheet, first para, end para, label)])
PLAN = [
 ('টাইপ ৩', '৩.৩৮', 0, [('T-03', 130, 133, None)]),
 ('টাইপ ৪', '৪.২৪', 0, [('T-04', 52, 56, None)]),
 ('টাইপ ৫', '৫.৩৪', 0, [('T-05', 278, 283, None)]),
 ('টাইপ ৬', '৬.৩৩', 0, [('T-06', 16, 20, 'প্রমাণ :  (i)  '), ('T-06', 26, 30, '(ii)  ')]),
 ('টাইপ ৭', '৭.২৩', 0, [('T-07', 37, 40, 'T7')]),
 ('টাইপ ৯', '৯.২৮', 1, [('T-09', 40, 42, None)]),
 ('টাইপ ১০', '১০.৩৫', 0, [('T-10', 29, 32, None)]),
]
W = lambda t: qn('w:' + t)
def ptext(p): return ''.join(x.text or '' for x in p.iter(W('t')))
cache = {}
def lec(name):
    if name not in cache:
        dd = docx.Document(LEC.format(name))
        cache[name] = list(dd.element.body.iter(W('p')))
    return cache[name]

SOLPPR = '<w:pPr {ns}><w:pStyle w:val="Question"/>{kn}<w:keepLines/><w:spacing w:before="10" w:after="30" w:line="252" w:lineRule="auto"/><w:ind w:left="120" w:right="0" w:firstLine="0"/></w:pPr>'
def clean(p, last):
    p = copy.deepcopy(p)
    old = p.find(W('pPr'))
    new = etree.fromstring(SOLPPR.format(ns=f'xmlns:w="{WNS}"', kn='' if last else '<w:keepNext/>'))
    if old is not None: p.replace(old, new)
    else: p.insert(0, new)
    for tag in ('color', 'shd', 'highlight', 'sz', 'szCs'):
        for e in p.iter(W(tag)):
            if e.getparent().tag == W('rPr'): e.getparent().remove(e)
    return p
def relabel(p, text):
    t = p.find(f'{W("r")}/{W("t")}')
    t.text = text

d = docx.Document(SRC)
body = d.element.body
def is_h2(e):
    if e.tag != W('p'): return False
    s = e.find(f"{W('pPr')}/{W('pStyle')}")
    return s is not None and s.get(W('val')) == 'Heading2'
h2 = [e for e in body if is_h2(e)]
names = []
for e in h2:
    m = re.match(r'\s*(টাইপ \S+|পরিশিষ্ট|প্রশ্নসূচি|উত্তরমালা)', ptext(e))
    names.append(m.group(1) if m else ptext(e))
for key, num, k, blocks in PLAN:
    _, q, tag, _ = ADD[key][k]
    nxt = h2[names.index(key) + 1]
    new = [heading(H), problem(num, q, tag)]
    if MODE == 'full':
        sols = []
        for sheet, a, b, label in blocks:
            ps = lec(sheet)
            chunk = [ps[i] for i in range(a, b)]
            for j, p in enumerate(chunk):
                sols.append([p, label if j == 0 else None])
        out = []
        for j, (p, label) in enumerate(sols):
            c = clean(p, last=(j == len(sols) - 1))
            if label == 'T7':
                pass
            elif label:
                relabel(c, label)
            out.append(c)
        if key == 'টাইপ ৭':
            # lines: formula / (ii) tan20 tan40 tan80 = √3 / (iii) ×tan60 = 3
            t = out[1].find(f'{W("r")}/{W("t")}'); assert t.text.startswith('(ii)'), t.text; t.text = 'θ = 20° বসিয়ে:  '
            t = out[2].find(f'{W("r")}/{W("t")}'); assert t.text.startswith('(iii)'), t.text; t.text = '∴ বামপক্ষ = '
        new += out
    for e in new:
        nxt.addprevious(e)
allnums = [re.match(r'সমস্যা (\S+) :', ptext(p)).group(1) for p in body.iter(W('p')) if re.match(r'সমস্যা (\S+) :', ptext(p))]
assert len(allnums) == len(set(allnums))
print('total problems', len(allnums))
d.save(DST)
