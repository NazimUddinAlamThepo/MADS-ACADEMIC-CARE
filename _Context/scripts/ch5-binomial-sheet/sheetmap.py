import re,difflib
TR=str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺−','01234567890123456789-+-')
def nz(s):
    s=re.sub(r'\$|\\text|\\frac|[{}\\]','',s).translate(TR)
    s=re.sub(r'\([A-Z]+\'?\d\d-\d\d\)|\[[^\]]*\]','',s)
    return re.sub(r'[\s,।.;:()\-?]','',s)
S={}
cur=None
for l in open('../msbw3.txt',encoding='utf-8'):
    m=re.match(r'T-(\d+) :',l)
    if m: cur=int(m.group(1));S[cur]=[];continue
    m=re.match(r'(\d+)\.(.*)',l)
    if m and cur: S[cur].append((int(m.group(1)),nz(m.group(2))))
def find(typ,text):
    if typ not in S: return None,0
    t=nz(text);best=max(S[typ],key=lambda q:difflib.SequenceMatcher(None,t,q[1]).ratio())
    return best[0],difflib.SequenceMatcher(None,t,best[1]).ratio()
import difflib as _d
def assign(D,start):
    """returns dict id(text)->sheet no, greedy unique by best ratio within each type"""
    typ=start-1;groups={}
    for b in D:
        if b[0]=='H': typ+=1;continue
        if b[0]=='X': groups.setdefault(typ,[]).append(b[1])
        elif b[0]=='P': groups.setdefault(typ,[]).extend(a for a,z in b[1])
    out={}
    for t,xs in groups.items():
        if t not in S: continue
        pairs=sorted(((_d.SequenceMatcher(None,nz(x),q[1]).ratio(),i,q[0]) for i,x in enumerate(xs) for q in S[t]),reverse=True)
        ui,uq=set(),set()
        for r,i,q in pairs:
            if i in ui or q in uq: continue
            ui.add(i);uq.add(q);out[(t,xs[i])]=(q,r)
    return out
