import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.weight': 'bold'})
A=np.array([1.6,3.2]);B=np.array([0,0]);C=np.array([5,0])
a=np.linalg.norm(B-C);b=np.linalg.norm(A-C);c=np.linalg.norm(A-B)
I=(a*A+b*B+c*C)/(a+b+c); s=(a+b+c)/2
area=abs(np.cross(B-A,C-A))/2; r=area/s
fig,ax=plt.subplots(figsize=(4.8,3.4))
ax.plot([A[0],B[0],C[0],A[0]],[A[1],B[1],C[1],A[1]],'k',lw=2.2)
ax.add_patch(Circle(I,r,fill=False,color='#1f5fd1',lw=2))
for P in (A,B,C): ax.plot([I[0],P[0]],[I[1],P[1]],color='#2b9348',lw=1.4,ls='--')
def foot(P,Q):
    d=Q-P; t=np.dot(I-P,d)/np.dot(d,d); return P+t*d
for P,Q in ((B,C),(C,A),(A,B)):
    F=foot(P,Q); ax.plot([I[0],F[0]],[I[1],F[1]],color='#c2255c',lw=1.8)
ax.plot(*I,'ko',ms=4); ax.text(I[0]+.08,I[1]+.1,'I',fontsize=14)
ax.text(I[0]+.06,I[1]-r/2,'r',fontsize=13,color='#c2255c')
for P,s_,dx,dy in ((A,'A',0,.22),(B,'B',-.22,-.1),(C,'C',.22,-.1)): ax.text(P[0]+dx,P[1]+dy,s_,fontsize=15,ha='center',va='center')
ax.text(2.5,-.35,'a',fontsize=14,color='#1f5fd1'); ax.text(3.5,1.8,'b',fontsize=14,color='#1f5fd1'); ax.text(.55,1.75,'c',fontsize=14,color='#1f5fd1')
ax.set_xlim(-.5,5.5); ax.set_ylim(-.6,3.6); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig/incircle.png',dpi=200,bbox_inches='tight'); plt.close(fig)
