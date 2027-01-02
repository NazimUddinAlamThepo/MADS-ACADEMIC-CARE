# "draw without limit first, then cut the limit": step panels + general graph + limit band
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11,'mathtext.fontset':'cm','font.family':'serif'})
B,O,G,R='#1f5fd1','#e8590c','#2b9348','#c2255c'
s=lambda x:np.sin(np.radians(x)); c=lambda x:np.cos(np.radians(x)); A1=float(np.degrees(2*np.arctan(3/7)))
DEG=lambda v:r'$%s^\circ$'%(('%.1f'%v).rstrip('0').rstrip('.'))
def axes(a,lo,hi,yl,tk,yt,gx,gy,fs=10):
    a.set_xlim(lo-.02*(hi-lo),hi+.05*(hi-lo)); a.set_ylim(*yl)
    for q in('top','right'): a.spines[q].set_visible(False)
    a.spines['left'].set_position('zero'); a.spines['bottom'].set_position('zero')
    a.plot(1,0,'>k',transform=a.get_yaxis_transform(),clip_on=False,ms=4.5); a.plot(0,1,'^k',transform=a.get_xaxis_transform(),clip_on=False,ms=4.5)
    a.set_xticks(tk); a.set_xticklabels(['' if t==0 else DEG(t) for t in tk],fontsize=fs); a.set_yticks(yt); a.set_yticklabels(['%g'%v for v in yt],fontsize=fs)
    a.tick_params(length=3)
    for l in a.get_xticklabels()+a.get_yticklabels(): l.set_bbox(dict(fc='white',ec='none',pad=.6,alpha=.85))
    if gx:   # small squares of the graph paper
        for v in np.arange(lo,hi+1e-6,gx): a.axvline(v,color='#dce9dc',lw=.45,zorder=0)
        for v in np.arange(np.ceil(yl[0]/gy)*gy,yl[1],gy): a.axhline(v,color='#dce9dc',lw=.45,zorder=0)
    a.grid(True,color='#bcd3bc',lw=.6,zorder=0)
    a.text(1.005,0,r'$X$',transform=a.get_yaxis_transform(),fontsize=11,va='bottom'); a.text(0,1.01,r' $Y$',transform=a.get_xaxis_transform(),fontsize=11)
E=dict(
 q14=dict(f=(s,c),n=(r'$y=\sin x$',r'$y=\cos x$'),T=360,tk=range(0,361,45),yl=(-1.45,1.5),yt=(-1,1),g=(15,.1),p=([0,90,180,270,360],[0,90,180,270,360]),base=[45,225],gl=(-360,720,90),lim=(0,90)),
 q15=dict(f=(lambda x:s(2*x),s),n=(r'$y=\sin 2x$',r'$y=\sin x$'),T=360,tk=range(0,361,45),yl=(-1.45,1.5),yt=(-1,1),g=(15,.1),p=(list(range(0,361,45)),[0,90,180,270,360]),base=[0,60,180,300],gl=(-360,720,90),lim=(0,360)),
 q16=dict(f=(lambda x:5*s(x)+2*c(x),lambda x:5+0*np.asarray(x,float)),n=(r'$y=5\sin x+2\cos x$',r'$y=5$'),T=360,tk=range(0,361,45),yl=(-6.9,7.9),yt=(-5,-2,2,5),g=(15,.5),p=([0,A1,68.2,90,158.2,180,248.2,270,338.2,360],[0,360]),base=[A1,90],gl=(-360,720,90),lim=(0,270)),
 q17=dict(f=(lambda x:c(2*x),lambda x:s(2*x)),n=(r'$y=\cos 2x$',r'$y=\sin 2x$'),T=180,tk=np.arange(0,181,22.5),yl=(-1.45,1.5),yt=(-1,1),g=(7.5,.1),p=([0,45,90,135,180],[0,45,90,135,180]),base=[22.5,112.5],gl=(-180,360,45),lim=(0,180)))
def inter(q,lo,hi):
    o=sorted({round(b+q['T']*n,4) for b in q['base'] for n in range(-6,7)}); return [x for x in o if lo-1e-6<=x<=hi+1e-6]
if __name__=='__main__':
    for k,q in E.items():
        f1,f2=q['f']; T=q['T']
        # brute-force check that base holds every solution in one period
        x=np.linspace(-.37,T-.37,200001); h=f1(x)-f2(x); z=x[:-1][np.sign(h[:-1])*np.sign(h[1:])<0]
        assert len(z)==len(q['base']) and all(min(abs(z-b))<.01 for b in q['base']),(k,z)
        for st in(1,2,3,4):
            f,a=plt.subplots(figsize=(4.5,2.25),dpi=220); axes(a,0,T,q['yl'],q['tk'],q['yt'],*q['g'],fs=8); x=np.linspace(0,T,700)
            def pts(i,col): px=np.array(q['p'][i],float); a.plot(px,q['f'][i](px),'o',color=col,ms=5,zorder=6)
            lab=lambda i,col:a.text(.6,1.02,q['n'][i],transform=a.transAxes,color=col,fontsize=11)
            if st==1: pts(0,B); lab(0,B)
            if st==2: a.plot(x,f1(x),color=B,lw=2); pts(0,B); lab(0,B)
            if st==3: a.plot(x,f2(x),color=O,lw=2); pts(1,O); lab(1,O)
            if st==4:
                a.plot(x,f1(x),color=B,lw=1.9); a.plot(x,f2(x),color=O,lw=1.9)
                for v in inter(q,0,T): a.plot([v,v],[0,f1(v)],'--',color=R,lw=1.1); a.plot(v,f1(v),'o',color=R,ms=5.5,zorder=7)
                a.text(.3,1.02,q['n'][0],transform=a.transAxes,color=B,fontsize=10.5); a.text(.78,1.02,q['n'][1],transform=a.transAxes,color=O,fontsize=10.5)
            f.tight_layout(pad=.4); f.savefig(f'fig/{k}_s{st}.png',facecolor='white'); plt.close(f)
        for band in(0,1):
            lo,hi,tt=q['gl']; f,a=plt.subplots(figsize=(9.6,2.75),dpi=200); axes(a,lo,hi,q['yl'],np.arange(lo,hi+1,tt),q['yt'],None,None,9)
            x=np.linspace(lo,hi,2400); l0,l1=q['lim']
            if band:
                a.axvspan(l0,l1,color='#ffe8a3',alpha=.75,zorder=0)
                for v in(l0,l1): a.axvline(v,color=G,lw=1.5,zorder=2)
                m=(x>=l0)&(x<=l1)
                for fn,col in((f1,B),(f2,O)): a.plot(x,fn(x),color=col,lw=1.1,alpha=.3); a.plot(x[m],fn(x[m]),color=col,lw=2.3)
            else:
                a.axvspan(0,T,color='#e7effb',zorder=0); a.plot(x,f1(x),color=B,lw=1.8); a.plot(x,f2(x),color=O,lw=1.8)
            for v in inter(q,lo,hi):
                y=float(f1(v)); inb=l0<=v<=l1
                if band and not inb: a.plot(v,y,'o',color='#bbbbbb',ms=4,zorder=5); continue
                a.plot(v,y,'o',color=R,ms=5,zorder=7); up=y>.3 or abs(y)<=.3
                dx,ha=0,'center'
                if k=='q16': dx,ha=((-3,'right') if abs((v-90)%360)>1 else (5,'left'))
                off=(dx,8) if y>1e-6 else (0,-15) if y<-1e-6 else (8,8)
                a.annotate(DEG(v),(v,y),xytext=off,textcoords='offset points',ha=ha,fontsize=9,color=R,zorder=8,bbox=dict(fc='white',ec='none',pad=.3,alpha=.8))
            a.text(.05,1.0,q['n'][0],transform=a.transAxes,color=B,fontsize=12); a.text(.55,1.0,q['n'][1],transform=a.transAxes,color=O,fontsize=12)
            f.tight_layout(pad=.4); f.savefig(f'fig/{k}_{"lim" if band else "gen"}.png',facecolor='white'); plt.close(f)
    # final cut graph for q14
    q=E['q14']; f,a=plt.subplots(figsize=(6.6,2.9),dpi=200); axes(a,0,90,(-.12,1.3),[15,30,45,60,75,90],(.5,1),3,.05)
    x=np.linspace(0,90,300); a.plot(x,s(x),color=B,lw=2.1); a.plot(x,c(x),color=O,lw=2.1); a.plot([45,45],[0,s(45)],'--',color=R,lw=1.2); a.plot(45,s(45),'o',color=R,ms=6)
    a.annotate(r'$(45^\circ,\ 0.71)$',(45,s(45)),xytext=(0,12),textcoords='offset points',ha='center',color=R,fontsize=12); a.text(74,1.06,r'$y=\sin x$',color=B,fontsize=13); a.text(4,1.06,r'$y=\cos x$',color=O,fontsize=13)
    f.tight_layout(pad=.4); f.savefig('fig/q14_cut.png',facecolor='white'); plt.close(f)
    # q17 drawn directly
    f,a=plt.subplots(figsize=(9.6,3.1),dpi=200); axes(a,-180,360,(-5.2,6),np.arange(-180,361,45),(-4,-2,2,4),None,None,9)
    a.axvspan(0,180,color='#ffe8a3',alpha=.75,zorder=0)
    x=np.linspace(-180,360,7001)
    with np.errstate(all='ignore'):
        y1=c(x)/s(x); y2=2+s(x)/c(x)
    y1[abs(y1)>7]=np.nan; y2[abs(y2)>9]=np.nan; a.plot(x,y1,color=B,lw=1.9); a.plot(x,y2,color=O,lw=1.9)
    for v in range(-180,361,90): a.axvline(v,color='#999999',ls=':',lw=1)
    for v in(-157.5,-67.5,22.5,112.5,202.5,292.5):
        y=float(c(v)/s(v)); assert abs(y-2-s(v)/c(v))<1e-9; a.plot(v,y,'o',color=R if 0<v<180 else '#aaaaaa',ms=5,zorder=7)
        if 0<v<180: a.annotate(r'$(%s^\circ,\ %.2f)$'%(v,y),(v,y),xytext=(8,-3 if y>0 else -14),textcoords='offset points',color=R,fontsize=10,zorder=8,bbox=dict(fc='white',ec='none',pad=.3,alpha=.8))
    a.text(.25,1.0,r'$y=\cot x$',transform=a.transAxes,color=B,fontsize=12); a.text(.6,1.0,r'$y=2+\tan x$',transform=a.transAxes,color=O,fontsize=12)
    f.tight_layout(pad=.4); f.savefig('fig/q17_dir.png',facecolor='white'); plt.close(f); print('figs ok')
