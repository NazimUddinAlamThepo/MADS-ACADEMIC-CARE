import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle, Arc
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.weight': 'bold'})
def lab(ax,p,s,dx,dy,c='k',fs=15): ax.text(p[0]+dx,p[1]+dy,s,fontsize=fs,color=c,ha='center',va='center')
# sine rule
fig,ax=plt.subplots(figsize=(4.4,4.4)); R=1
O=np.array([0,0]); ang={'A':105,'B':215,'C':330}
P={k:np.array([np.cos(np.radians(v)),np.sin(np.radians(v))]) for k,v in ang.items()}
Pp=-P['B']
ax.add_patch(Circle(O,R,fill=False,lw=2,color='#1f5fd1'))
t=[P['A'],P['B'],P['C'],P['A']]; ax.plot([p[0] for p in t],[p[1] for p in t],'k',lw=2.2)
ax.plot([P['B'][0],Pp[0]],[P['B'][1],Pp[1]],color='#c2255c',lw=2,ls='--')
ax.plot([P['C'][0],Pp[0]],[P['C'][1],Pp[1]],color='#2b9348',lw=2)
ax.plot(*O,'ko',ms=4)
for k,(dx,dy) in {'A':(0,.12),'B':(-.12,-.06),'C':(.12,-.06)}.items(): lab(ax,P[k],k,dx,dy)
lab(ax,Pp,'P',.1,.08,'#c2255c'); lab(ax,O,'O',-.1,.05)
ax.text(-.02,-.8,'a',fontsize=15,color='#444'); ax.text(.55,.55,'2R',fontsize=13,color='#c2255c')
ax.set_xlim(-1.25,1.25); ax.set_ylim(-1.25,1.25); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig/sinerule.png',dpi=200,bbox_inches='tight'); plt.close(fig)
# cosine rule
fig,ax=plt.subplots(figsize=(4.8,3.4))
B=np.array([0,0]); C=np.array([5,0]); A=np.array([1.8,3]); Dp=np.array([1.8,0])
ax.plot([B[0],C[0],A[0],B[0]],[B[1],C[1],A[1],B[1]],'k',lw=2.2)
ax.plot([A[0],Dp[0]],[A[1],Dp[1]],color='#c2255c',lw=2,ls='--')
ax.plot([1.8,2.05,2.05],[.25,.25,0],'k',lw=1.2)
lab(ax,A,'A',0,.25); lab(ax,B,'B',-.25,-.1); lab(ax,C,'C',.25,-.1); lab(ax,Dp,'D',0,-.3,'#c2255c')
ax.text(.6,1.7,'c',fontsize=15,color='#1f5fd1'); ax.text(3.6,1.7,'b',fontsize=15,color='#1f5fd1'); ax.text(3.4,-.35,'a',fontsize=15,color='#1f5fd1')
ax.text(1.95,1.3,'h',fontsize=14,color='#c2255c')
ax.add_patch(Arc(B,1.1,1.1,theta1=0,theta2=59,color='#2b9348',lw=1.8)); ax.text(.68,.22,'B',fontsize=11,color='#2b9348')
ax.set_xlim(-.6,5.6); ax.set_ylim(-.6,3.5); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig/cosrule.png',dpi=200,bbox_inches='tight'); plt.close(fig)
# rectangle with incircles
fig,ax=plt.subplots(figsize=(5.2,2.6))
ax.plot([0,12,12,0,0],[0,0,5,5,0],'k',lw=2.2); ax.plot([0,12],[0,5],'k',lw=1.8)
ax.add_patch(Circle((10,2),2,fill=False,color='#1f5fd1',lw=2)); ax.add_patch(Circle((2,3),2,fill=False,color='#2b9348',lw=2))
ax.plot([2,10],[3,2],color='#c2255c',lw=2,ls='--'); ax.plot([10,2],[2,3],'o',color='#c2255c',ms=5)
ax.text(8.6,1.0,'(10, 2)',fontsize=10,color='#1f5fd1'); ax.text(.8,3.3,'(2, 3)',fontsize=10,color='#2b9348')
ax.text(6,-.7,'12',fontsize=12,ha='center'); ax.text(12.4,2.5,'5',fontsize=12); lab(ax,(0,0),'O',-.5,-.4,fs=12)
ax.set_xlim(-1,13.2); ax.set_ylim(-1.1,5.6); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig/rect.png',dpi=200,bbox_inches='tight'); plt.close(fig)
