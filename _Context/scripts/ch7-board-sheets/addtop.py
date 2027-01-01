import sys, re, copy
import docx
from docx.oxml.ns import qn
from lxml import etree

SRC, DST, MODE = sys.argv[1], sys.argv[2], sys.argv[3]   # MODE: full | q
WNS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
MNS = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
NS = f'xmlns:w="{WNS}" xmlns:m="{MNS}"'
TNR = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Shonar Bangla"/>'
CM = '<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/></w:rPr>'

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---------------- tiny math markup -> OMML ----------------
# \f{a}{b} fraction, \s{a} sqrt, \u{base}{sup} superscript, \p{a} auto-size ( ), \c{a} auto-size { }
FUN = re.compile(r'(cosec|sin|cos|tan|cot|sec)')
def mr(txt, italic=False):
    sty = '' if italic else '<m:rPr><m:sty m:val="p"/></m:rPr>'
    return f'<m:r>{sty}{CM}<m:t xml:space="preserve">{esc(txt)}</m:t></m:r>'
def plain(s):
    out = []
    i = 0
    while i < len(s):
        m = FUN.match(s, i)
        if m:
            out.append(mr(m.group(1))); i = m.end(); continue
        ch = s[i]
        if ch.isascii() and ch.isalpha():
            j = i
            while j < len(s) and s[j].isascii() and s[j].isalpha() and not FUN.match(s, j):
                j += 1
            out.append(mr(s[i:j], italic=True)); i = j; continue
        j = i
        while j < len(s) and not (s[j].isascii() and s[j].isalpha()) and s[j] != '\\':
            j += 1
        if j == i: j = i + 1
        out.append(mr(s[i:j])); i = j
    return ''.join(out)
def group(s, i):
    assert s[i] == '{', (s, i)
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{': depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0: return s[i + 1:j], j + 1
    raise ValueError(s)
def omml(s):
    out = []; buf = ''; i = 0
    while i < len(s):
        if s[i] == '\\' and i + 1 < len(s) and s[i + 1] in 'fsupc':
            if buf: out.append(plain(buf)); buf = ''
            k = s[i + 1]; i += 2
            a, i = group(s, i)
            if k == 'f':
                b, i = group(s, i)
                out.append(f'<m:f><m:num>{omml(a)}</m:num><m:den>{omml(b)}</m:den></m:f>')
            elif k == 's':
                out.append(f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{omml(a)}</m:e></m:rad>')
            elif k == 'u':
                b, i = group(s, i)
                out.append(f'<m:sSup><m:e>{omml(a)}</m:e><m:sup>{omml(b)}</m:sup></m:sSup>')
            elif k == 'p':
                out.append(f'<m:d><m:e>{omml(a)}</m:e></m:d>')
            elif k == 'c':
                out.append(f'<m:d><m:dPr><m:begChr m:val="{{"/><m:endChr m:val="}}"/></m:dPr><m:e>{omml(a)}</m:e></m:d>')
        else:
            buf += s[i]; i += 1
    if buf: out.append(plain(buf))
    return ''.join(out)

def trun(text, bold=False):
    b = '<w:b/><w:bCs/>' if bold else ''
    return f'<w:r><w:rPr>{TNR}{b}<w:color w:val="000000"/></w:rPr><w:t xml:space="preserve">{esc(text)}</w:t></w:r>'
def segs(items, bold_text=False):
    out = []
    for it in items:
        if isinstance(it, tuple):
            kind, v = it
            if kind == 'b': out.append(trun(v, True))
            elif kind == 't': out.append(trun(v, False))
        else:   # math string
            out.append(f'<m:oMath>{omml(it)}</m:oMath>')
    return ''.join(out)
# line spec: list; strings starting with '$' are math, else bangla text
def L(*parts):
    r = []
    for p in parts:
        if isinstance(p, tuple): r.append(p)
        elif p.startswith('$'): r.append(p[1:])
        else: r.append(('t', p))
    return r

def P(xml):
    return etree.fromstring(f'<root {NS}>{xml}</root>')[0]

def heading(text):
    return P(f'<w:p><w:pPr><w:pStyle w:val="Question"/><w:keepNext/><w:keepLines/><w:pBdr><w:left w:val="single" w:sz="24" w:space="6" w:color="393939"/></w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/><w:tabs><w:tab w:val="left" w:pos="300"/></w:tabs><w:spacing w:before="200"/><w:ind w:left="0" w:firstLine="0"/></w:pPr>{trun(text, True)}</w:p>')
def problem(num, parts, tag):
    body = []
    for p in parts:
        if isinstance(p, str) and p.startswith('$'): body.append(f'<m:oMath>{omml(p[1:])}</m:oMath>')
        else: body.append(trun(p, True))
    return P(f'<w:p><w:pPr><w:pStyle w:val="Question"/><w:keepNext/><w:keepLines/><w:shd w:val="clear" w:color="auto" w:fill="E8E8E8"/><w:spacing w:before="130" w:after="50" w:line="252" w:lineRule="auto"/><w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>{trun("সমস্যা " + num + " : ", True)}{"".join(body)}{trun("  [" + tag + "]", True)}</w:p>')
def sol(items, last=False):
    kn = '' if last else '<w:keepNext/>'
    return P(f'<w:p><w:pPr><w:pStyle w:val="Question"/>{kn}<w:keepLines/><w:spacing w:before="10" w:after="30" w:line="252" w:lineRule="auto"/><w:ind w:left="120" w:right="0" w:firstLine="0"/></w:pPr>{segs(items)}</w:p>')

PR = ('b', 'প্রমাণ :  ')
SO = ('b', 'সমাধান :  ')
H = 'বই থেকে গুরুত্বপূর্ণ (Top 50)'

S2 = r'\f{θ}{2}'; P2 = r'\f{φ}{2}'
ADD = {
 'টাইপ ৩': [('৩.৩৮',
   ['প্রমাণ কর যে, ', '$cos(x-60°)cos(x-30°)-sin(x-60°)sin(x+330°)=sin2x'], "বই 7.2-4(vi) · Top 50 (7)",
   [L(PR, '$sin(x+330°)=sin{360°-(30°-x)}=-sin(30°-x)=sin(x-30°)'),
    L('বামপক্ষ ', '$=cos(x-60°)cos(x-30°)-sin(x-60°)sin(x-30°)'),
    L('$cosX cosY-sinX sinY=cos(X+Y)', ' সূত্রে  ', '$X=x-60°, Y=x-30°', ':'),
    L('$=cos{(x-60°)+(x-30°)}=cos(2x-90°)=cos{-(90°-2x)}'),
    L('$=cos(90°-2x)=sin2x', ' = ডানপক্ষ')])],
 'টাইপ ৪': [('৪.২৪',
   ['প্রমাণ কর যে, ', r'$tan\p{\f{π}{6}+θ}tan\p{\f{π}{6}-θ}=\f{2cos2θ-1}{2cos2θ+1}'], "বই 7.3-4(ii) · Top 50 (20)",
   [L(PR, r'$বামপক্ষ'.replace('$বামপক্ষ', 'বামপক্ষ '), r'$=\f{sin\p{\f{π}{6}+θ}sin\p{\f{π}{6}-θ}}{cos\p{\f{π}{6}+θ}cos\p{\f{π}{6}-θ}}=\f{2sin\p{\f{π}{6}+θ}sin\p{\f{π}{6}-θ}}{2cos\p{\f{π}{6}+θ}cos\p{\f{π}{6}-θ}}'),
    L('$2sinX sinY=cos(X-Y)-cos(X+Y)', ' এবং ', '$2cosX cosY=cos(X-Y)+cos(X+Y)', ' সূত্রে'),
    L(r'$X=\f{π}{6}+θ, Y=\f{π}{6}-θ', ' হলে ', r'$X-Y=2θ, X+Y=\f{π}{3}'),
    L(r'$∴', ' বামপক্ষ ', r'$=\f{cos2θ-cos\f{π}{3}}{cos2θ+cos\f{π}{3}}=\f{cos2θ-\f{1}{2}}{cos2θ+\f{1}{2}}'),
    L(r'$=\f{2cos2θ-1}{2cos2θ+1}', ' (লব ও হরকে 2 দিয়ে গুণ করে) = ডানপক্ষ')])],
 'টাইপ ৫': [('৫.৩৪',
   ['$(θ-φ)', ' সূক্ষ্মকোণ এবং ', r'$sinθ+sinφ=\s{3}(cosφ-cosθ)', ' হলে দেখাও যে, ', '$sin3θ+sin3φ=0'], "বই 7.3-8 · Top 50 (23)",
   [L(PR, r'$sinθ+sinφ=2sin\f{θ+φ}{2}cos\f{θ-φ}{2}'),
    L(r'$cosφ-cosθ=2sin\f{φ+θ}{2}sin\f{θ-φ}{2}', '   [', r'$cosC-cosD=2sin\f{C+D}{2}sin\f{D-C}{2}', ']'),
    L('শর্তে বসিয়ে: ', r'$2sin\f{θ+φ}{2}cos\f{θ-φ}{2}=2\s{3} sin\f{θ+φ}{2}sin\f{θ-φ}{2}'),
    L(r'$sin\f{θ+φ}{2}≠0', ' হলে উভয়পক্ষকে ', r'$2sin\f{θ+φ}{2}', ' দিয়ে ভাগ করে: ', r'$cos\f{θ-φ}{2}=\s{3} sin\f{θ-φ}{2}'),
    L(r'$⇒tan\f{θ-φ}{2}=\f{1}{\s{3}}=tan30°', ';  ', '$θ-φ', ' সূক্ষ্মকোণ বলে ', r'$0°<\f{θ-φ}{2}<45°'),
    L(r'$∴\f{θ-φ}{2}=30°', '  অর্থাৎ  ', r'$\f{3(θ-φ)}{2}=90°'),
    L('এখন ', r'$sin3θ+sin3φ=2sin\f{3(θ+φ)}{2}cos\f{3(θ-φ)}{2}=2sin\f{3(θ+φ)}{2}cos90°=0'),
    L('(আর ', r'$sin\f{θ+φ}{2}=0', ' হলে ', r'$sin\f{3(θ+φ)}{2}=3sin\f{θ+φ}{2}-4\u{sin}{3}\f{θ+φ}{2}=0', ', তখনও রাশিটি 0)'),
    L('$∴sin3θ+sin3φ=0', '  (দেখানো হলো)')])],
 'টাইপ ৬': [('৬.৩৩',
   ['প্রমাণ কর যে, (i) ', r'$cos3A=4\u{cos}{3}A-3cosA', '   (ii) ', r'$tan3A=\f{3tanA-\u{tan}{3}A}{1-3\u{tan}{2}A}'], "শিট T-06 · Top 50 (34)",
   [L(PR, '(i)  ', '$cos3A=cos(2A+A)=cos2A cosA-sin2A sinA'),
    L(r'$=(2\u{cos}{2}A-1)cosA-2sinA cosA·sinA=2\u{cos}{3}A-cosA-2\u{sin}{2}A cosA'),
    L(r'$=2\u{cos}{3}A-cosA-2(1-\u{cos}{2}A)cosA=2\u{cos}{3}A-cosA-2cosA+2\u{cos}{3}A'),
    L(r'$=4\u{cos}{3}A-3cosA', ' = ডানপক্ষ'),
    L('(ii)  ', r'$tan3A=tan(2A+A)=\f{tan2A+tanA}{1-tan2A tanA}', ';   এখানে ', r'$tan2A=\f{2tanA}{1-\u{tan}{2}A}', ',  ধরি ', '$tanA=t'),
    L(r'$∴tan3A=\f{\f{2t}{1-\u{t}{2}}+t}{1-\f{2t}{1-\u{t}{2}}·t}=\f{\f{2t+t-\u{t}{3}}{1-\u{t}{2}}}{\f{1-\u{t}{2}-2\u{t}{2}}{1-\u{t}{2}}}=\f{3t-\u{t}{3}}{1-3\u{t}{2}}'),
    L(r'$=\f{3tanA-\u{tan}{3}A}{1-3\u{tan}{2}A}', ' = ডানপক্ষ')])],
 'টাইপ ৭': [('৭.২৩',
   ['প্রমাণ কর যে, ', '$tan20° tan40° tan60° tan80°=3'], "বই 7.4-3(v) · Top 50 (28)",
   [L(PR, r'$tan20° tan40° tan80°=\f{sin20° sin40° sin80°}{cos20° cos40° cos80°}'),
    L('লব ', r'$=\f{1}{2}sin20°(2sin40° sin80°)=\f{1}{2}sin20°(cos40°-cos120°)=\f{1}{2}sin20°\p{cos40°+\f{1}{2}}'),
    L(r'$=\f{1}{4}(2sin20° cos40°)+\f{1}{4}sin20°=\f{1}{4}(sin60°-sin20°)+\f{1}{4}sin20°=\f{1}{4}sin60°=\f{\s{3}}{8}'),
    L('হর ', r'$=\f{1}{2}cos20°(2cos40° cos80°)=\f{1}{2}cos20°(cos120°+cos40°)=\f{1}{2}cos20°\p{cos40°-\f{1}{2}}'),
    L(r'$=\f{1}{4}(2cos20° cos40°)-\f{1}{4}cos20°=\f{1}{4}(cos60°+cos20°)-\f{1}{4}cos20°=\f{1}{4}cos60°=\f{1}{8}'),
    L(r'$∴tan20° tan40° tan80°=\f{\s{3}}{8}÷\f{1}{8}=\s{3}'),
    L('বামপক্ষ ', r'$=(tan20° tan40° tan80°)·tan60°=\s{3}·\s{3}=3', ' = ডানপক্ষ')])],
 'টাইপ ৯': [('৯.২৮',
   ['$2sin\\f{π}{24}', ' এর মান নির্ণয় কর।'], "শিট T-09 · Top 50 (42)",
   [L(SO, r'$\f{π}{12}=15°', ';   ', r'$2\u{cos}{2}15°=1+cos30°=1+\f{\s{3}}{2}', '  ', r'$⇒4\u{cos}{2}15°=2+\s{3}'),
    L(r'$∴2cos\f{π}{12}=\s{2+\s{3}}', '   (সূক্ষ্মকোণ, তাই ধনাত্মক)'),
    L('আবার, ', r'$1-cosx=2\u{sin}{2}\f{x}{2}', ' সূত্রে ', r'$x=\f{π}{12}', ':  ', r'$4\u{sin}{2}\f{π}{24}=2\p{1-cos\f{π}{12}}=2-2cos\f{π}{12}=2-\s{2+\s{3}}'),
    L(r'$∴2sin\f{π}{24}=\s{2-\s{2+\s{3}}}', '   (', r'$\f{π}{24}', ' সূক্ষ্মকোণ, তাই ধনাত্মক মূল)')]),
   ('৯.২৯',
   ['প্রমাণ কর যে, ', r'$\f{1+sinθ}{1-sinθ}=\u{tan}{2}\p{\f{π}{4}+\f{θ}{2}}'], "শিট T-09 · Top 50 (43)",
   [L(PR, r'$1+sinθ=\u{sin}{2}\f{θ}{2}+\u{cos}{2}\f{θ}{2}+2sin\f{θ}{2}cos\f{θ}{2}=\u{\p{cos\f{θ}{2}+sin\f{θ}{2}}}{2}'),
    L('একইভাবে ', r'$1-sinθ=\u{\p{cos\f{θ}{2}-sin\f{θ}{2}}}{2}'),
    L('বামপক্ষ ', r'$=\u{\p{\f{cos\f{θ}{2}+sin\f{θ}{2}}{cos\f{θ}{2}-sin\f{θ}{2}}}}{2}=\u{\p{\f{1+tan\f{θ}{2}}{1-tan\f{θ}{2}}}}{2}', '  (লব ও হরকে ', r'$cos\f{θ}{2}', ' দিয়ে ভাগ করে)'),
    L(r'$=\u{\p{\f{tan\f{π}{4}+tan\f{θ}{2}}{1-tan\f{π}{4}tan\f{θ}{2}}}}{2}', '  (', r'$tan\f{π}{4}=1', ')'),
    L(r'$=\u{tan}{2}\p{\f{π}{4}+\f{θ}{2}}', ' = ডানপক্ষ')])],
 'টাইপ ১০': [('১০.৩৫',
   ['$A+B+C=π', ' হলে প্রমাণ কর যে, ', r'$cosA-cosB+cosC=4cos\f{A}{2}sin\f{B}{2}cos\f{C}{2}-1'], "বই 7.6-1(vii) · Top 50 (44)",
   [L(PR, r'$A+C=π-B⇒\f{A+C}{2}=\f{π}{2}-\f{B}{2}⇒cos\f{A+C}{2}=sin\f{B}{2}'),
    L('বামপক্ষ ', r'$=(cosA+cosC)-cosB=2cos\f{A+C}{2}cos\f{A-C}{2}-\p{1-2\u{sin}{2}\f{B}{2}}'),
    L(r'$=2sin\f{B}{2}cos\f{A-C}{2}+2\u{sin}{2}\f{B}{2}-1=2sin\f{B}{2}\p{cos\f{A-C}{2}+sin\f{B}{2}}-1'),
    L(r'$=2sin\f{B}{2}\p{cos\f{A-C}{2}+cos\f{A+C}{2}}-1', '   (', r'$sin\f{B}{2}=cos\f{A+C}{2}', ')'),
    L(r'$=2sin\f{B}{2}·2cos\f{A}{2}cos\f{C}{2}-1', '   (', r'$cosC+cosD=2cos\f{C+D}{2}cos\f{C-D}{2}', ')'),
    L(r'$=4cos\f{A}{2}sin\f{B}{2}cos\f{C}{2}-1', ' = ডানপক্ষ')])],
}

d = docx.Document(SRC)
body = d.element.body
W = lambda t: qn('w:' + t)
def ptext(p): return ''.join(x.text or '' for x in p.iter(W('t')))
def is_h2(e):
    if e.tag != W('p'): return False
    s = e.find(f"{W('pPr')}/{W('pStyle')}")
    return s is not None and s.get(W('val')) == 'Heading2'
h2 = [e for e in body if is_h2(e)]
names = []
for e in h2:
    m = re.match(r'\s*(টাইপ \S+|পরিশিষ্ট|প্রশ্নসূচি|উত্তরমালা)', ptext(e))
    names.append(m.group(1) if m else ptext(e))
added = 0
for key, probs in ADD.items():
    idx = names.index(key)
    nxt = h2[idx + 1]
    # number check: last problem of this type must be one less
    new = [heading(H)]
    for num, q, tag, lines in probs:
        new.append(problem(num, q, tag))
        if MODE == 'full':
            for k, ln in enumerate(lines):
                new.append(sol(ln, last=(k == len(lines) - 1)))
        added += 1
    for e in new:
        nxt.addprevious(e)

# ensure numbers are unique
nums = re.findall(r'সমস্যা (\S+) :', ''.join(ptext(p) for p in body.iter(W('p')) if ptext(p).startswith('সমস্যা')))
allnums = [re.match(r'সমস্যা (\S+) :', ptext(p)).group(1) for p in body.iter(W('p')) if re.match(r'সমস্যা (\S+) :', ptext(p))]
assert len(allnums) == len(set(allnums)), [n for n in allnums if allnums.count(n) > 1]
print('added', added, 'total problems', len(allnums))

# ---------- answer table: insert 9.28 ----------
if MODE == 'full':
    hi = names.index('উত্তরমালা')
    tbl = h2[hi].getnext()
    while tbl.tag != W('tbl'): tbl = tbl.getnext()
    rows = tbl.findall(W('tr'))
    head, data = rows[0], rows[1:]
    def ent(tr, side):
        tcs = tr.findall(W('tc'))
        return tcs[side * 3: side * 3 + 3]
    left = [ent(r, 0) for r in data]; right = [ent(r, 1) for r in data]
    entries = [e for e in left + right if ptext(e[0]).strip()]
    tmpl = copy.deepcopy(entries[0])
    def settext(tc, xml_runs):
        p = tc.find(W('p'))
        for ch in list(p):
            if ch.tag != W('pPr'): p.remove(ch)
        for r in etree.fromstring(f'<root {NS}>{xml_runs}</root>'): p.append(r)
    new = [copy.deepcopy(c) for c in tmpl]
    settext(new[0], trun('৯.২৮')); settext(new[1], trun('শিট T-09'))
    settext(new[2], f'<m:oMath>{omml(r"\s{2-\s{2+\s{3}}}")}</m:oMath>')
    pos = [i for i, e in enumerate(entries) if ptext(e[0]).strip() == '৯.২৩'][0] + 1
    entries.insert(pos, new)
    n = (len(entries) + 1) // 2
    blank = [copy.deepcopy(c) for c in tmpl]
    for c in blank: settext(c, '')
    for r in data: tbl.remove(r)
    for i in range(n):
        tr = copy.deepcopy(data[0])
        for tc in tr.findall(W('tc')): tr.remove(tc)
        L_ = entries[i]; R_ = entries[n + i] if n + i < len(entries) else [copy.deepcopy(c) for c in blank]
        for c in L_ + R_: tr.append(c)
        tbl.append(tr)
    print('answer rows', n, 'entries', len(entries))

d.save(DST)
