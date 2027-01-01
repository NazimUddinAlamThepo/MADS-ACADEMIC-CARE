import docx, sys
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d = docx.Document(sys.argv[1]); n = 0
def keep(p):
    pPr = p.find(qn('w:pPr'))
    if pPr is None: pPr = OxmlElement('w:pPr'); p.insert(0, pPr)
    if pPr.find(qn('w:keepNext')) is None:
        e = OxmlElement('w:keepNext'); st = pPr.find(qn('w:pStyle'))
        (st.addnext(e) if st is not None else pPr.insert(0, e))
for p in d.paragraphs:
    if p.text.strip().startswith('টাইপ '):
        keep(p._p); nx = p._p.getnext()
        while nx is not None:
            txt = ''.join(x.text or '' for x in nx.iter(qn('w:t')))
            if txt.startswith('সমস্যা'): n += 1; break
            for pp in ([nx] if nx.tag == qn('w:p') else list(nx.iter(qn('w:p')))): keep(pp)
            nx = nx.getnext()
for p in d.paragraphs:
    if p.text.strip().startswith('প্রশ্নসূচি'):
        pPr = p._p.get_or_add_pPr(); e = OxmlElement('w:pageBreakBefore'); pPr.find(qn('w:pStyle')).addnext(e); n += 100
print('kept', n); d.save(sys.argv[1])
