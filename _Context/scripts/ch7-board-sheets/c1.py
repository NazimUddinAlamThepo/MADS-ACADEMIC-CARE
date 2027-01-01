import docx,re,pymupdf
from docx.oxml.ns import qn
M='{http://schemas.openxmlformats.org/officeDocument/2006/math}t'
tx=lambda p:''.join((x.text or '') for x in p.iter() if x.tag in (qn('w:t'),M))
def rd(f):
  b=docx.Document(f).element.body; L=[tx(p) for p in b.iter(qn('w:p'))]
  s=[i for i,t in enumerate(L) if t.strip().startswith('টাইপ ১ :')][0]; e=[i for i,t in enumerate(L) if t.strip().startswith('টাইপ ২ :')][0]
  P={};c=None
  for t in L[s:e]:
    m=re.match(r'\s*(১\.[০-৯]+)\s+(.*)',t)
    if m: c=m.group(1); P[c]=[m.group(2)]
    elif c and not t.strip().startswith('কৌশল') : P[c].append(t)
  return L[:s],P,L[e:]
o,n,q0,q=rd('k9.docx'),rd('m9.docx'),rd('r6.docx'),rd('s6.docx')
print('before same',o[0]==n[0],q0[0]==q[0],'| counts',len(n[1]),len(q[1]))
k=lambda s:re.sub(r'\s+','',s)
print('statements same in both sheets',all(k(n[1][i][0])==k(q[1][i][0]) for i in n[1]), list(n[1])==list(q[1]))
st={v[0]:i for i,v in o[1].items()}
print('map',' '.join(f'{st[v[0]]}→{i}' for i,v in n[1].items()))
H=('কোণের যোগফল','tan ও cot','যোজন-বিয়োজন (','বিস্তার করে ভাগ','দুই সমীকরণ','গুণফলে নিয়ে')
cl=lambda v:[t for t in v if t.strip() and not t.startswith(H)]

print('after diffs',[(a,b) for a,b in zip(o[2],n[2]) if a!=b],len(o[2])==len(n[2]),q0[2]==q[2])
