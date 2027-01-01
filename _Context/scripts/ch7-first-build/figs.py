import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Polygon
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.weight': 'bold', 'font.size': 15})
K = dict(fontsize=17, fontweight='bold')
BL = '#1F3864'; RD = '#C00000'


def save(fig, name):
    fig.savefig('fig/%s.png' % name, dpi=200, bbox_inches='tight'); plt.close(fig)


def ang(ax, c, r, t1, t2, txt, tr, ta, col=RD):
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=t1, theta2=t2, lw=2, color=col))
    a = np.radians(ta); ax.text(c[0] + tr * np.cos(a), c[1] + tr * np.sin(a), txt, color=col, ha='center', va='center', **K)


# Q16: O, A north of O (12 km), B with OB = 9 km, angle N'BO = 45 deg
fig, ax = plt.subplots(figsize=(4.6, 5.6))
O = np.array([0, 0]); A = np.array([0, 12])
d = np.radians(180 + 45)            # direction from B to O : 45 deg west of north reversed
# BO makes 45 deg with BN' (north) => O lies 45 deg to the north-west of B
B = O - 9 * np.array([-np.sin(np.radians(45)), np.cos(np.radians(45))])
ax.plot(*zip(O, A), color='k', lw=2.5); ax.annotate('', xy=(0, 15), xytext=(0, 12), arrowprops=dict(arrowstyle='->', lw=2.2))
ax.text(-.3, 15.2, 'N', **K)
ax.plot(*zip(O, B), color='k', lw=2.5); ax.plot(*zip(A, B), color=BL, lw=2.5, ls='--')
ax.annotate('', xy=(B[0], B[1] + 4), xytext=B, arrowprops=dict(arrowstyle='->', lw=2.2)); ax.text(B[0] + .2, B[1] + 4, "N'", **K)
ang(ax, B, 1.6, 90, 135, '45°', 2.6, 100)
ang(ax, O, 1.3, -45, 90, '135°', 2.0, 20, BL)
for P, t, dx, dy in ((O, 'O', -1.0, -.4), (A, 'A', -1.1, 0), (B, 'B', .3, -.9)):
    ax.plot(*P, 'ko', ms=6); ax.text(P[0] + dx, P[1] + dy, t, **K)
ax.text(-3.4, 6, '12 km', **K); ax.text(B[0] / 2 - 3.2, B[1] / 2 - 1.0, '9 km', **K)
ax.text(3.3, 4.5, '?', color=BL, **K)
ax.set_aspect('equal'); ax.axis('off'); save(fig, 'q16')

# Q32: B at origin, BC = 4, BA = 3, angle B = pi/15
fig, ax = plt.subplots(figsize=(5.6, 2.6))
b = np.radians(12); B = np.array([0, 0]); C = np.array([4, 0]); A = 3 * np.array([np.cos(b), np.sin(b)])
ax.add_patch(Polygon([B, C, A], fill=False, lw=2.5, color='k'))
ang(ax, B, 1.1, 0, 12, 'π/15', 1.6, 6)
ax.text(-.25, -.2, 'B', **K); ax.text(4.05, -.2, 'C', **K); ax.text(A[0] - .1, A[1] + .12, 'A', **K)
ax.set_xlim(-.4, 4.4); ax.set_ylim(-.45, .95); ax.text(1.4, .45, '3', color=BL, **K); ax.text(2.0, -.3, '4', color=BL, **K); ax.text(3.75, .35, 'b', color=BL, **K)
ax.set_aspect('equal'); ax.axis('off'); save(fig, 'q32')

# Q48: C at origin, A to the right, angle C = 120, BC = 2, A = theta = 20, B = 40
fig, ax = plt.subplots(figsize=(6.4, 2.9))
C = np.array([0, 0]); B = 2 * np.array([np.cos(np.radians(120)), np.sin(np.radians(120))])
b = 2 * np.sin(np.radians(40)) / np.sin(np.radians(20)); A = np.array([b, 0])
ax.plot([C[0], A[0] + 1.6], [0, 0], color='k', lw=2.5)
ax.plot(*zip(C, B), color='k', lw=2.5); ax.plot(*zip(B, A), color='k', lw=2.5)
R = A + 1.9 * np.array([np.cos(np.radians(80)), np.sin(np.radians(80))]); ax.plot(*zip(A, R), color='k', lw=2.5)
ang(ax, C, .45, 0, 120, '120°', .75, 60)
ang(ax, A, .9, 160, 180, 'θ', 1.3, 170)
ang(ax, A, .5, 80, 160, 'α', .8, 120, BL)
ang(ax, A, .6, 0, 80, '80°', .95, 40)
ang(ax, B, .45, -60, -20, '2θ', .8, -40)
ax.text(-.45, -.25, 'C', **K); ax.text(A[0] - .05, -.35, 'A', **K); ax.text(B[0] - .35, B[1] + .05, 'B', **K)
ax.text(-.85, .75, '2', color=BL, **K); ax.text(b / 2, -.35, 'b', color=BL, **K); ax.text(b / 2 - .3, 1.05, 'c', color=BL, **K)
ax.set_aspect('equal'); ax.axis('off'); save(fig, 'q48')

# Q54: circle centre C radius 4, chord AB = 4*sqrt2, shaded segment
fig, ax = plt.subplots(figsize=(3.8, 3.8))
ax.add_patch(Circle((0, 0), 4, fill=False, lw=2.2))
A = 4 * np.array([np.cos(np.radians(-45)), np.sin(np.radians(-45))]); Bp = 4 * np.array([np.cos(np.radians(45)), np.sin(np.radians(45))])
t = np.radians(np.linspace(-45, 45, 100)); seg = np.c_[4 * np.cos(t), 4 * np.sin(t)]
ax.add_patch(Polygon(seg, closed=True, facecolor='none', edgecolor='k', hatch='///', lw=0))
ax.plot(*zip((0, 0), A), color='k', lw=2.2); ax.plot(*zip((0, 0), Bp), color='k', lw=2.2); ax.plot(*zip(A, Bp), color='k', lw=2.2)
ax.plot(0, 0, 'ko', ms=5)
ax.text(-.75, -.15, 'C', **K); ax.text(A[0] + .1, A[1] - .5, 'A', **K); ax.text(Bp[0] + .1, Bp[1] + .15, 'B', **K)
ax.text(1.0, 1.75, '4', color=BL, **K); ax.text(1.0, -2.1, '4', color=BL, **K); ax.text(1.75, -.15, '4√2', color=BL, fontsize=14, fontweight='bold')
ax.set_aspect('equal'); ax.axis('off'); save(fig, 'q54')

# Q40: graph of y = tan x
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for k in range(-2, 2):
    x = np.linspace(k * np.pi - np.pi / 2 + .08, k * np.pi + np.pi / 2 - .08, 200) + np.pi
    x = x - np.pi
    ax.plot(x, np.tan(x), color=BL, lw=2.4)
for a in (-3 * np.pi / 2, -np.pi / 2, np.pi / 2, 3 * np.pi / 2):
    ax.axvline(a, color=RD, ls='--', lw=1.5)
ax.axhline(0, color='k', lw=1.5); ax.axvline(0, color='k', lw=1.5)
ax.set_xticks([-3 * np.pi / 2, -np.pi, -np.pi / 2, 0, np.pi / 2, np.pi, 3 * np.pi / 2])
ax.set_xticklabels(['-3π/2', '-π', '-π/2', 'O', 'π/2', 'π', '3π/2'], fontsize=12)
ax.set_yticks([-4, -2, 2, 4]); ax.tick_params(labelsize=12)
ax.set_xlim(-5.2, 5.2); ax.set_ylim(-5, 5)
ax.text(5.0, .2, 'X', **K); ax.text(.15, 4.6, 'Y', **K); ax.text(.9, 3.0, 'y = tan x', color=BL, fontsize=14, fontweight='bold')
for s in ax.spines.values(): s.set_visible(False)
save(fig, 'tanx')
print('ok')
