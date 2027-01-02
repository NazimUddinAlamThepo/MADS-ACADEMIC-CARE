import pymupdf,sys
d=pymupdf.open(sys.argv[1]); tot=0
for i,p in enumerate(d):
  W=p.rect.width; mid=W/2
  # find separator line x
  seps=[dr['rect'] for dr in p.get_drawings() if abs(dr['rect'].x0-dr['rect'].x1)<1.5 and dr['rect'].height>200]
  sx=seps[0].x0 if seps else None
  if sx is None: continue
  bad=[]
  for b in p.get_text('dict')['blocks']:
    for l in b.get('lines',[]):
      for s in l['spans']:
        x0,y0,x1,y1=s['bbox']
        if x0<sx-5 and x1>sx+1 and s['text'].strip(): bad.append((round(y0),s['text'][:30]))
        if x1>W-18 and s['text'].strip(): bad.append((round(y0),'R:'+s['text'][:30]))
  if bad: print(i+1,bad[:4]); tot+=len(bad)
print('total',tot)
