import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.weight': 'bold', 'font.size': 15})
K = dict(fontsize=16, fontweight='bold')

def axes(ax, r=1.35):
    ax.annotate('', xy=(r, 0), xytext=(-r, 0), arrowprops=dict(arrowstyle='->', lw=2.2, color='k'))
    ax.annotate('', xy=(0, r), xytext=(0, -r), arrowprops=dict(arrowstyle='->', lw=2.2, color='k'))
    ax.text(r + .03, -.12, 'X', **K); ax.text(.05, r - .02, 'Y', **K)
    t = np.linspace(0, 2 * np.pi, 300); ax.plot(np.cos(t), np.sin(t), color='#888', lw=1.6, ls='--')
    ax.text(-.14, -.15, 'O', **K)
    ax.set_aspect('equal'); ax.axis('off')

# 1. negative angle
fig, ax = plt.subplots(figsize=(4.6, 4.6)); axes(ax)
a = np.radians(38); P = (np.cos(a), np.sin(a)); Q = (np.cos(a), -np.sin(a))
for p, c in ((P, '#1F3864'), (Q, '#C00000')):
    ax.plot([0, p[0]], [0, p[1]], color=c, lw=3); ax.plot([p[0], p[0]], [0, p[1]], color=c, lw=2, ls=':')
ax.plot(*P, 'o', color='#1F3864', ms=8); ax.plot(*Q, 'o', color='#C00000', ms=8)
ax.text(P[0] + .05, P[1] + .05, 'P(x, y)', color='#1F3864', **K)
ax.text(Q[0] + .05, Q[1] - .17, "P'(x, -y)", color='#C00000', **K)
ax.add_patch(Arc((0, 0), .55, .55, theta1=0, theta2=38, lw=2.2, color='#1F3864')); ax.text(.33, .1, 'θ', color='#1F3864', **K)
ax.add_patch(Arc((0, 0), .75, .75, theta1=-38, theta2=0, lw=2.2, color='#C00000')); ax.text(.42, -.2, '-θ', color='#C00000', **K)
ax.text(P[0] + .03, -.13, 'M', **K)
ax.set_xlim(-1.5, 1.75); ax.set_ylim(-1.5, 1.5)
fig.savefig('fig/neg.png', dpi=200, bbox_inches='tight'); plt.close(fig)

# 2. 90+theta
fig, ax = plt.subplots(figsize=(4.6, 4.6)); axes(ax)
a = np.radians(30); P = (np.cos(a), np.sin(a)); Q = (-np.sin(a), np.cos(a))
ax.plot([0, P[0]], [0, P[1]], color='#1F3864', lw=3); ax.plot([P[0], P[0]], [0, P[1]], color='#1F3864', lw=2, ls=':')
ax.plot([0, Q[0]], [0, Q[1]], color='#C00000', lw=3); ax.plot([Q[0], Q[0]], [0, Q[1]], color='#C00000', lw=2, ls=':')
ax.plot(*P, 'o', color='#1F3864', ms=8); ax.plot(*Q, 'o', color='#C00000', ms=8)
ax.text(P[0] + .04, P[1] + .05, 'P(x, y)', color='#1F3864', **K)
ax.text(Q[0] - .95, Q[1] + .06, 'Q(-y, x)', color='#C00000', **K)
ax.add_patch(Arc((0, 0), .5, .5, theta1=0, theta2=30, lw=2.2, color='#1F3864')); ax.text(.5, .05, 'θ', color='#1F3864', **K)
ax.add_patch(Arc((0, 0), .8, .8, theta1=0, theta2=120, lw=2.2, color='#C00000')); ax.text(.1, .45, '90°+θ', color='#C00000', fontsize=14, fontweight='bold')
ax.text(P[0] - .02, -.15, 'M', **K); ax.text(Q[0] - .05, -.15, 'N', **K)
ax.set_xlim(-1.5, 1.7); ax.set_ylim(-1.45, 1.5)
fig.savefig('fig/ninety.png', dpi=200, bbox_inches='tight'); plt.close(fig)

# 3. compound angle proof
fig, ax = plt.subplots(figsize=(5.4, 4.4))
A = np.radians(28); B = np.radians(30); L = 3.0
O = np.array([0, 0]); P = L * np.array([np.cos(A + B), np.sin(A + B)])
u = np.array([np.cos(A), np.sin(A)]); R = (P @ u) * u            # foot on OY
Q = np.array([P[0], 0]); S = np.array([R[0], 0]); T = np.array([P[0], R[1]])
ax.plot([0, 3.6], [0, 0], 'k', lw=2.4); ax.plot([0, 3.4 * np.cos(A)], [0, 3.4 * np.sin(A)], 'k', lw=2.4)
ax.plot([0, 3.35 * np.cos(A + B)], [0, 3.35 * np.sin(A + B)], 'k', lw=2.4)
for a_, b_, c in ((P, Q, '#1F3864'), (P, R, '#C00000'), (R, S, '#00703C'), (R, T, '#7F6000')):
    ax.plot([a_[0], b_[0]], [a_[1], b_[1]], color=c, lw=2.4)
for p, nm, d in ((O, 'O', (-.22, -.2)), (P, 'P', (-.3, .02)), (Q, 'Q', (-.05, -.3)), (R, 'R', (.1, -.05)),
                 (S, 'S', (-.05, -.3)), (T, 'T', (-.28, .02))):
    ax.text(p[0] + d[0], p[1] + d[1], nm, **K)
ax.text(3.65, -.08, 'X', **K); ax.text(3.45 * np.cos(A), 3.45 * np.sin(A), 'Y', **K); ax.text(3.4 * np.cos(A + B) - .05, 3.4 * np.sin(A + B), 'Z', **K)
ax.add_patch(Arc(O, 1.3, 1.3, theta1=0, theta2=np.degrees(A), lw=2, color='#C00000')); ax.text(.72, .14, 'A', color='#C00000', **K)
ax.add_patch(Arc(O, 1.9, 1.9, theta1=np.degrees(A), theta2=np.degrees(A + B), lw=2, color='#1F3864')); ax.text(.72, .78, 'B', color='#1F3864', **K)
ax.add_patch(Arc(P, .7, .7, theta1=270, theta2=270 + np.degrees(A), lw=2, color='#C00000')); ax.text(P[0] + .03, P[1] - .55, 'A', color='#C00000', fontsize=14, fontweight='bold')
def rt(c, d1, d2, s=.13):
    d1 = d1 / np.linalg.norm(d1) * s; d2 = d2 / np.linalg.norm(d2) * s
    ax.plot([c[0] + d1[0], c[0] + d1[0] + d2[0], c[0] + d2[0]], [c[1] + d1[1], c[1] + d1[1] + d2[1], c[1] + d2[1]], 'k', lw=1.4)
rt(Q, P - Q, -Q); rt(R, P - R, -R); rt(S, R - S, -S); rt(T, P - T, R - T)
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.4, 3.9); ax.set_ylim(-.45, 2.9)
fig.savefig('fig/comp.png', dpi=200, bbox_inches='tight'); plt.close(fig)
print('ok')
