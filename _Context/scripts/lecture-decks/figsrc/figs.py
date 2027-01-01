# Black & white graphs of the six trigonometric functions (print-ready)
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 11, 'mathtext.fontset': 'cm', 'font.family': 'serif'})
plt.rcParams.update({'figure.facecolor':'black','axes.facecolor':'black','savefig.facecolor':'black','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'white','legend.facecolor':'black','legend.edgecolor':'white','legend.labelcolor':'white','hatch.color':'#8a3a3a'})
P = np.pi
LAB = {-2: r'$-2\pi$', -1.5: r'$-\dfrac{3\pi}{2}$', -1: r'$-\pi$', -.5: r'$-\dfrac{\pi}{2}$', 0: r'$0$',
       .5: r'$\dfrac{\pi}{2}$', 1: r'$\pi$', 1.5: r'$\dfrac{3\pi}{2}$', 2: r'$2\pi$',
       .25: r'$\dfrac{\pi}{4}$', .75: r'$\dfrac{3\pi}{4}$', 1.25: r'$\dfrac{5\pi}{4}$', -.75: r'$-\dfrac{3\pi}{4}$'}

def ax_(lo, hi, ylo, yhi, w=8, h=3.2, ticks=None, yt=(-1, 1)):
    f, a = plt.subplots(figsize=(w, h), dpi=480)
    a.set_xlim(lo*P - .25, hi*P + .35); a.set_ylim(ylo, yhi)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.spines['left'].set_position('zero'); a.spines['bottom'].set_position('zero')
    a.spines['left'].set_color('white'); a.spines['bottom'].set_color('white')
    a.plot(1, 0, '>k', transform=a.get_yaxis_transform(), clip_on=False, ms=5)
    a.plot(0, 1, '^k', transform=a.get_xaxis_transform(), clip_on=False, ms=5)
    t = ticks if ticks is not None else [k/2 for k in range(int(lo*2), int(hi*2)+1) if k]
    a.set_xticks([k*P for k in t]); a.set_xticklabels([LAB[k] for k in t], fontsize=13)
    a.set_yticks(list(yt)); a.set_yticklabels([str(v) for v in yt], fontsize=13)
    a.grid(True, color='#333333', lw=.5, zorder=0); a.set_axisbelow(False); a.xaxis.zorder = a.yaxis.zorder = 5
    a.text(hi*P + .3, .12*(yhi-ylo)/4, r'$X$', fontsize=13)
    a.text(.12, yhi*.93, r'$Y$', fontsize=13)
    a.text(.08, -.03*(yhi-ylo), r'$O$', fontsize=13, ha='left', va='top')
    return f, a

def done(f, n):
    for a in f.axes:
        for l in a.get_xticklabels()+a.get_yticklabels(): l.set_bbox(dict(fc='black', ec='none', pad=1))
    f.tight_layout(); f.savefig('fig/%s.png' % n, facecolor='black'); plt.close(f)

def branches(a, fn, lo, hi, poles, **k):
    """plot fn on each open interval between poles"""
    pts = [lo*P] + [p for p in poles if lo*P < p < hi*P] + [hi*P]
    for u, v in zip(pts[:-1], pts[1:]):
        x = np.linspace(u + 1e-3, v - 1e-3, 600); y = fn(x)
        a.plot(x, np.clip(y, -9, 9), **k)

def asym(a, xs, ylo, yhi):
    for x in xs: a.plot([x, x], [ylo, yhi], color='#ff5c96', ls='--', lw=.9)

# 1  sin x
f, a = ax_(-2, 2, -1.5, 1.6)
x = np.linspace(-2*P, 2*P, 800); a.plot(x, np.sin(x), color='#5c9dff', lw=2)
for xx, yy in [(.5, 1), (-1.5, 1), (1.5, -1), (-.5, -1)]: a.plot(xx*P, yy, 'wo', ms=4)
a.text(.5*P, 1.15, r'$(\dfrac{\pi}{2},1)$', ha='center', fontsize=13)
a.text(1.5*P, -1.38, r'$(\dfrac{3\pi}{2},-1)$', ha='center', fontsize=13)
a.text(4.6, 1.15, r'$y=\sin x$', fontsize=14)
done(f, 'sin')

# 2  cos x
f, a = ax_(-2, 2, -1.5, 1.6)
a.plot(x, np.cos(x), color='#5c9dff', lw=2)
for xx, yy in [(0, 1), (2, 1), (-2, 1), (1, -1), (-1, -1)]: a.plot(xx*P, yy, 'wo', ms=4)
a.text(.15, 1.12, r'$(0,1)$', fontsize=13)
a.text(P, -1.38, r'$(\pi,-1)$', ha='center', fontsize=13)
a.text(4.4, 1.15, r'$y=\cos x$', fontsize=14)
done(f, 'cos')

# 3  tan x  (general)
f, a = ax_(-2, 2, -4, 4.2, yt=(-1, 1))
pol = [(k+.5)*P for k in range(-3, 3)]
branches(a, np.tan, -2, 2, pol, color='#5c9dff', lw=2); asym(a, [p for p in pol if abs(p) < 2*P], -4, 4)
a.plot(.25*P, 1, 'wo', ms=4); a.text(.25*P + .1, .7, r'$(\dfrac{\pi}{4},1)$', fontsize=13)
a.text(4.9, 3.3, r'$y=\tan x$', fontsize=14)
done(f, 'tan')

# 4  cot x
f, a = ax_(-2, 2, -4, 4.2, yt=(-1, 1))
pol = [k*P for k in range(-2, 3)]
branches(a, lambda t: 1/np.tan(t), -2, 2, pol, color='#5c9dff', lw=2); asym(a, [p for p in pol if p], -4, 4)
a.plot(.25*P, 1, 'wo', ms=4); a.text(.25*P + .1, 1.2, r'$(\dfrac{\pi}{4},1)$', fontsize=13)
a.text(4.0, 3.3, r'$y=\cot x$', fontsize=14)
done(f, 'cot')

# 5  sec x  (with cos x dotted, gap band hatched)
def recip(name, g, poles, lab, labx):
    f, a = ax_(-2, 2, -4, 4.2, yt=(-1, 1))
    a.fill_between([-2*P - .25, 2*P + .35], -1, 1, facecolor='none', edgecolor='#8a3a3a', hatch='///', lw=0, zorder=0)
    a.plot(x, g(x), color='#ff8c42', ls=':', lw=1.2)
    branches(a, lambda t: 1/g(t), -2, 2, poles, color='#5c9dff', lw=2)
    asym(a, [p for p in poles if -2*P < p < 2*P], -4, 4)
    a.text(labx, 3.3, lab, fontsize=14)
    done(f, name)
recip('sec', np.cos, [(k+.5)*P for k in range(-3, 3)], r'$y=\sec x$', 2.2)
recip('cosec', np.sin, [k*P for k in range(-2, 3)], r'$y=\mathrm{cosec}\, x$', 4.2)

# 6  sin x and cos x together
f, a = ax_(-1, 2, -1.5, 2.0, w=5.8, h=2.35, ticks=[-1, -.75, -.5, .25, .5, 1, 1.25, 1.5, 2])
x2 = np.linspace(-P, 2*P, 600)
a.plot(x2, np.sin(x2), color='#5c9dff', lw=2, label=r'$y=\sin x$')
a.plot(x2, np.cos(x2), color='#ff8c42', ls='--', lw=1.8, label=r'$y=\cos x$')
for xx in (.25, 1.25, -.75):
    yy = np.sin(xx*P); a.plot(xx*P, yy, 'wo', ms=5); a.plot([xx*P, xx*P], [0, yy], 'w:', lw=.8)
a.legend(loc='upper center', ncol=2, fontsize=13, frameon=True, edgecolor='white')
done(f, 'sincos')

# 7  y = sin x, 2 sin x, sin 2x on [0, 2pi]
f, a = ax_(0, 2, -2.4, 3.2, ticks=[.25, .5, .75, 1, 1.5, 2], yt=(-2, -1, 1, 2))
x3 = np.linspace(0, 2*P, 600)
a.plot(x3, 2*np.sin(x3), color='#5c9dff', lw=2, label=r'$y=2\sin x$')
a.plot(x3, np.sin(x3), color='#42d67f', lw=1.7, label=r'$y=\sin x$')
a.plot(x3, np.sin(2*x3), color='#ff8c42', ls='--', lw=1.8, label=r'$y=\sin 2x$')
a.legend(loc='upper center', ncol=3, fontsize=13, frameon=True, edgecolor='white')
done(f, 'amp')

# 8  board: tan x on [-3pi/2, 3pi/2]
f, a = ax_(-1.5, 1.5, -4, 4.2, w=6, h=4.2, ticks=[-1.5, -1, -.5, .5, 1, 1.5], yt=(-1, 1))
pol = [-1.5*P, -.5*P, .5*P, 1.5*P]
branches(a, np.tan, -1.5, 1.5, pol, color='#5c9dff', lw=2); asym(a, pol, -4, 4)
for xx in (-1, 0, 1): a.plot(xx*P, 0, 'wo', ms=4)
done(f, 'tanb')

# 9  y = cos 2x on [0, pi]
f, a = ax_(0, 1, -1.5, 1.6, w=6, h=3.4, ticks=[.25, .5, .75, 1])
x4 = np.linspace(0, P, 400); a.plot(x4, np.cos(2*x4), color='#5c9dff', lw=2)
for xx, yy in [(0, 1), (.25, 0), (.5, -1), (.75, 0), (1, 1)]: a.plot(xx*P, yy, 'wo', ms=4)
a.text(2.3, 1.15, r'$y=\cos 2x$', fontsize=14)
done(f, 'cos2x')
print('ok')

# 10  lead / lag : sin x, sin(x+pi/4), sin(x-pi/4)
LAB.update({1.75: r'$\dfrac{7\pi}{4}$', 2.25: r'$\dfrac{9\pi}{4}$', -.25: r'$-\dfrac{\pi}{4}$'})
f, a = ax_(-.25, 2.25, -1.5, 2.0, ticks=[-.25, .25, .5, .75, 1, 1.5, 2])
x5 = np.linspace(-.25*P, 2.25*P, 700)
a.plot(x5, np.sin(x5 + P/4), color='#ff8c42', ls='--', lw=1.8, label=r'$y=\sin(x+\frac{\pi}{4})$  (leading)')
a.plot(x5, np.sin(x5), color='#5c9dff', lw=2, label=r'$y=\sin x$')
a.plot(x5, np.sin(x5 - P/4), color='#42d67f', lw=1.8, label=r'$y=\sin(x-\frac{\pi}{4})$  (lagging)')
for xx in (.25, .5, .75): a.plot(xx*P, 1, 'wo', ms=5); a.plot([xx*P, xx*P], [0, 1], 'w:', lw=.8)
for xx in (-.25, 0, .25): a.plot(xx*P, 0, 'ks', ms=4)
a.legend(loc='upper center', ncol=3, fontsize=11, frameon=True, edgecolor='white')
done(f, 'lead')

# 11  vertical shift : sin x, sin x + 2, sin x - 2
f, a = ax_(0, 2, -3.6, 4.4, ticks=[.5, 1, 1.5, 2], yt=(-3, -2, -1, 1, 2, 3))
x6 = np.linspace(0, 2*P, 500)
a.plot(x6, np.sin(x6) + 2, color='#ff8c42', ls='--', lw=1.8, label=r'$y=\sin x+2$')
a.plot(x6, np.sin(x6), color='#5c9dff', lw=2, label=r'$y=\sin x$')
a.plot(x6, np.sin(x6) - 2, color='#42d67f', lw=1.8, label=r'$y=\sin x-2$')
for yy in (2, -2): a.plot([0, 2*P], [yy, yy], color='#8a8a8a', ls=':', lw=1)
a.legend(loc='upper center', ncol=3, fontsize=11, frameon=True, edgecolor='white')
done(f, 'vshift')

# 12  y = 3 sin(2x - pi/3) + 1
LAB.update({1/6: r'$\dfrac{\pi}{6}$', 5/12: r'$\dfrac{5\pi}{12}$', 2/3: r'$\dfrac{2\pi}{3}$', 11/12: r'$\dfrac{11\pi}{12}$', 7/6: r'$\dfrac{7\pi}{6}$'})
f, a = ax_(0, 1.25, -2.6, 5.0, w=7, h=3.6, ticks=[1/6, 5/12, 2/3, 11/12, 7/6], yt=(-2, 1, 4))
x7 = np.linspace(0, 1.25*P, 500)
a.plot(x7, 3*np.sin(2*x7 - P/3) + 1, color='#5c9dff', lw=2)
a.plot([0, 1.25*P], [1, 1], color='#9a9a9a', ls='--', lw=1)
for xx, yy in [(1/6, 1), (5/12, 4), (2/3, 1), (11/12, -2), (7/6, 1)]: a.plot(xx*P, yy, 'wo', ms=4)
a.text(3.3, 4.2, r'$y=3\sin(2x-\frac{\pi}{3})+1$', fontsize=13)
a.text(3.2, 1.25, r'$y=1$', fontsize=12, color='#b5b5b5')
done(f, 'combo')
print('ok2')

# 13  y = 5 sin^1991(2x - pi/4) + 2  (true shape: spikes) vs b = 1 sketch
LAB.update({1/8: r'$\dfrac{\pi}{8}$', 3/8: r'$\dfrac{3\pi}{8}$', 5/8: r'$\dfrac{5\pi}{8}$', 7/8: r'$\dfrac{7\pi}{8}$', 9/8: r'$\dfrac{9\pi}{8}$', 13/8: r'$\dfrac{13\pi}{8}$', 17/8: r'$\dfrac{17\pi}{8}$'})
f, a = ax_(0, 2.25, -4.2, 9.2, w=8, h=3.6, ticks=[1/8, 3/8, 5/8, 7/8, 9/8, 13/8, 17/8], yt=(-3, 2, 7))
x8 = np.linspace(0, 2.25*P, 200001)
a.plot(x8, 5*np.sin(2*x8 - P/4) + 2, color='#ff8c42', ls='--', lw=1.3, label=r'$y=5\sin(2x-\frac{\pi}{4})+2$  ($b=1$)')
a.plot(x8, 5*np.sin(2*x8 - P/4)**1991 + 2, color='#5c9dff', lw=1.8, label=r'$y=5\sin^{1991}(2x-\frac{\pi}{4})+2$')
a.plot([0, 2.25*P], [2, 2], color='#6a6a6a', ls=':', lw=1)
for xx, yy in [(1/8, 2), (3/8, 7), (7/8, -3), (9/8, 2)]: a.plot(xx*P, yy, 'wo', ms=4)
a.legend(loc='upper center', ncol=2, fontsize=11, frameon=True, edgecolor='white')
done(f, 'spike')
print('ok3')

# 14  even powers sin^2 ... sin^10 ; 15 odd powers sin, sin^3, sin^5, sin^7
STY = [dict(color='#5c9dff', ls='-', lw=2.2), dict(color='#ff8c42', ls='--', lw=2.0), dict(color='#42d67f', ls='-.', lw=2.0),
       dict(color='#ff5c96', ls=':', lw=2.4), dict(color='#ac8cff', ls='-', lw=1.8)]
x9 = np.linspace(-.5*P, 2.5*P, 3000)
f, a = ax_(-.5, 2.5, -.3, 1.3, w=8, h=3.6, ticks=[-.5, .5, 1, 1.5, 2], yt=(.5, 1))
LAB[2.5] = r'$\dfrac{5\pi}{2}$'
for n, s in zip((2, 4, 6, 8, 10), STY): a.plot(x9, np.sin(x9)**n, label=r'$y=\sin^{%d}x$' % n, **s)
for xx in (-.5, .5, 1.5): a.plot(xx*P, 1, 'wo', ms=4)
for xx in (0, 1, 2): a.plot(xx*P, 0, 'wo', ms=4)
a.legend(ncol=5, fontsize=11, frameon=True, edgecolor='white', loc='lower center', bbox_to_anchor=(.5, 1.0))
done(f, 'color_sineven')

f, a = ax_(-.5, 2.5, -1.35, 1.45, w=8, h=3.8, ticks=[-.5, .5, 1, 1.5, 2])
for n, s in zip((1, 3, 5, 7), STY): a.plot(x9, np.sin(x9)**n, label=(r'$y=\sin x$' if n == 1 else r'$y=\sin^{%d}x$' % n), **s)
for xx in (.5,): a.plot(xx*P, 1, 'wo', ms=4)
for xx in (-.5, 1.5): a.plot(xx*P, -1, 'wo', ms=4)
for xx in (0, 1, 2): a.plot(xx*P, 0, 'wo', ms=4)
a.legend(ncol=4, fontsize=11, frameon=True, edgecolor='white', loc='lower center', bbox_to_anchor=(.5, 1.0))
done(f, 'color_sinodd')
print('ok4')

# 16  cos^n x : even and odd powers (colour)
f, a = ax_(-.5, 2.5, -.3, 1.3, w=8, h=3.6, ticks=[-.5, .5, 1, 1.5, 2], yt=(.5, 1))
for n, s in zip((2, 4, 6, 8, 10), STY): a.plot(x9, np.cos(x9)**n, label=r'$y=\cos^{%d}x$' % n, **s)
for xx in (0, 1, 2): a.plot(xx*P, 1, 'wo', ms=4)
for xx in (-.5, .5, 1.5): a.plot(xx*P, 0, 'wo', ms=4)
a.legend(ncol=5, fontsize=11, frameon=True, edgecolor='white', loc='lower center', bbox_to_anchor=(.5, 1.0))
a.set_yticklabels([''] * 2)
for v in [1]: a.text(.12, v + .05*(1 if v > 0 else -1), str(v), fontsize=13, ha='left', va='bottom' if v > 0 else 'top', bbox=dict(fc='black', ec='none', pad=1), zorder=6)
done(f, 'color_coseven')

f, a = ax_(-.5, 2.5, -1.35, 1.45, w=8, h=3.8, ticks=[-.5, .5, 1, 1.5, 2])
for n, s in zip((1, 3, 5, 7), STY): a.plot(x9, np.cos(x9)**n, label=(r'$y=\cos x$' if n == 1 else r'$y=\cos^{%d}x$' % n), **s)
for xx in (0, 2): a.plot(xx*P, 1, 'wo', ms=4)
a.plot(P, -1, 'wo', ms=4)
for xx in (-.5, .5, 1.5): a.plot(xx*P, 0, 'wo', ms=4)
a.legend(ncol=4, fontsize=11, frameon=True, edgecolor='white', loc='lower center', bbox_to_anchor=(.5, 1.0))
a.set_yticklabels([''] * 2)
for v in [-1, 1]: a.text(.12, v + .05*(1 if v > 0 else -1), str(v), fontsize=13, ha='left', va='bottom' if v > 0 else 'top', bbox=dict(fc='black', ec='none', pad=1), zorder=6)
done(f, 'color_cosodd')
print('ok5')

# 17  y = cos x, 2 cos x, 3 cos x on [0, 2pi]
f, a = ax_(0, 2, -3.5, 4.6, ticks=[.5, 1, 1.5, 2], yt=(-3, -2, -1, 1, 2, 3))
a.plot(x3, 3*np.cos(x3), color='#5c9dff', lw=2, label=r'$y=3\cos x$')
a.plot(x3, 2*np.cos(x3), color='#ff8c42', ls='--', lw=1.8, label=r'$y=2\cos x$')
a.plot(x3, np.cos(x3), color='#42d67f', lw=1.7, label=r'$y=\cos x$')
for xx, yy in [(0, 3), (1, -3), (2, 3), (.5, 0), (1.5, 0)]: a.plot(xx*P, yy, 'wo', ms=4)
a.legend(loc='upper center', ncol=3, fontsize=13, frameon=True, edgecolor='white')
done(f, 'ampcos')
print('ok6')

# 18  y = 3 sin x + 4 cos x = 5 sin(x + alpha)
LAB.update({1/4: r'$\dfrac{\pi}{4}$'})
f, a = ax_(0, 2, -5.8, 7.2, w=8, h=3.9, ticks=[.5, 1, 1.5, 2], yt=(-5, -4, -3, 3, 4, 5))
xs = np.linspace(0, 2*P, 800); al = np.arctan2(4, 3)
a.plot(xs, 3*np.sin(xs), color='#ff8c42', ls='--', lw=1.6, label=r'$y=3\sin x$')
a.plot(xs, 4*np.cos(xs), color='#42d67f', ls='-.', lw=1.6, label=r'$y=4\cos x$')
a.plot(xs, 3*np.sin(xs) + 4*np.cos(xs), color='#5c9dff', lw=2.4, label=r'$y=3\sin x+4\cos x$')
for yy in (5, -5): a.plot([0, 2*P], [yy, yy], color='#6a6a6a', ls=':', lw=1)
xm = P/2 - al; a.plot(xm, 5, 'wo', ms=4); a.plot(xm + P, -5, 'wo', ms=4); a.plot(0, 4, 'wo', ms=4)
for z in (P - al, 2*P - al): a.plot(z, 0, 'wo', ms=4)
a.text(xm + .12, 5.25, r'$(36.87^\circ,\ 5)$', fontsize=12)
a.text(xm + P + .12, -5.6, r'$(216.87^\circ,\ -5)$', fontsize=12)
a.legend(loc='upper center', ncol=3, fontsize=12, frameon=True, edgecolor='white')
done(f, 'sum34')
print('ok7')

# 19  stick picture: blue height = orange height + green height
f, a = ax_(0, 2, -6.2, 7.4, w=8, h=4.4, ticks=[.5, 1, 1.5, 2], yt=(-5, -4, -3, 3, 4, 5))
a.plot(xs, 3*np.sin(xs), color='#ff8c42', ls='--', lw=1, alpha=.45)
a.plot(xs, 4*np.cos(xs), color='#42d67f', ls='-.', lw=1, alpha=.45)
a.plot(xs, 3*np.sin(xs) + 4*np.cos(xs), color='#5c9dff', lw=1.6, alpha=.55)
pts = [0, P/2 - al, P/2, 3*P/4, P, 3*P/2 - al, 3*P/2, 7*P/4, 2*P]
for i, xx in enumerate(pts):
    s3, c4 = 3*np.sin(xx), 4*np.cos(xx); d = .07
    a.plot([xx - d, xx - d], [0, s3], color='#ff8c42', lw=3.2, solid_capstyle='butt', label=None)
    a.plot([xx - d, xx + d], [s3, s3], color='#b5b5b5', lw=.8, ls=':')
    a.plot([xx + d, xx + d], [s3, s3 + c4], color='#42d67f', lw=3.2, solid_capstyle='butt', label='$4\\cos x$' if i == 0 else None)
    a.plot(xx + d, s3 + c4, 'o', color='#5c9dff', ms=6, mec='black', mew=.8, zorder=7, label='$3\\sin x+4\\cos x$' if i == 0 else None)
a.text(P/2 - al + .15, 5.35, r'$1.8+3.2=5$', fontsize=12, color='#5c9dff')
a.text(3*P/2 - al + .15, -5.9, r'$-1.8-3.2=-5$', fontsize=12, color='#5c9dff')
h = [matplotlib.lines.Line2D([], [], color='#ff8c42', lw=3.2), matplotlib.lines.Line2D([], [], color='#42d67f', lw=3.2),
     matplotlib.lines.Line2D([], [], color='#5c9dff', marker='o', lw=1.6)]
a.legend(h, [r'$3\sin x$', r'$+\ 4\cos x$', r'$=\ 3\sin x+4\cos x$'], loc='upper center', ncol=3, fontsize=13, frameon=True, edgecolor='white')
done(f, 'sum34stick')
print('ok8')
