import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.weight': 'bold'})
fig, ax = plt.subplots(figsize=(4.6, 4.6))
r = 1.35
ax.annotate('', xy=(r, 0), xytext=(-r, 0), arrowprops=dict(arrowstyle='->', lw=2.2, color='k'))
ax.annotate('', xy=(0, r), xytext=(0, -r), arrowprops=dict(arrowstyle='->', lw=2.2, color='k'))
ax.text(r + .03, -.13, 'X', fontsize=16); ax.text(.05, r - .02, 'Y', fontsize=16); ax.text(-.15, -.16, 'O', fontsize=16)
Q = [(.62, .62, 'S', 'II', 'sin, cosec', '#2b9348', -1), (.62, .62, 'A', 'I', 'All', '#1f5fd1', 1)]
cells = [(-.65, .65, 'S', '2nd  (90°–180°)', 'sin, cosec  +', '#2b9348'),
         (.65, .65, 'A', '1st  (0°–90°)', 'All  +', '#1f5fd1'),
         (-.65, -.65, 'T', '3rd  (180°–270°)', 'tan, cot  +', '#e8590c'),
         (.65, -.65, 'C', '4th  (270°–360°)', 'cos, sec  +', '#c2255c')]
for x, y, L, q, txt, c in cells:
    ax.add_patch(FancyBboxPatch((x - .5, y - .45), 1.0, .9, boxstyle='round,pad=0.02,rounding_size=0.08', fc=c, alpha=.12, ec=c, lw=1.5))
    ax.text(x, y + .12, L, ha='center', va='center', fontsize=34, color=c)
    ax.text(x, y - .2, txt, ha='center', va='center', fontsize=12, color=c)
    ax.text(x, y + .37, q, ha='center', va='center', fontsize=9, color='#444')
ax.set_xlim(-1.45, 1.5); ax.set_ylim(-1.45, 1.45); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('fig/astc.png', dpi=200, bbox_inches='tight'); plt.close(fig)
