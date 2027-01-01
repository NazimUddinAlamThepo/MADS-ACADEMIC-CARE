# evaluate every '=' chain of the Type 1 solutions numerically
import re,math
src=open('t1.py',encoding='utf8').read(); ns={'cond':lambda *p:['শর্ত:  ',*p]}
a=src.index('SOL={'); b=src.index('order=['); exec(src[a:b],ns); SOL=ns['SOL']
q=math.pi
ANG={1:0,2:0,3:0,5:0,4:.3,16:0,6:0,11:-math.asin(5/13),7:q+math.atan(.75),8:math.atan(5/12),9:q+math.atan(5/12),10:q+math.atan(4/3),13:q-math.asin(5/13),12:q-math.asin(.6),14:0,15:0}
def grp(s,i):
  d=0
  for j in range(i,len(s)):
    d+=(s[j]=='{')-(s[j]=='}')
    if d==0: return s[i+1:j],j+1
def py(s):
  o='';i=0
  while i<len(s):
    if s[i]=='\\':
      k=s[i+1];x,i=grp(s,i+2)
      if k in 'fu':
        y,i=grp(s,i)
        if k=='f': o+=f'(({py(x)})/({py(y)}))'
        elif x in('sin','cos','tan'): o+=x+'2 '
        else: o+=f'(({py(x)})**({py(y)}))'
      elif k=='s': o+=f'(({py(x)})**.5)'
      else: o+=f'({py(x)})'
    else: o+=s[i]; i+=1
  return o
TOK=re.compile(r'\s*(\d+|cosec|sin2 |cos2 |tan2 |sin|cos|tan|cot|sec|\*\*|\.5|[A-Za-z]|θ|π|[-+/*·×÷°()])')
def ev(s,env):
  t=[];i=0;s=py(s).strip()
  while i<len(s):
    m=TOK.match(s,i)
    if not m: raise ValueError(s[i:])
    t.append(m.group(1)); i=m.end()
  p=[0]
  pk=lambda:t[p[0]] if p[0]<len(t) else None
  def nx(): p[0]+=1; return t[p[0]-1]
  def prim():
    x=nx()
    if x=='(': v=add(); assert nx()==')'
    elif x in F: 
      v=F[x](fac())  # function takes a product of plain factors, e.g. sin{1/2}(A+C)
      return v
    elif x=='π': v=q
    elif x[0].isdigit() or x=='.5': v=float(x)
    elif x=='-': return -prim()
    else: v=env[x]
    while pk()=='°': nx(); v*=q/180
    while pk()=='**': nx(); v=v**prim()
    return v
  def fac():
    v=prim()
    while pk() and (pk()=='(' or pk() in env): v*=prim()
    return v
  def mul():
    v=fac()
    while pk() in('/','*','·','×','÷') or (pk() and (pk()=='(' or pk() in F or pk() in env)):
      if pk() in '/÷': nx(); v/=fac()
      elif pk() in '*·×': nx(); v*=fac()
      else: v*=fac()
    return v
  def add():
    v=-mul() if pk()=='-' and nx() else mul()
    while pk() in('+','-'): v=v+mul() if nx()=='+' else v-mul()
    return v
  v=add(); assert p[0]==len(t),(s,t[p[0]:]); return v
c=lambda f:(lambda x:1/f(x)); F=dict(sin=math.sin,cos=math.cos,tan=math.tan,cosec=c(math.sin),sec=c(math.cos),cot=c(math.tan),**{'sin2 ':lambda x:math.sin(x)**2,'cos2 ':lambda x:math.cos(x)**2,'tan2 ':lambda x:math.tan(x)**2})
n=bad=0;skip=[]
for k,lines in SOL.items():
  env={'θ':ANG[k],'A':1.1,'B':.7,'C':1.9,'D':2*q-3.7,'a':2.,'b':3.}
  if k==6: env['θ']=math.atan(1.5)
  if k==5: env['a']=math.tan(q/12)
  if k==14: env['a']=3.
  if k==15: env['m']=2.
  prev=None
  for ln in lines:
    ln=[ln] if isinstance(ln,str) else ln
    if k==15 and any('বিজোড় হলে মান' in x for x in ln): env['m']=1.
    if k==15 and any('ধরি' in x for x in ln): env['m']=2.; env['n']=5.; 
    for s in ln:
      if not s.startswith('$'): continue
      for part in s[1:].lstrip('⇒∴').split('⇒'):
        vs=part.split('=')
        for j,v in enumerate(vs):
          if v=='': continue
          if '<' in v or '±' in v or v in('n','2m','2m+1') or 'n' in re.sub('sin|tan','',v): skip.append((k,part)); continue
          try: x=ev(v,env)
          except Exception as e: skip.append((k,v,repr(e))); continue
          if j>0 and prev is not None and part.count('=') and s not in('$θ',):
            n+=1
            if abs(x-prev)>1e-9 and not(vs[0]=='' and len(vs)==2 and v.isdigit() and ln[0].strip().endswith(('লম্ব','ভূমি'))): bad+=1; print('MISMATCH',k,ln,x,prev)
          prev=x
print('equalities checked',n,'bad',bad); print('not evaluated',skip)
