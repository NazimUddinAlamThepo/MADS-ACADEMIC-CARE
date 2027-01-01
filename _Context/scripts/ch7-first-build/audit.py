# audit: every source problem appears in D exactly once, with unchanged text/solution/figure
import b7
from core import P, X
from collections import Counter
xs = [x for x in b7.D if x[0] == 'X']
seen = Counter((x[1], tuple(x[3])) for x in xs)
src = [(e[2], tuple(e[3]), e[4]) for t in P for e in P[t]] + [(e[2], tuple(e[3]), None) for t in X for i, e in enumerate(X[t]) if (t, i) not in b7.REMOVED]
miss = [s for s in src if seen[(s[0], s[1])] == 0]
dup = [k for k, v in seen.items() if v > 1]
figs_src = sum(1 for s in src if s[2]); figs_out = sum(1 for x in xs if len(x) > 4 and x[4])
nums = [x for x in b7.D if x[0] in ('H', 'C')]
print('source problems', len(src), '| in sheet', len(xs), '| missing', len(miss), '| duplicated', len(dup))
print('figures', figs_src, '->', figs_out, '| board parts', sum(len(P[t]) for t in P), '| extras', sum(len(X[t]) for t in X))
print('sub-groups', sum(1 for x in b7.D if x[0] == 'C') - 1, '| answers listed', len(b7.ANS))
