import sys, re, copy
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
SRC, DST = sys.argv[1], sys.argv[2]
W = lambda t: qn('w:' + t)
d = docx.Document(SRC)
body = d.element.body
COLW = 5400
def ptext(e): return ''.join(x.text or '' for x in e.iter(W('t')))

# 1) end the two-column section before the index / answer tables
final = body.find(W('sectPr'))
h = [e for e in body if e.tag == W('p') and ptext(e).strip().startswith('প্রশ্নসূচি')][0]
prev = h.getprevious()
while prev.tag != W('p'): prev = prev.getprevious()
sp2 = copy.deepcopy(final)            # currently 2-col continuous
ppr = prev.find(W('pPr'))
if ppr is None:
    ppr = OxmlElement('w:pPr'); prev.insert(0, ppr)
old = ppr.find(W('sectPr'))
if old is not None: ppr.remove(old)
ppr.append(sp2)
c = final.find(W('cols')); c.attrib.clear(); c.set(W('space'), '425')
t = final.find(W('type')); t.set(W('val'), 'nextPage')

# 2) tables inside the two-column part
end_idx = list(body).index(h)
n_box = n_side = 0
for tbl in [e for e in list(body)[:end_idx] if e.tag == W('tbl')]:
    grid = [int(g.get(W('w'))) for g in tbl.iter(W('gridCol'))]
    has_fig = tbl.find('.//' + W('drawing')) is not None
    if len(grid) == 1:
        tp = tbl.find(W('tblPr'))
        tw = tp.find(W('tblW')); tw.set(W('w'), str(COLW)); tw.set(W('type'), 'dxa')
        for g in tbl.iter(W('gridCol')): g.set(W('w'), str(COLW))
        for tcw in tbl.iter(W('tcW')): tcw.set(W('w'), str(COLW)); tcw.set(W('type'), 'dxa')
        ind = tp.find(W('tblInd'))
        if ind is not None: tp.remove(ind)
        n_box += 1
    elif len(grid) == 2 and has_fig:
        # unwrap: text cell paragraphs, then figure cell paragraphs (centred)
        cells = tbl.findall(f'{W("tr")}/{W("tc")}')
        txt = [c for c in cells if c.find('.//' + W('drawing')) is None]
        fig = [c for c in cells if c.find('.//' + W('drawing')) is not None]
        out = []
        for cell in txt + fig:
            for p in cell.findall(W('p')):
                if not ptext(p).strip() and p.find('.//' + W('drawing')) is None and p.find('.//' + qn('m:oMath')) is None:
                    continue
                if cell in fig:
                    pp = p.find(W('pPr'))
                    if pp is None: pp = OxmlElement('w:pPr'); p.insert(0, pp)
                    jc = pp.find(W('jc'))
                    if jc is None:
                        jc = OxmlElement('w:jc')
                        rp = pp.find(W('rPr'))
                        if rp is not None: rp.addprevious(jc)
                        else: pp.append(jc)
                    jc.set(W('val'), 'center')
                out.append(p)
        for p in out: tbl.addprevious(p)
        body.remove(tbl)
        n_side += 1
    else:
        print('other table', grid)
print('boxes', n_box, 'side-figure tables unwrapped', n_side)
d.save(DST)

# 3) let long math lines wrap: split oMath at top-level ", "
from lxml import etree
M = lambda t: qn('m:' + t)
d = docx.Document(DST); body = d.element.body
nsplit = 0
for om in list(body.iter(M('oMath'))):
    if om.getparent().tag != W('p'): continue
    txt = ''.join(t.text or '' for t in om.iter(M('t')))
    if len(txt) < 40 or ', ' not in txt: continue
    groups = [[]]
    for ch in list(om):
        tt = ch.find(M('t')) if ch.tag == M('r') else None
        if tt is not None and tt.text and ', ' in tt.text:
            parts = tt.text.split(', ')
            for k, part in enumerate(parts):
                if part:
                    r = copy.deepcopy(ch); r.find(M('t')).text = part; groups[-1].append(r)
                if k < len(parts) - 1: groups.append([])
        else:
            groups[-1].append(ch)
    if len(groups) < 2: continue
    anchor = om
    for k, g in enumerate(groups):
        if k:
            sep = etree.fromstring('<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr><w:t xml:space="preserve">, </w:t></w:r>')
            anchor.addnext(sep); anchor = sep
        if not g: continue
        nom = OxmlElement('m:oMath')
        for c in g: nom.append(c)
        anchor.addnext(nom); anchor = nom
    om.getparent().remove(om)
    nsplit += 1
print('split math', nsplit)
d.save(DST)
