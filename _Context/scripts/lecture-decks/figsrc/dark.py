import re,sys
M=[("'#1f5fd1'","'#5c9dff'"),("'#e8590c'","'#ff8c42'"),("'#2b9348'","'#42d67f'"),("'#c2255c'","'#ff5c96'"),("'#6741d9'","'#ac8cff'"),
   ("'#d0d0d0'","'#333333'"),("'#dddddd'","'#2e2e2e'"),("'#b0b0b0'","'#6a6a6a'"),("'#555555'","'#b5b5b5'"),("'#9a9a9a'","'#8a8a8a'"),
   ("'#808080'","'#9a9a9a'"),("'#f3a0a0'","'#8a3a3a'"),("'white'","'@W@'"),("'black'","'white'"),("'@W@'","'black'"),("c='k'","c='w'")]
DARK="plt.rcParams.update({'figure.facecolor':'black','axes.facecolor':'black','savefig.facecolor':'black','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'white','legend.facecolor':'black','legend.edgecolor':'white','legend.labelcolor':'white','hatch.color':'#8a3a3a'})\n"
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    for a,b in M: s=s.replace(a,b)
    s=re.sub(r"(plt\.rcParams\.update\(\{'font\.size'[^\n]*\n)", lambda m:m.group(1)+DARK, s, count=1)
    s=re.sub(r"'k(-|--|:|o)'", lambda m:"'w"+m.group(1)+"'", s)
    open(f,'w',encoding='utf-8').write(s)
