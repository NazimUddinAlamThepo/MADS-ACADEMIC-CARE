import docx, copy, re, sys
from docx.oxml.ns import qn
src, out = sys.argv[1], sys.argv[2]
d = docx.Document(src)
body = d.element.body
B = list(body)
T = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def sty(e):
    p = e.find(qn('w:pPr'))
    if p is None: return '', False
    s = p.find(qn('w:pStyle'))
    return (s.get(qn('w:val')) if s is not None else ''), p.find(qn('w:shd')) is not None
keep = set(); typ = 0; cur = None; figdone = set(); notag = []; nq = 0; npr = 0
for i, e in enumerate(B):
    tag = e.tag.split('}')[1]
    if tag == 'sectPr': keep.add(i); continue
    s, shd = sty(e) if tag == 'p' else ('', False)
    t = T(e)
    if s in ('Heading1',) or i == 1: keep.add(i); continue
    if s == 'Heading2':
        keep.add(i); m = re.search(r'টাইপ\s*(\S+)', t); typ = '০১২৩৪৫৬৭৮৯'.index(m.group(1)[0]) if m else 0; cur = None; continue
    if tag == 'p' and shd:
        cur = None
        if t.startswith('উদাহরণ'):
            keep.add(i); cur = i; nq += 1
            if 'শিট:' not in t: notag.append(t[:70])
            # relabel
            for x in e.iter(qn('w:t')):
                if x.text and x.text.startswith('উদাহরণ'):
                    x.text = x.text.replace('উদাহরণ', 'প্রশ্ন', 1); break
        elif 'শিট:' in t:
            keep.add(i); nq += 1
        elif t.strip() == 'নিজে করো':
            keep.add(i); cur = ('P', i)
        continue
    if tag == 'tbl' and isinstance(cur, tuple):
        # practice table: drop answer column
        grid = e.find(qn('w:tblGrid')); gc = grid.findall(qn('w:gridCol'))
        tot = sum(int(g.get(qn('w:w'))) for g in gc)
        for g in gc[1:]: grid.remove(g)
        gc[0].set(qn('w:w'), str(tot))
        for tr in e.findall(qn('w:tr')):
            tcs = tr.findall(qn('w:tc'))
            for c in tcs[1:]: tr.remove(c)
            w_ = tcs[0].find(qn('w:tcPr')).find(qn('w:tcW'))
            if w_ is not None: w_.set(qn('w:w'), str(tot)); w_.set(qn('w:type'), 'dxa')
            npr += 1
        keep.add(i); cur = None; continue
    if tag == 'tbl' and isinstance(cur, int) and typ in (3, 8) and cur not in figdone:
        dr = list(e.iter(qn('w:drawing')))
        if dr:
            # pull the paragraph holding the figure out as a centered paragraph
            p = dr[0]
            while p.tag != qn('w:p'): p = p.getparent()
            np_ = copy.deepcopy(p)
            pp = np_.find(qn('w:pPr'))
            if pp is None:
                pp = np_.makeelement(qn('w:pPr'), {}); np_.insert(0, pp)
            for k in pp.findall(qn('w:jc')): pp.remove(k)
            jc = pp.makeelement(qn('w:jc'), {qn('w:val'): 'center'}); pp.append(jc)
            # remove any non-drawing runs text
            for r in np_.findall(qn('w:r')):
                if r.find(qn('w:drawing')) is None: np_.remove(r)
            for m_ in np_.findall(qn('m:oMath')) + np_.findall(qn('m:oMathPara')): np_.remove(m_)
            body.replace(e, np_); B[i] = np_; keep.add(i); figdone.add(cur)
        continue
for i, e in enumerate(B):
    if i not in keep: body.remove(e)
# title
h = B[0]; ts = [x for x in h.iter(qn('w:t'))]
ts[-1].text = ts[-1].text + ' (শুধু প্রশ্ন)'
d.save(out)
print('questions', nq, 'practice rows', npr, 'figs', len(figdone)); print('no tag:', notag)
