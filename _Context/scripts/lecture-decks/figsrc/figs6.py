# Ch6 T-07 graph problems (colour)
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 11, 'mathtext.fontset': 'cm', 'font.family': 'serif'})
plt.rcParams.update({'figure.facecolor':'black','axes.facecolor':'black','savefig.facecolor':'black','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'white','legend.facecolor':'black','legend.edgecolor':'white','legend.labelcolor':'white','hatch.color':'#8a3a3a'})
P = np.pi; D = P/180
B, O, G, R, V = '#5c9dff', '#ff8c42', '#42d67f', '#ff5c96', '#ac8cff'

def ax2(lo, hi, ylo, yhi, ticks, yt, w=8, h=3.2, a=None):
    f = None
    if a is None: f, a = plt.subplots(figsize=(w, h), dpi=480)
    a.set_xlim(lo - .02*(hi-lo), hi + .06*(hi-lo)); a.set_ylim(ylo, yhi)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.spines['left'].set_position('zero'); a.spines['bottom'].set_position('zero')
    a.plot(1, 0, '>k', transform=a.get_yaxis_transform(), clip_on=False, ms=5)
    a.plot(0, 1, '^k', transform=a.get_xaxis_transform(), clip_on=False, ms=5)
    a.set_xticks([t for t, _ in ticks]); a.set_xticklabels([l for _, l in ticks], fontsize=12)
    a.set_yticks(list(yt)); a.set_yticklabels([('%g' % v) for v in yt], fontsize=12)
    a.grid(True, color='#333333', lw=.5, zorder=0)
    a.text(hi + .04*(hi-lo), .04*(yhi-ylo), r'$X$', fontsize=13)
    a.text(.012*(hi-lo), yhi*.92, r'$Y$', fontsize=13)
    return f, a

def done(f, n):
    for a in f.axes:
        for l in a.get_xticklabels()+a.get_yticklabels(): l.set_bbox(dict(fc='black', ec='none', pad=1))
    f.tight_layout(); f.savefig('fig/%s.png' % n, facecolor='black'); plt.close(f)

def pl(k): # pi label
    from fractions import Fraction as F
    q = F(k).limit_denominator(24)
    if q == 0: return r'$0$'
    s = '-' if q < 0 else ''; q = abs(q)
    num = '' if q.numerator == 1 else str(q.numerator)
    return r'$%s\pi$' % (s + num) if q.denominator == 1 else r'$%s\dfrac{%s\pi}{%d}$' % (s, num, q.denominator)
PT = lambda ks: [(k*P, pl(k)) for k in ks]
DT = lambda ds: [(d*D, r'$%d^\circ$' % d) for d in ds]
dots = lambda a, pts, c='w': [a.plot(x, y, 'o', color=c, ms=4.5, zorder=6) for x, y in pts]

def sep(name, curves, lo, hi, ylo, yhi, ticks, yt):
    f, ax = plt.subplots(1, len(curves), figsize=(8, 2.3), dpi=480)
    for a, (fn, lab, st) in zip(ax, curves):
        ax2(lo, hi, ylo, yhi, ticks, yt, a=a); x = np.linspace(lo, hi, 600)
        y = fn(x); a.plot(x, np.where(np.abs(y) > 9, np.nan, y), **st); a.set_title(lab, fontsize=12)
        for l in a.get_xticklabels(): l.set_fontsize(9)
    f.tight_layout(w_pad=1.5); f.savefig('fig/sep_%s.png' % name, facecolor='black'); plt.close(f)

# 5  y = sinx cosx
f, a = ax2(-P, P, -.75, .8, PT([-1, -.75, -.5, -.25, .25, .5, .75, 1]), (-.5, .5))
x = np.linspace(-P, P, 600); a.plot(x, np.sin(x)*np.cos(x), color=B, lw=2)
dots(a, [(-.75*P, .5), (.25*P, .5), (-.25*P, -.5), (.75*P, -.5), (-P, 0), (-P/2, 0), (0, 0), (P/2, 0), (P, 0)])
a.text(.3*P, .62, r'$y=\sin x\cos x=\frac{1}{2}\sin 2x$', fontsize=13); done(f, 'g6_sincos')
# 6  y = sin3x, 0..180
f, a = ax2(0, P, -1.4, 1.5, DT([30, 60, 90, 120, 150, 180]), (-1, 1), w=7)
x = np.linspace(0, P, 500); a.plot(x, np.sin(3*x), color=B, lw=2)
dots(a, [(30*D, 1), (150*D, 1), (90*D, -1), (0, 0), (60*D, 0), (120*D, 0), (P, 0)])
a.text(95*D, 1.15, r'$y=\sin 3x$', fontsize=14); done(f, 'g6_sin3x')
# 7  y = cos3x, -pi/2..pi/2
f, a = ax2(-P/2, P/2, -1.4, 1.5, PT([-.5, -1/3, -1/6, 1/6, 1/3, .5]), (-1, 1), w=7)
x = np.linspace(-P/2, P/2, 500); a.plot(x, np.cos(3*x), color=B, lw=2)
dots(a, [(0, 1), (-P/3, -1), (P/3, -1), (-P/2, 0), (-P/6, 0), (P/6, 0), (P/2, 0)])
a.text(.2*P, 1.15, r'$y=\cos 3x$', fontsize=14); done(f, 'g6_cos3x')
# 8  y = cot(pi/2 - x) = tanx
f, a = ax2(-P/2, P/2, -4, 4.3, PT([-.5, -1/3, -.25, -1/6, 1/6, .25, 1/3, .5]), (-3, -1, 1, 3), w=7)
x = np.linspace(-P/2 + .02, P/2 - .02, 600); a.plot(x, np.tan(x), color=B, lw=2)
for xx in (-P/2, P/2): a.plot([xx, xx], [-4, 4.3], color=R, ls='--', lw=1)
dots(a, [(-P/4, -1), (0, 0), (P/4, 1)]); a.text(.05*P, 3.4, r'$y=\cot(\frac{\pi}{2}-x)=\tan x$', fontsize=13); done(f, 'g6_tan')
# 9, 10  sin^2 x and cos^2 x on [-360, 360]
for nm, fn, lab, mx, mn in [('g6_sin2', lambda x: np.sin(x)**2, r'$y=\sin^2x$', (-270, -90, 90, 270), (-360, -180, 0, 180, 360)),
                            ('g6_cos2', lambda x: np.cos(x)**2, r'$y=\cos^2x$', (-360, -180, 0, 180, 360), (-270, -90, 90, 270))]:
    f, a = ax2(-2*P, 2*P, -.3, 1.35, DT([-360, -270, -180, -90, 90, 180, 270, 360]), (.5, 1))
    x = np.linspace(-2*P, 2*P, 800); a.plot(x, fn(x), color=B, lw=2)
    dots(a, [(d*D, 1) for d in mx] + [(d*D, 0) for d in mn]); a.text(1.05*P, 1.16, lab, fontsize=14); done(f, nm)
# 11  sin^2 2x on [-pi, pi]
f, a = ax2(-P, P, -.3, 1.35, PT([-1, -.75, -.5, -.25, .25, .5, .75, 1]), (.5, 1))
x = np.linspace(-P, P, 800); a.plot(x, np.sin(2*x)**2, color=B, lw=2)
dots(a, [(k*P, 1) for k in (-.75, -.25, .25, .75)] + [(k*P, 0) for k in (-1, -.5, 0, .5, 1)]); a.text(.3*P, 1.16, r'$y=\sin^2 2x$', fontsize=14); done(f, 'g6_sin22x')
# 12  sinx = 1
f, a = ax2(0, P, -.3, 1.45, PT([.25, .5, .75, 1]), (.5, 1), w=6.5)
x = np.linspace(0, P, 400); a.plot(x, np.sin(x), color=B, lw=2, label=r'$y=\sin x$'); a.plot([0, P], [1, 1], color=O, ls='--', lw=1.8, label=r'$y=1$')
dots(a, [(P/2, 1)], R); a.plot([P/2, P/2], [0, 1], 'w:', lw=.9); a.legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, fontsize=11); done(f, 'g6_sin1')
sep('g6_sin1', [(np.sin, r'$y=\sin x$', dict(color=B, lw=1.8)), (lambda x: 0*x + 1, r'$y=1$', dict(color=O, ls='--', lw=1.7))], 0, P, -.3, 1.4, PT([.5, 1]), (1,))
# 13  x = tanx
f, a = ax2(0, 85*D, -.1, 3.2, DT([15, 30, 45, 60, 75]), (1, 2, 3), w=6.5)
x = np.linspace(0, 80*D, 400); a.plot(x, np.tan(x), color=B, lw=2, label=r'$y=\tan x$'); a.plot(x, x, color=O, ls='--', lw=1.8, label=r'$y=x$')
a.plot([P/2, P/2], [0, 3.2], color=R, ls='--', lw=1) if False else None
dots(a, [(0, 0)], R); a.legend(loc='center right', fontsize=11); done(f, 'g6_xtan')
sep('g6_xtan', [(np.tan, r'$y=\tan x$', dict(color=B, lw=1.8)), (lambda x: x, r'$y=x$', dict(color=O, ls='--', lw=1.7))], 0, 80*D, -.1, 3.2, DT([30, 60]), (1, 2, 3))
# 15  sin2x = sinx
f, a = ax2(0, 2*P, -1.4, 1.6, PT([1/3, .5, 1, 1.5, 5/3, 2]), (-1, 1))
x = np.linspace(0, 2*P, 700); a.plot(x, np.sin(2*x), color=B, lw=2, label=r'$y=\sin 2x$'); a.plot(x, np.sin(x), color=O, ls='--', lw=1.8, label=r'$y=\sin x$')
dots(a, [(0, 0), (P/3, np.sin(P/3)), (P, 0), (5*P/3, np.sin(5*P/3)), (2*P, 0)], R); a.legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, fontsize=11); done(f, 'g6_sin2xsinx')
sep('g6_sin2xsinx', [(lambda x: np.sin(2*x), r'$y=\sin 2x$', dict(color=B, lw=1.8)), (np.sin, r'$y=\sin x$', dict(color=O, ls='--', lw=1.7))], 0, 2*P, -1.3, 1.3, PT([1, 2]), (-1, 1))
# 16  5sinx + 2cosx = 5
f, a = ax2(0, 270*D, -5.9, 6.6, [(46.4*D, r'$46.4^\circ$'), (90*D, r'$90^\circ$'), (180*D, r'$180^\circ$'), (270*D, r'$270^\circ$')], (-5, -2, 2, 5))
x = np.linspace(0, 270*D, 600); a.plot(x, 5*np.sin(x) + 2*np.cos(x), color=B, lw=2, label=r'$y=5\sin x+2\cos x$'); a.plot([0, 270*D], [5, 5], color=O, ls='--', lw=1.8, label=r'$y=5$')
x1 = 2*np.arctan(5/2) - 0  # placeholder
dots(a, [(46.4*D, 5), (90*D, 5)], R); a.legend(loc='lower left', fontsize=11); done(f, 'g6_5s2c')
sep('g6_5s2c', [(lambda x: 5*np.sin(x) + 2*np.cos(x), r'$y=5\sin x+2\cos x$', dict(color=B, lw=1.8)), (lambda x: 0*x + 5, r'$y=5$', dict(color=O, ls='--', lw=1.7))], 0, 270*D, -5.9, 6.2, DT([90, 180, 270]), (-5, 5))
# 17  cos2x = sin2x on [0, pi]
f, a = ax2(0, P, -1.4, 1.6, PT([1/8, .25, .5, 5/8, .75, 1]), (-1, 1), w=7)
x = np.linspace(0, P, 500); a.plot(x, np.cos(2*x), color=B, lw=2, label=r'$y=\cos 2x$'); a.plot(x, np.sin(2*x), color=O, ls='--', lw=1.8, label=r'$y=\sin 2x$')
dots(a, [(P/8, np.cos(P/4)), (5*P/8, np.cos(5*P/4))], R); a.legend(loc='lower center', bbox_to_anchor=(.5, 1.0), ncol=2, fontsize=11); done(f, 'g6_c2s2')
sep('g6_c2s2', [(lambda x: np.cos(2*x), r'$y=\cos 2x$', dict(color=B, lw=1.8)), (lambda x: np.sin(2*x), r'$y=\sin 2x$', dict(color=O, ls='--', lw=1.7))], 0, P, -1.3, 1.3, PT([.5, 1]), (-1, 1))
print('figs6 ok')
