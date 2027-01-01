import sys, re, copy, os
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree

SRC, DST = sys.argv[1], sys.argv[2]
d = docx.Document(SRC)
body = d.element.body
W = lambda t: qn('w:' + t)

def el(tag, **attrs):
    e = OxmlElement('w:' + tag)
    for k, v in attrs.items():
        e.set(W(k), str(v))
    return e

def ptext(p):
    return ''.join(x.text or '' for x in p.iter(W('t')))

def get_ppr(p):
    ppr = p.find(W('pPr'))
    if ppr is None:
        ppr = el('pPr'); p.insert(0, ppr)
    return ppr

# pPr child order (subset) to keep schema-valid
ORDER = ['pStyle','keepNext','keepLines','pageBreakBefore','widowControl','pBdr','shd','tabs',
         'spacing','ind','jc','outlineLvl','rPr','sectPr']
def set_child(ppr, new):
    tag = etree.QName(new).localname
    old = ppr.find(W(tag))
    if old is not None:
        ppr.replace(old, new); return new
    idx = ORDER.index(tag)
    for i, ch in enumerate(ppr):
        ln = etree.QName(ch).localname
        if ln in ORDER and ORDER.index(ln) > idx:
            ch.addprevious(new); return new
    ppr.append(new); return new

def rm_child(ppr, tag):
    o = ppr.find(W(tag))
    if o is not None: ppr.remove(o)

def border(side, val='single', sz=4, space=1, color='000000'):
    return el(side, val=val, sz=sz, space=space, color=color)

def run_props(r):
    rpr = r.find(W('rPr'))
    if rpr is None:
        rpr = el('rPr'); r.insert(0, rpr)
    return rpr

RORDER = ['rStyle','rFonts','b','bCs','i','iCs','caps','strike','color','spacing','sz','szCs','highlight','u','shd','vertAlign']
def rset(rpr, new):
    tag = etree.QName(new).localname
    old = rpr.find(W(tag))
    if old is not None:
        rpr.replace(old, new); return
    idx = RORDER.index(tag)
    for ch in rpr:
        ln = etree.QName(ch).localname
        if ln in RORDER and RORDER.index(ln) > idx:
            ch.addprevious(new); return
        if ln not in RORDER:   # w14 extensions etc. go last
            ch.addprevious(new); return
    rpr.append(new)

def mkrun(text, sz=None, b=False, color=None, shd=None, font='Times New Roman'):
    r = el('r'); rpr = el('rPr'); r.append(rpr)
    rpr.append(el('rFonts', ascii=font, hAnsi=font, cs='Shonar Bangla', eastAsia=font))
    if b: rpr.append(el('b')); rpr.append(el('bCs'))
    if color: rpr.append(el('color', val=color))
    if sz: rpr.append(el('sz', val=sz)); rpr.append(el('szCs', val=sz))
    if shd: rpr.append(el('shd', val='clear', color='auto', fill=shd))
    t = el('t'); t.text = text; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    r.append(t)
    return r

# ---------- style tweaks ----------
st = d.styles.element
def style(sid):
    return st.find(f"{W('style')}[@{W('styleId')}='{sid}']")
q = style('Question')
qr = q.find(W('rPr'))
for t in ('sz', 'szCs'):
    o = qr.find(W(t))
    if o is None: o = el(t); qr.append(o)
    o.set(W('val'), '22')

# ---------- classify & restyle paragraphs ----------
paras = [p for p in body if p.tag == W('p')]
counts = {}
cur = None
n_prob = 0
for i, p in enumerate(paras):
    ppr = get_ppr(p)
    sty = ppr.find(W('pStyle'))
    sty = sty.get(W('val')) if sty is not None else ''
    txt = ptext(p)
    shd = ppr.find(W('shd'))
    fill = shd.get(W('fill')) if shd is not None else None

    if sty == 'Heading1':
        set_child(ppr, el('spacing', before=0, after=40))
        continue
    if i == 1:   # info strip
        continue
    if sty == 'Heading2':
        m = re.match(r'\s*(টাইপ \S+|পরিশিষ্ট)', txt)
        cur = m.group(1) if m else txt.strip()
        counts.setdefault(cur, 0)
        bd = el('pBdr')
        bd.append(border('top', sz=12, space=2)); bd.append(border('left', sz=12, space=3))
        bd.append(border('bottom', sz=12, space=2)); bd.append(border('right', sz=12, space=3))
        set_child(ppr, bd)
        set_child(ppr, el('shd', val='clear', color='auto', fill='D9D9D9'))
        set_child(ppr, el('spacing', before=140, after=60, line=240, lineRule='auto'))
        set_child(ppr, el('ind', left=30, right=30))
        set_child(ppr, el('keepNext'))
        for r in p.iter(W('r')):
            rpr = run_props(r)
            rset(rpr, el('sz', val=23)); rset(rpr, el('szCs', val=23)); rset(rpr, el('b')); rset(rpr, el('bCs'))
        continue
    if fill == 'F2F2F2':   # sub-topic heading
        set_child(ppr, el('spacing', before=90, after=20, line=240, lineRule='auto'))
        set_child(ppr, el('shd', val='clear', color='auto', fill='EDEDED'))
        bd = el('pBdr'); bd.append(border('left', sz=24, space=4, color='000000'))
        set_child(ppr, bd)
        for r in p.iter(W('r')):
            rpr = run_props(r); rset(rpr, el('sz', val=21)); rset(rpr, el('szCs', val=21))
        continue
    if txt.startswith('Case-'):
        set_child(ppr, el('spacing', before=50, after=10, line=240, lineRule='auto'))
        set_child(ppr, el('ind', left=40, right=0, firstLine=0))
        bd = el('pBdr'); bd.append(border('bottom', val='dotted', sz=4, space=1, color='7F7F7F'))
        set_child(ppr, bd)
        runs = list(p.iter(W('r')))
        if os.environ.get('STRIPCASE'):
            for ch in list(p):
                if ch.tag != W('pPr'): p.remove(ch)
            set_child(ppr, el('spacing', before=0, after=40, line=100, lineRule='exact'))
            rm_child(ppr, 'keepLines')
            continue
        for r in runs:
            rpr = run_props(r); rset(rpr, el('sz', val=19)); rset(rpr, el('szCs', val=19))
        continue
    if fill == 'E8E8E8' and txt.startswith('সমস্যা'):
        n_prob += 1
        counts[cur] = counts.get(cur, 0) + 1
        rm_child(ppr, 'shd')
        set_child(ppr, el('spacing', before=45, after=15, line=245, lineRule='auto'))
        set_child(ppr, el('ind', left=600, right=0, hanging=600))
        tabs = el('tabs'); tabs.append(el('tab', val='left', pos=600)); set_child(ppr, tabs)
        # replace "সমস্যা ১.১ : " with a number badge
        first = p.find(W('r'))
        t = first.find(W('t'))
        m = re.match(r'সমস্যা\s*(\S+)\s*:\s*', t.text)
        assert m, t.text
        rest = t.text[m.end():]
        num = m.group(1)
        first.addprevious(mkrun('\u00a0' + num + '\u00a0', sz=20, b=True, shd='D9D9D9'))
        tab = el('r'); tab.append(el('tab')); first.addprevious(tab)
        if rest: t.text = rest
        else: p.remove(first)
        # exam / source tags: smaller, grey
        for r in p.findall(W('r')):
            tt = r.find(W('t'))
            if tt is None or tt.text is None: continue
            s = tt.text.strip()
            if s.startswith('[') and s.endswith(']'):
                rpr = run_props(r)
                rset(rpr, el('sz', val=17)); rset(rpr, el('szCs', val=17))
                rset(rpr, el('color', val='404040'))
        continue
    # everything else (continuation lines, figure paras): tighten
    sp = ppr.find(W('spacing'))
    if sp is not None:
        for a in ('before', 'after'):
            v = sp.get(W(a))
            if v: sp.set(W(a), str(min(int(v), 30)))

print('problems', n_prob, counts)

# ---------- contents / tracker table ----------
def cell(text, w, b=False, fill=None, jc='left', sz=18):
    tc = el('tc'); tcpr = el('tcPr'); tc.append(tcpr)
    tcpr.append(el('tcW', w=w, type='dxa'))
    if fill: tcpr.append(el('shd', val='clear', color='auto', fill=fill))
    mar = el('tcMar'); mar.append(el('top', w=10, type='dxa')); mar.append(el('bottom', w=10, type='dxa'))
    mar.append(el('left', w=50, type='dxa')); mar.append(el('right', w=50, type='dxa')); tcpr.append(mar)
    tcpr.append(el('vAlign', val='center'))
    pp = el('p'); ppr = el('pPr'); pp.append(ppr)
    ppr.append(el('spacing', before=0, after=0, line=228, lineRule='auto'))
    ppr.append(el('ind', left=0, firstLine=0)); ppr.append(el('jc', val=jc))
    pp.append(mkrun(text, sz=sz, b=b)); tc.append(pp)
    return tc

titles = {}
for p in paras:
    ppr = p.find(W('pPr')); s = ppr.find(W('pStyle')) if ppr is not None else None
    if s is not None and s.get(W('val')) == 'Heading2':
        txt = ptext(p).strip()
        m = re.match(r'(টাইপ \S+|পরিশিষ্ট)\s*:\s*(.*)', txt)
        if m: titles[m.group(1)] = m.group(2)
keys = [k for k in counts if k in titles]
def short(k): return k.replace('টাইপ ', '')
def topic(k):
    s = titles[k]
    s = re.sub(r'\s*\(.*?\)?$', '', s) if len(s) > 34 else s
    return s
rows = [(short(k), topic(k), str(counts[k])) for k in keys]
bn = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
total = sum(counts[k] for k in keys)
half = (len(rows) + 1) // 2
L, R = rows[:half], rows[half:]
widths = [520, 3700, 620, 450]
tbl = el('tbl'); tp = el('tblPr'); tbl.append(tp)
tp.append(el('tblW', w=sum(widths) * 2 + 120, type='dxa')); tp.append(el('jc', val='center'))
bd = el('tblBorders')
for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
    bd.append(el(s, val='single', sz=4, space=0, color='7F7F7F'))
tp.append(bd); tp.append(el('tblLayout', val='fixed'))
g = el('tblGrid')
for w in widths + [120] + widths: g.append(el('gridCol', w=w))
tbl.append(g)
def row(cells):
    tr = el('tr'); trp = el('trPr'); trp.append(el('cantSplit')); tr.append(trp)
    for c in cells: tr.append(c)
    return tr
def gap(fill=None):
    tc = el('tc'); tcpr = el('tcPr'); tc.append(tcpr); tcpr.append(el('tcW', w=120, type='dxa'))
    b = el('tcBorders')
    for s in ('top', 'bottom'): b.append(el(s, val='nil'))
    tcpr.append(b)
    pp = el('p'); ppr = el('pPr'); pp.append(ppr); ppr.append(el('spacing', before=0, after=0)); tc.append(pp)
    return tc
hdr = ['টাইপ', 'বিষয়', 'প্রশ্ন', '✓']
def hcells(): return [cell(h, w, b=True, fill='D9D9D9', jc='center') for h, w in zip(hdr, widths)]
tbl.append(row(hcells() + [gap()] + hcells()))
for i in range(half):
    cs = []
    for side in (L, R):
        if i < len(side):
            a, b_, c = side[i]
            cs += [cell(a, widths[0], b=True, jc='center'), cell(b_, widths[1]),
                   cell(c.translate(bn), widths[2], jc='center'), cell('\u2610', widths[3], jc='center')]
        else:
            cs += [cell('', w) for w in widths]
        if side is L: cs.append(gap())
    tbl.append(row(cs))

info = paras[1]
def note_para(runs, before=40, after=40, jc='center'):
    pp = el('p'); ppr = el('pPr'); pp.append(ppr)
    ppr.append(el('spacing', before=before, after=after, line=240, lineRule='auto'))
    ppr.append(el('ind', left=0, firstLine=0)); ppr.append(el('jc', val=jc))
    for r in runs: pp.append(r)
    return pp
tot = note_para([mkrun('মোট প্রশ্ন: ' + str(total).translate(bn) + 'টি', sz=20, b=True),
                 mkrun('   |   ১৪টি টাইপ + পরিশিষ্ট', sz=18)], before=60, after=30)
legend = note_para([
    mkrun('\u2610', sz=18), mkrun(' = সমাধান শেষে টিক দাও     ', sz=17),
    mkrun('\u00a0১.১\u00a0', sz=17, b=True, shd='D9D9D9'), mkrun(' = টাইপ.প্রশ্ন নম্বর     ', sz=17),
    mkrun('[ ]', sz=17, b=True, color='404040'), mkrun(' = বোর্ড / ভর্তি পরীক্ষা / মেইন শিটের উৎস', sz=17)],
    before=40, after=60)
pass

# section break after legend: section 1 = single column
final_sp = body.find(W('sectPr'))
sp1 = copy.deepcopy(final_sp)
pm = sp1.find(W('pgMar'))
for k, v in dict(top=340, bottom=400, left=400, right=400, header=0, footer=150).items():
    pm.set(W(k), str(v))
c1 = sp1.find(W('cols')); c1.attrib.clear(); c1.set(W('space'), '340')
lp = info.find(W('pPr')); lp.append(sp1)
# final section: two columns, continuous, separator line
pm = final_sp.find(W('pgMar'))
for k, v in dict(top=340, bottom=400, left=400, right=400, header=0, footer=150).items():
    pm.set(W(k), str(v))
c = final_sp.find(W('cols')); c.attrib.clear()
c.set(W('num'), '2'); c.set(W('space'), '300'); c.set(W('sep'), '1')
ty = el('type', val='continuous')
final_sp.find(W('footnotePr')).addnext(ty) if final_sp.find(W('footnotePr')) is not None else final_sp.insert(0, ty)

d.save(DST)
