# question-only sheet: headings keep with the next question; questions do not chain (except before a figure)
import docx, sys
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d = docx.Document(sys.argv[1]); body = d.element.body
txt = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def setk(p, on):
    pPr = p.find(qn('w:pPr'))
    if pPr is None: pPr = OxmlElement('w:pPr'); p.insert(0, pPr)
    k = pPr.find(qn('w:keepNext'))
    if on and k is None:
        e = OxmlElement('w:keepNext'); st = pPr.find(qn('w:pStyle'))
        (st.addnext(e) if st is not None else pPr.insert(0, e))
    if not on and k is not None: pPr.remove(k)
els = list(body); nq = nh = 0
for i, e in enumerate(els):
    ps = [e] if e.tag == qn('w:p') else list(e.iter(qn('w:p')))
    t = txt(e).strip()
    if not t: continue
    if t.startswith('সমস্যা'):
        nxt = els[i + 1] if i + 1 < len(els) else None
        fig = nxt is not None and nxt.find('.//' + qn('w:drawing')) is not None and not txt(nxt).strip()
        for p in ps: setk(p, fig)
        nq += 1
    elif i > 1:
        for p in ps: setk(p, True)
        nh += 1
for t in body.iter(qn('w:t')):
    if t.text and 'Solve' in t.text: t.text = t.text.replace('Solve', 'Question')
d.save(sys.argv[1]); print('questions', nq, 'headings', nh)
