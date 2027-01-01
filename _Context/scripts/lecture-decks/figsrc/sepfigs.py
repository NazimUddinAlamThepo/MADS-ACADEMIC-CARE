# Each combined graph drawn again as separate small panels, side by side (same colours)
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 10, 'mathtext.fontset': 'cm', 'font.family': 'serif'})
plt.rcParams.update({'figure.facecolor':'black','axes.facecolor':'black','savefig.facecolor':'black','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'white','legend.facecolor':'black','legend.edgecolor':'white','legend.labelcolor':'white','hatch.color':'#8a3a3a'})
P = np.pi
B, O, G, R, V = '#5c9dff', '#ff8c42', '#42d67f', '#ff5c96', '#ac8cff'
def lab(k):
    from fractions import Fraction
    f = Fraction(k).limit_denominator(16)
    if f == 0: return r'$0$'
    s = '-' if f < 0 else ''; f = abs(f); n, d = f.numerator, f.denominator
    num = r'\pi' if n == 1 else r'%d\pi' % n
    return r'$%s%s$' % (s, num) if d == 1 else r'$%s\dfrac{%s}{%d}$' % (s, num, d)
def panel(a, fn, label, st, lo, hi, ylo, yhi, ticks, yt):
    a.set_xlim(lo*P - .15, hi*P + .25); a.set_ylim(ylo, yhi)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    a.spines['left'].set_position('zero'); a.spines['bottom'].set_position('zero')
    a.plot(1, 0, '>k', transform=a.get_yaxis_transform(), clip_on=False, ms=3.5)
    a.plot(0, 1, '^k', transform=a.get_xaxis_transform(), clip_on=False, ms=3.5)
    a.set_xticks([k*P for k in ticks]); a.set_xticklabels([lab(k) for k in ticks], fontsize=9)
    a.set_yticks(list(yt)); a.set_yticklabels([str(v) for v in yt], fontsize=9)
    a.grid(True, color='#2e2e2e', lw=.4, zorder=0); a.xaxis.zorder = a.yaxis.zorder = 5
    x = np.linspace(lo*P, hi*P, 4000); a.plot(x, fn(x), **st)
    a.set_title(label, fontsize=12, pad=4)
    for l in a.get_xticklabels() + a.get_yticklabels(): l.set_bbox(dict(fc='black', ec='none', pad=.5))
def sheet(name, curves, lo, hi, ylo, yhi, ticks, yt, cols=3, ph=2.0):
    n = len(curves); rows = -(-n // cols)
    f, ax = plt.subplots(rows, cols, figsize=(8, ph*rows + .2), dpi=480, squeeze=False)
    for i, (fn, label, st) in enumerate(curves): panel(ax[i // cols][i % cols], fn, label, st, lo, hi, ylo, yhi, ticks, yt)
    for j in range(n, rows*cols): ax[j // cols][j % cols].axis('off')
    f.tight_layout(w_pad=1.2, h_pad=.8); f.savefig('fig/sep_%s.png' % name, facecolor='black'); plt.close(f)
S5 = [dict(color=B, lw=1.8), dict(color=O, ls='--', lw=1.7), dict(color=G, ls='-.', lw=1.7), dict(color=R, ls=':', lw=2.1), dict(color=V, lw=1.6)]
pw = lambda g, n: (lambda x: g(x)**n)
T1 = [-.5, .5, 1, 1.5, 2]
sheet('sineven', [(pw(np.sin, n), r'$y=\sin^{%d}x$' % n, s) for n, s in zip((2, 4, 6, 8, 10), S5)], -.5, 2.5, -.25, 1.25, T1, (1,))
sheet('sinodd', [(pw(np.sin, n), r'$y=\sin x$' if n == 1 else r'$y=\sin^{%d}x$' % n, s) for n, s in zip((1, 3, 5, 7), S5)], -.5, 2.5, -1.3, 1.3, T1, (-1, 1), cols=2)
sheet('coseven', [(pw(np.cos, n), r'$y=\cos^{%d}x$' % n, s) for n, s in zip((2, 4, 6, 8, 10), S5)], -.5, 2.5, -.25, 1.25, T1, (1,))
sheet('cosodd', [(pw(np.cos, n), r'$y=\cos x$' if n == 1 else r'$y=\cos^{%d}x$' % n, s) for n, s in zip((1, 3, 5, 7), S5)], -.5, 2.5, -1.3, 1.3, T1, (-1, 1), cols=2)
T2 = [.5, 1, 1.5, 2]
sheet('amp', [(lambda x: 2*np.sin(x), r'$y=2\sin x$', dict(color=B, lw=1.8)), (np.sin, r'$y=\sin x$', dict(color=G, lw=1.6)),
              (lambda x: np.sin(2*x), r'$y=\sin 2x$', dict(color=O, ls='--', lw=1.7))], 0, 2, -2.4, 2.4, T2, (-2, -1, 1, 2))
sheet('ampcos', [(lambda x: 3*np.cos(x), r'$y=3\cos x$', dict(color=B, lw=1.8)), (lambda x: 2*np.cos(x), r'$y=2\cos x$', dict(color=O, ls='--', lw=1.7)),
                 (np.cos, r'$y=\cos x$', dict(color=G, lw=1.6))], 0, 2, -3.4, 3.4, T2, (-3, -2, -1, 1, 2, 3))
sheet('sum34', [(lambda x: 3*np.sin(x), r'$y=3\sin x$', dict(color=O, ls='--', lw=1.7)), (lambda x: 4*np.cos(x), r'$y=4\cos x$', dict(color=G, ls='-.', lw=1.7)),
                (lambda x: 3*np.sin(x) + 4*np.cos(x), r'$y=3\sin x+4\cos x$', dict(color=B, lw=2))], 0, 2, -5.6, 5.6, T2, (-5, -3, 3, 5))
T3 = [-.25, .25, .75, 1.25, 1.75]
sheet('lead', [(lambda x: np.sin(x + P/4), r'$y=\sin(x+\frac{\pi}{4})$', dict(color=O, ls='--', lw=1.7)), (np.sin, r'$y=\sin x$', dict(color=B, lw=1.8)),
               (lambda x: np.sin(x - P/4), r'$y=\sin(x-\frac{\pi}{4})$', dict(color=G, lw=1.7))], -.25, 2.25, -1.3, 1.3, T3, (-1, 1))
sheet('vshift', [(lambda x: np.sin(x) + 2, r'$y=\sin x+2$', dict(color=O, ls='--', lw=1.7)), (np.sin, r'$y=\sin x$', dict(color=B, lw=1.8)),
                 (lambda x: np.sin(x) - 2, r'$y=\sin x-2$', dict(color=G, lw=1.7))], 0, 2, -3.4, 3.4, T2, (-3, -2, -1, 1, 2, 3))
sheet('sincos', [(np.sin, r'$y=\sin x$', dict(color=B, lw=1.8)), (np.cos, r'$y=\cos x$', dict(color=O, ls='--', lw=1.7))], -1, 2, -1.3, 1.3, [-1, -.5, .5, 1, 1.5, 2], (-1, 1), cols=2)
T4 = [1/8, 3/8, 7/8, 9/8, 13/8, 17/8]
sheet('spike', [(lambda x: 5*np.sin(2*x - P/4) + 2, r'$y=5\sin(2x-\frac{\pi}{4})+2$', dict(color=O, ls='--', lw=1.5)),
                (lambda x: 5*np.sin(2*x - P/4)**1991 + 2, r'$y=5\sin^{1991}(2x-\frac{\pi}{4})+2$', dict(color=B, lw=1.4))], 0, 2.25, -4, 8.5, T4, (-3, 2, 7), cols=2, ph=2.3)
print('sep ok')
