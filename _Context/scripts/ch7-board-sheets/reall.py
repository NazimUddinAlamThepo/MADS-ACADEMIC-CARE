import sys,copy,json
IN,OUT,MODE=sys.argv[1:4]
exec(open('addtop.py',encoding='utf8').read().split('d = docx.Document(SRC)')[0])
from groups import GR,ADDP
W=lambda t:qn('w:'+t); tt=lambda e:''.join(x.text or '' for x in e.iter(W('t'))); B='০১২৩৪৫৬৭৮৯'
b_=lambda n:''.join(B[int(c)] for c in str(n))
d=docx.Document(IN); body=d.element.body; M={}; oldH=set(); newH=[]
def fill(e):
    x=e.find(f"{W('pPr')}/{W('shd')}"); return x.get(W('fill')) if x is not None else None
case0=next(e for e in body if tt(e).startswith('Case-'))
def zw(x): x.append(etree.fromstring(f'<root {NS}>'+trun('\u200b')+'</root>')[0]); return x
for ty,G in GR.items():
    E=list(body); ix=lambda s:next(k for k,e in enumerate(E) if tt(e).strip().startswith(s))
    s=ix(f'টাইপ {b_(ty)} :'); z=ix('পরিশিষ্ট' if ty==14 else f'টাইপ {b_(ty+1)} :'); nxt=E[z]
    blk={};cur=None;started=False
    for e in E[s+1:z]:
        t=tt(e).strip(); m=re.match(r'সমস্যা [০-৯]+\.([০-৯]+) :',t)
        if m: cur=int(m[1].translate(str.maketrans(B,'0123456789'))); blk[cur]=[e]; started=True; body.remove(e); continue
        if fill(e)=='F2F2F2' and e.tag==W('p'): oldH.add(f'{ty}|{t}'); cur=None; started=True; body.remove(e); continue
        if t.startswith(('Case-','▸','কিছু ব্যতিক্রম')): cur=None; body.remove(e); continue
        if cur is not None: blk[cur].append(e); body.remove(e)
        elif started: print('dropped?',ty,repr(t)); 
    for (t_,o_),(q_,tag_,ls_) in ADDP.items():
        if t_!=ty: continue
        blk[o_]=[problem(f'{b_(ty)}.{b_(o_)}',q_,tag_)]
        if MODE=='full':
            for i_,l_ in enumerate(ls_):
                x=sol(([('b','প্রমাণ :  ')] if i_==0 else [])+L(*l_),last=i_==len(ls_)-1)
                if l_[0].startswith('$='): x.find(f"{W('pPr')}/{W('ind')}").set(W('left'),'480')
                blk[o_].append(zw(x))
    order=[n for g in G for n in g[1]]; assert sorted(order)==sorted(blk)==list(range(1,len(blk)+1)),(ty,len(blk),sorted(set(blk)^set(order)),len(order))
    for L_ in blk.values():      # drop trailing blank spacers
        while len(L_)>1 and L_[-1].tag==W('p') and not tt(L_[-1]).strip('\u200b ') and L_[-1].find('.//'+W('drawing')) is None and L_[-1].find('.//'+qn('m:t')) is None and L_[-2].tag!=W('tbl'): L_.pop()
    k=0
    for h_,ns,hint in G:
        nxt.addprevious(heading(h_)); newH.append(f'{ty}|{h_}')
        if MODE=='full': nxt.addprevious(zw(sol([('b','কৌশল :  ')]+L(*hint))))
        nxt.addprevious(copy.deepcopy(case0))
        for o in ns:
            k+=1; a,b=f'{b_(ty)}.{b_(o)}',f'{b_(ty)}.{b_(k)}'; M[a]=b
            t0=next(x for x in blk[o][0].iter(W('t')) if a in (x.text or '')); t0.text=t0.text.replace(a,b,1)
            for e in blk[o]: nxt.addprevious(e)
c=0
if MODE=='full':
    for tb in body.findall(W('tbl')):
        t0=tt(tb)
        if t0.startswith('প্রশ্নবোর্ড'):
            for t in tb.iter(W('t')):
                n=re.sub(r'(?<![০-৯0-9.])[০-৯]+\.[০-৯]+',lambda m:M.get(m[0],m[0]),t.text or ''); c+=n!=t.text; t.text=n
        elif 'উৎস' in t0[:20]:
            R_=tb.findall(W('tr'))[1:]; C=[r.findall(W('tc')) for r in R_]
            tri=[[copy.deepcopy(x) for x in r[:3]] for r in C]+[[copy.deepcopy(x) for x in r[3:]] for r in C]
            for q in tri:
                for t in q[0].iter(W('t')):
                    n=M.get((t.text or '').strip(),t.text); c+=n!=t.text; t.text=n
            def key(q):
                a=tt(q[0]).strip()
                if not a: return (99,0)
                if a[0]=='প': return (98,0)
                return tuple(int(v.translate(str.maketrans(B,'0123456789'))) for v in a.split('.'))
            tri.sort(key=key); n=len(C)
            for i,r in enumerate(C):
                for j,new in enumerate(tri[i]+tri[i+n]):
                    # keep target cell's own properties (shading / borders)
                    for ch in list(r[j]):
                        if ch.tag!=W('tcPr'): r[j].remove(ch)
                    for ch in list(new):
                        if ch.tag!=W('tcPr'): r[j].append(ch)
add=[M.pop(f'{b_(t)}.{b_(o)}') for t,o in ADDP]
json.dump(dict(M=M,add=add,new=[h for h in newH if h not in oldH]),open('chg.json','w',encoding='utf-8'),ensure_ascii=False)
print('ok',len(M),'renumbered',sum(a!=b for a,b in M.items()),'cells',c,'groups',len(newH),'new headings',sum(h not in oldH for h in newH)); d.save(OUT)
