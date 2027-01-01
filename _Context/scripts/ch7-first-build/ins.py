s = open('exa.py', encoding='utf-8').read()
anchor = "# ======================================================= T-03\n"
new = r"""M(2, '5(i)', r'দেখাও যে, $tan\frac{π}{20}\,tan\frac{3π}{20}\,tan\frac{5π}{20}\,tan\frac{7π}{20}\,tan\frac{9π}{20}=1$', [
    r'বামপক্ষ $=tan\frac{π}{20}·tan\frac{3π}{20}·tan\frac{π}{4}·tan\frac{10π-3π}{20}·tan\frac{10π-π}{20}$',
    r'$=tan\frac{π}{20}·tan\frac{3π}{20}·1·tan(\frac{π}{2}-\frac{3π}{20})·tan(\frac{π}{2}-\frac{π}{20})$',
    r'$tan(\frac{π}{2}-θ)=cotθ$  ⇒  $=tan\frac{π}{20}·tan\frac{3π}{20}·cot\frac{3π}{20}·cot\frac{π}{20}$',
    r'$tanθ·cotθ=1$  ⇒  $=(tan\frac{π}{20}·cot\frac{π}{20})(tan\frac{3π}{20}·cot\frac{3π}{20})=1×1=[[1]]$ = ডানপক্ষ'],
  lambda: tan(pi/20) * tan(3*pi/20) * tan(5*pi/20) * tan(7*pi/20) * tan(9*pi/20) - 1)

M(2, '৫(ii); বরিশাল ২০০৩', r'দেখাও যে, $cot\frac{π}{20}\,cot\frac{3π}{20}\,cot\frac{5π}{20}\,cot\frac{7π}{20}\,cot\frac{9π}{20}=1$', [
    r'বামপক্ষ $=cot\frac{π}{20}·cot\frac{3π}{20}·cot\frac{π}{4}·cot(\frac{π}{2}-\frac{3π}{20})·cot(\frac{π}{2}-\frac{π}{20})$',
    r'$cot(\frac{π}{2}-θ)=tanθ$,   $cot\frac{π}{4}=1$  ⇒  $=cot\frac{π}{20}·cot\frac{3π}{20}·tan\frac{3π}{20}·tan\frac{π}{20}$',
    r'$=(cot\frac{π}{20}·tan\frac{π}{20})(cot\frac{3π}{20}·tan\frac{3π}{20})=1×1=[[1]]$ = ডানপক্ষ'],
  lambda: cot(pi/20) * cot(3*pi/20) * cot(5*pi/20) * cot(7*pi/20) * cot(9*pi/20) - 1)

"""
assert s.count(anchor) == 1
s = s.replace(anchor, new + anchor)
open('exa.py', 'w', encoding='utf-8').write(s)
g = open('grp.py', encoding='utf-8').read()
a = "('পূরক কোণ জোড়া করে tan / cot এর গুণফল', 'B26গ X1')"
assert a in g
g = g.replace(a, "('পূরক কোণ জোড়া করে tan / cot এর গুণফল', 'X8 X9 B26গ X1')")
open('grp.py', 'w', encoding='utf-8').write(g)
