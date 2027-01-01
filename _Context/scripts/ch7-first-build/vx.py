import sys, core
for m in sys.argv[1:]: __import__(m)
bad=0;n=0
for t in core.X:
    for (k,src,text,lines,chk) in core.X[t]:
        n+=1
        if chk is None: print('NOCHK',t,src); continue
        try: r=max(abs(chk()) for _ in range(5))
        except Exception as e: r=('ERR',e)
        if not (isinstance(r,float) or isinstance(r,int)) or r>1e-6: bad+=1; print('FAIL',t,src,text[:60],r)
print('checked',n,'bad',bad)
