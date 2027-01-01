import sys,copy
IN,OUT,MODE=sys.argv[1:4]
exec(open('addtop.py',encoding='utf8').read().split('d = docx.Document(SRC)')[0])
W=lambda t:qn('w:'+t)
tt=lambda e:''.join(x.text or '' for x in e.iter(W('t')))
B='০১২৩৪৫৬৭৮৯'; bn=lambda n:'৫.'+''.join(B[int(c)] for c in str(n))
G=[('কোণের যোগফল দেওয়া থাকলে', [1, 2, 3, 4], ['আগে কোণের যোগফল বের করো, দরকারে সূত্র:  ', '$tan(A+B)=\\f{tanA+tanB}{1-tanA tanB}']), ('tan ও cot এর সম্পর্ক দেওয়া থাকলে', [8, 5, 6, 7, 17, 9], ['আগে ', '$tanα tanβ', ' এর মান বা সম্পর্ক বের করে সূত্রে বসাও']), ('বিস্তার করে ভাগ (একই কোণ θ বা x আলাদা করা)', [13, 14, 15], ['$sin(A±B), cos(A±B)', ' বিস্তার করে একই পদ এক পাশে নাও, তারপর ভাগ করো']), ('যোজন-বিয়োজন (অনুপাত দেওয়া থাকলে)', [10, 12, 16, 11, 18], ['$\\f{x}{y}=\\f{m}{n}⇒\\f{x-y}{x+y}=\\f{m-n}{m+n}', '  অথবা  ', '$\\f{x+y}{x-y}=\\f{m+n}{m-n}']), ('গুণফলে নিয়ে একই পদ কাটা', [26, 27, 28, 34], ['একই অনুপাত এক পাশে এনে গুণফলে নাও, তারপর উভয়পক্ষের একই পদ কাটো']), ('দুই সমীকরণ ভাগ করে tan বের করা', [19, 20, 21, 32, 31, 25], ['যোগফলকে গুণফলে নিয়ে (i) ও (ii) ভাগ করলে ', '$tan\\f{x+y}{2}', ' পাওয়া যায়']), ('দুই সমীকরণ বর্গ করে যোগ করা', [22, 23, 24, 30, 29, 33], ['$\\u{sin}{2}θ+\\u{cos}{2}θ=1', ' এবং ', '$cosα cosβ+sinα sinβ=cos(α-β)', ' ব্যবহার করো'])]
order=[n for g in G for n in g[1]]; assert sorted(order)==list(range(1,35))
new={o:i+1 for i,o in enumerate(order)}; old2new={bn(o):bn(n) for o,n in new.items()}
d=docx.Document(IN); body=d.element.body; E=list(body)
s=[k for k,e in enumerate(E) if tt(e).strip().startswith('টাইপ ৫ :')][0]; z=[k for k,e in enumerate(E) if tt(e).strip().startswith('টাইপ ৬ :')][0]
def fill(e):
    x=e.find(f"{W('pPr')}/{W('shd')}"); return x.get(W('fill')) if x is not None else None
blk={}; cur=None; case=None; first=None; tail=[]
for e in E[s+1:z]:
    if e.tag!=W('p'): cur=None; continue
    m=re.match(r'সমস্যা (৫\.\S+) :',tt(e))
    if m: cur=blk.setdefault([o for o in range(1,35) if bn(o)==m.group(1)][0],[]); cur.append(e); continue
    if fill(e)=='F2F2F2': cur=None; body.remove(e); continue
    if tt(e).startswith('Case-'): cur=None; case=case if case is not None else e; body.remove(e); continue
    if cur is not None:
        ind=e.find(f"{W('pPr')}/{W('ind')}")
        if ind is not None and ind.get(W('left')) in('120','480'): cur.append(e)
        else: print('kept in place:',repr(tt(e)))
assert len(blk)==34 and case is not None
for b in blk.values():
    for e in b: body.remove(e)
nxt=E[z]
for h_,ns,hint in G:
    nxt.addprevious(heading(h_))
    if MODE=='full':
        x=sol([('b','কৌশল :  ')]+L(*hint)); nxt.addprevious(x)
    nxt.addprevious(copy.deepcopy(case))
    for o in ns:
        r=blk[o][0]
        t0=next(x for x in r.iter(W('t')) if bn(o) in x.text); t0.text=t0.text.replace(bn(o)+' ',bn(new[o])+' ')
        for e in blk[o]: nxt.addprevious(e)
c=0
if MODE=='full':
    for tb in body.findall(W('tbl')):
        if not('উৎস' in tt(tb)[:20] or tt(tb).startswith('প্রশ্নবোর্ড')): continue
        for t in tb.iter(W('t')):
            n=re.sub(r'(?<![০-৯0-9.])৫\.[০-৯]+',lambda m:old2new[m.group(0)],t.text or '')
            if n!=t.text or re.search(r'(?<![০-৯.])৫\.[০-৯]',t.text or ''): c+=1; t.text=n
seq=[re.match(r'সমস্যা (\S+) :',tt(p)).group(1) for p in body if p.tag==W('p') and tt(p).startswith('সমস্যা ৫.')]
assert seq==[bn(i) for i in range(1,35)]
print('ok; table cells mapped',c); d.save(OUT)
