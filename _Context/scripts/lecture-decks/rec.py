import json,sys,os,re
f=sys.argv[1]
ops=[]
for line in open(f,encoding='utf-8'):
    try: o=json.loads(line)
    except: continue
    m=o.get('message') or {}
    c=m.get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use':
            n=b['name'];i=b.get('input',{})
            fp=i.get('file_path','')
            if n in('Write','Edit') and '498521345491' in fp:
                ops.append((n,os.path.basename(fp),i))
            if n in ('Bash','PowerShell') and '498521345491' in i.get('command','') and ('replace(' in i.get('command','') or 'sed -i' in i.get('command','')):
                ops.append(('SH','',i))
files={}
log=[]
for n,b,i in ops:
    if n=='Write': files[b]=i['content']; log.append(('W',b))
    elif n=='Edit':
        if b not in files: log.append(('E-missing',b)); continue
        s=files[b]
        if i['old_string'] not in s: log.append(('E-fail',b)); continue
        files[b]=s.replace(i['old_string'],i['new_string']) if i.get('replace_all') else s.replace(i['old_string'],i['new_string'],1)
        log.append(('E',b))
    else: log.append(('SH',i['command'][:150].replace('\n',' ')))
os.makedirs('rec',exist_ok=True)
for b,s in files.items(): open('rec/'+b,'w',encoding='utf-8').write(s)
from collections import Counter
print(Counter((a,b) for a,b in log if a!='SH'))
for a,b in log:
    if a in('SH','E-fail','E-missing'): print(a,b)
