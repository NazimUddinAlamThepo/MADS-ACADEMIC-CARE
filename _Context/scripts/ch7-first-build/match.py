import re, b7
from core import P, X
def norm(s):
    s = re.sub(r'\[[^\]]*\]', ' ', s)            # drop tags
    s = re.sub(r'\\(frac|sqrt|text|left|right|,|quad)', ' ', s)
    s = s.replace('^', '').replace('°', 'd')
    s = re.sub(r'(হলে|প্রমাণ কর যে|দেখাও যে|এর মান নির্ণয় কর|মান নির্ণয় কর|কত|এবং|ত্রিভুজে|ΔABC|এ\b)', ' ', s)
    return re.sub(r'[^0-9a-zA-Zα-ωπθφ√]', '', s)
def grams(s, n=4): return {s[i:i+n] for i in range(max(1, len(s)-n+1))}
sheet = []
for t in P:
    for e in P[t]: sheet.append(('B%d%s' % (e[0], 'কখগ'[e[1]]), t, e[2]))
for t in X:
    for i, e in enumerate(X[t]): sheet.append(('X%d:%s' % (i, e[1][:22]), t, e[2]))
SG = [(k, t, grams(norm(x))) for k, t, x in sheet]
out = []
for l in open('../tagged.txt', encoding='utf-8'):
    head, txt = l.split(' | ', 1)
    g = grams(norm(txt))
    best = sorted(((len(g & sg) / max(1, len(g | sg)), k, t) for k, t, sg in SG), reverse=True)[:2]
    tags = '; '.join(re.findall(r'\[([^\]]+)\]', txt))
    out.append('%s | %.2f %s(T%d) %.2f %s | %s || %s' % (head, best[0][0], best[0][1], best[0][2], best[1][0], best[1][1], tags[:70], txt[:120].strip()))
open('../matched.txt', 'w', encoding='utf-8').write('\n'.join(out))
