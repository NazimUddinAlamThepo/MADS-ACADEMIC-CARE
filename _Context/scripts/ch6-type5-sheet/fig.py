import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Polygon,Arc
plt.rcParams['mathtext.fontset']='stix'
f,a=plt.subplots(figsize=(2.5,1.75)); a.set_aspect('equal'); a.axis('off')
a.add_patch(Polygon([(0,0),(4,0),(4,2.6)],fc='#DEEBF7',ec='#1F3864',lw=1.8))
a.plot([3.72,3.72,4],[0,.28,.28],color='#1F3864',lw=1.1)
a.add_patch(Arc((0,0),1.7,1.7,theta1=0,theta2=33,color='#C00000',lw=1.5))
a.text(1.08,.3,r'$\theta$',color='#C00000',fontsize=14,va='center',ha='center')
a.text(4.2,1.3,'$p$',fontsize=15,va='center'); a.text(2,-.2,'$b$',fontsize=15,ha='center',va='top'); a.text(1.75,1.5,'$h$',fontsize=15,ha='center')
a.set_xlim(-.2,4.7); a.set_ylim(-.75,2.8); f.savefig('tri.png',dpi=300,bbox_inches='tight',pad_inches=.02)
