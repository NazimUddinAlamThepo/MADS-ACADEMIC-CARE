import docx,sys
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=docx.Document(sys.argv[1]); n=0
for p in d.paragraphs:
    if 'উত্তরমালা' in p.text:
        pPr=p._p.get_or_add_pPr(); e=OxmlElement('w:pageBreakBefore'); pPr.find(qn('w:pStyle')).addnext(e); n+=1
assert n==1; d.save(sys.argv[1]); print('pb ok')
