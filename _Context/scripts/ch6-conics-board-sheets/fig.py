import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
plt.rcParams['mathtext.fontset']='stix'
f,a=plt.subplots(figsize=(3.6,1.75),dpi=300); t=np.linspace(0,2*np.pi,400)
a.plot(5*np.cos(t),4*np.sin(t),'k',lw=1.3)
for s in(-1,1):
    a.plot([3*s]*2,[-3.2,3.2],'k--',lw=.9); a.plot([25/3*s]*2,[-5,5],'k',lw=1); a.plot(3*s,0,'ko',ms=3); a.plot(5*s,0,'ko',ms=3)
    a.text(25/3*s-.2*s,-4.9,r"$x=%s\frac{25}{3}$"%('' if s>0 else '-'),ha='right' if s>0 else 'left',fontsize=7)
    a.text(3*s-.2*s,-.95,r"$S%s(%d,0)$"%('' if s>0 else "'",3*s),ha='right' if s>0 else 'left',fontsize=6.5)
    a.text(5*s+.15*s,.3,"$A%s(%d,0)$"%('' if s>0 else "'",5*s),ha='left' if s>0 else 'right',fontsize=6.5)
    a.text(.2,4.3*s-.15-(.3 if s<0 else 0),"$B%s(0,%d)$"%('' if s>0 else "'",4*s),fontsize=6.5)
for x,y in((11,0),(0,6)): a.annotate('',(x,y),(-x,-y),arrowprops=dict(arrowstyle='<->',lw=.7))
a.text(11,-.9,'$X$',fontsize=8); a.text(.3,5.6,'$Y$',fontsize=8); a.text(.15,-.95,'$O$',fontsize=7)
a.set_aspect('equal'); a.axis('off'); a.set_xlim(-11.6,11.9); a.set_ylim(-6.2,6.4); f.subplots_adjust(0,0,1,1); f.savefig('fig.png')
