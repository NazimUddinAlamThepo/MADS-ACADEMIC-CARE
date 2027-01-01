import re,sys
p=sys.argv[1];s=open(p,encoding='utf-8').read();n=0;out=[]
for line in s.split('\n'):
    r=line.rstrip()
    if re.search(r"\]\]'(\]\)|,)$",r) and not re.search(r"\]\]\$'(\]\)|,)$",r):
        r=re.sub(r"\]\]'(\]\)|,)$", r"]]$'\1", r); n+=1
    out.append(r)
s='\n'.join(out);open(p,'w',encoding='utf-8').write(s);print('fixed',n)
for m in re.finditer(r"r'([^']*)'",s):
    if m.group(1).count('$')%2: print('ODD',m.group(1)[:90])
