import copy, re, docx
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
w = lambda t: '{%s}%s' % (W, t)
m = lambda t: '{%s}%s' % (M, t)
XS = '{http://www.w3.org/XML/1998/namespace}space'

CMD = {'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'omega': 'ω', 'theta': 'θ', 'pm': '±', 'mp': '∓',
       'times': '×', 'cdot': '·', 'div': '÷', 'neq': '≠', 'ne': '≠', 'le': '≤', 'ge': '≥', 'Rightarrow': '⇒',
       'therefore': '∴', 'infty': '∞', 'quad': '  ', ',': ' ', ';': ' ', 'ldots': '…', '{': '{', '}': '}',
       'left': '', 'right': '', 'in': '∈', 'approx': '≈', 'to': '→'}


# ---------------- LaTeX -> node tree
def parse(s, i=0, stop=None):
    out = []
    while i < len(s):
        c = s[i]
        if stop and c == stop:
            return out, i + 1
        if c == '{':
            g, i = parse(s, i + 1, '}'); out.append(('g', g)); continue
        if c in '^_':
            i += 1
            if s[i] == '{':
                arg, i = parse(s, i + 1, '}')
            else:
                arg, i = [('c', s[i])], i + 1
            base = out.pop() if out else ('g', [])
            if base[0] == 'script':
                b, sup, sub = base[1:]
            else:
                b, sup, sub = base, None, None
            if c == '^': sup = arg
            else: sub = arg
            out.append(('script', b, sup, sub)); continue
        if c == '\\':
            j = i + 1
            if j < len(s) and not s[j].isalpha():
                name = s[j]; i = j + 1
            else:
                while j < len(s) and s[j].isalpha(): j += 1
                name = s[i + 1:j]; i = j
            if name in ('frac', 'dfrac', 'tfrac'):
                assert s[i] == '{'; a, i = parse(s, i + 1, '}')
                assert s[i] == '{'; b, i = parse(s, i + 1, '}')
                out.append(('f', a, b)); continue
            if name == 'D':
                d0 = 0
                for k in range(i, len(s)):
                    d0 += {'{': 1, '}': -1}.get(s[k], 0)
                    if d0 == 0: break
                rows, cell, d1 = [[]], '', 0
                for ch in s[i + 1:k]:
                    d1 += (ch in '{(') - (ch in '})')
                    if ch in ',;' and d1 == 0:
                        rows[-1].append(parse(cell)[0]); cell = ''
                        if ch == ';': rows.append([])
                    else: cell += ch
                rows[-1].append(parse(cell)[0])
                out.append(('det', rows)); i = k + 1; continue
            if name == 'sqrt':
                deg = None
                if s[i] == '[':
                    k = s.index(']', i); deg, _ = parse(s[i + 1:k]); i = k + 1
                assert s[i] == '{'; a, i = parse(s, i + 1, '}')
                out.append(('rad', deg, a)); continue
            if name == 'lim':
                assert s[i] == '_'; i += 1
                if s[i] == '{': arg, i = parse(s, i + 1, '}')
                else: arg, i = [('c', s[i])], i + 1
                out.append(('lim', arg)); continue
            if name == 'text':
                assert s[i] == '{'; k = s.index('}', i)
                out.append(('t', s[i + 1:k])); i = k + 1; continue
            if name not in CMD: raise ValueError('unknown cmd \\' + name + ' in ' + s)
            for ch in CMD[name]: out.append(('c', ch))
            continue
        if c == ')':
            k = len(out) - 1
            while k >= 0 and out[k] != ('c', '('): k -= 1
            if k >= 0 and any(n[0] in ('f',) for n in out[k + 1:]):
                inner = out[k + 1:]; del out[k:]; out.append(('d', inner)); i += 1; continue
        hit = next((f for f in ('cosec', 'sin', 'cos', 'tan', 'cot', 'sec', 'ln', 'csc') if s.startswith(f, i)), None)
        if hit:
            out.append(('fn', hit)); i += len(hit); continue
        out.append(('c', c)); i += 1
    return out, i


# ---------------- node tree -> OMML
def mrun(text, plain, color):
    r = etree.Element(m('r'))
    if plain:
        rp = etree.SubElement(r, m('rPr')); etree.SubElement(rp, m('sty')).set(m('val'), 'p')
    wp = etree.SubElement(r, w('rPr'))
    f = etree.SubElement(wp, w('rFonts'))
    for k in ('ascii', 'hAnsi', 'cs'): f.set(w(k), 'Cambria Math')
    if color: etree.SubElement(wp, w('color')).set(w('val'), color)
    t = etree.SubElement(r, m('t')); t.text = text; t.set(XS, 'preserve')
    return r


def emit(nodes, parent, color):
    buf, cls = '', None

    def flush():
        nonlocal buf, cls
        if buf: parent.append(mrun(buf, cls == 'p', color))
        buf, cls = '', None

    for n in nodes:
        if n[0] == 'c':
            k = 'i' if re.match(r'[A-Za-z]', n[1]) else 'p'
            if k != cls: flush(); cls = k
            buf += n[1]; continue
        flush()
        if n[0] == 'g':
            emit(n[1], parent, color)
        elif n[0] == 't':
            parent.append(mrun(n[1], True, color))
        elif n[0] == 'd':
            dd = etree.SubElement(parent, m('d'))
            emit(n[1], etree.SubElement(dd, m('e')), color)
        elif n[0] == 'lim':
            ll = etree.SubElement(parent, m('limLow'))
            e_ = etree.SubElement(ll, m('e')); e_.append(mrun('lim', True, color))
            emit(n[1], etree.SubElement(ll, m('lim')), color)
            parent.append(mrun(' ', True, color))
        elif n[0] == 'f':
            f = etree.SubElement(parent, m('f'))
            emit(n[1], etree.SubElement(f, m('num')), color)
            emit(n[2], etree.SubElement(f, m('den')), color)
        elif n[0] == 'rad':
            r = etree.SubElement(parent, m('rad'))
            rp = etree.SubElement(r, m('radPr'))
            if n[1] is None:
                etree.SubElement(rp, m('degHide')).set(m('val'), '1'); etree.SubElement(r, m('deg'))
            else:
                emit(n[1], etree.SubElement(r, m('deg')), color)
            emit(n[2], etree.SubElement(r, m('e')), color)
        elif n[0] == 'script':
            b, sup, sub = n[1:]
            tag = 'sSubSup' if (sup and sub) else ('sSup' if sup else 'sSub')
            s = etree.SubElement(parent, m(tag))
            emit([b], etree.SubElement(s, m('e')), color)
            if sub is not None: emit(sub, etree.SubElement(s, m('sub')), color)
            if sup is not None: emit(sup, etree.SubElement(s, m('sup')), color)
    flush()


def omath(tex, color=None):
    o = etree.Element(m('oMath'))
    nodes, _ = parse(tex)
    emit(nodes, o, color)
    return o


# ---------------- paragraph builders
def trun(text, bold=False, color=None, sz=None):
    r = etree.Element(w('r')); rp = etree.SubElement(r, w('rPr'))
    f = etree.SubElement(rp, w('rFonts')); f.set(w('ascii'), 'Times New Roman'); f.set(w('hAnsi'), 'Times New Roman'); f.set(w('cs'), 'Shonar Bangla')
    if bold: etree.SubElement(rp, w('b')); etree.SubElement(rp, w('bCs'))
    if color: etree.SubElement(rp, w('color')).set(w('val'), color)
    if sz: etree.SubElement(rp, w('sz')).set(w('val'), str(sz)); etree.SubElement(rp, w('szCs')).set(w('val'), str(sz))
    t = etree.SubElement(r, w('t')); t.text = text; t.set(XS, 'preserve')
    return r


def rich(p, s, bold=False, color=None):
    """text with $math$ and [[highlight]] segments"""
    red = False
    for part in re.split(r'(\[\[|\]\]|\$[^$]*\$)', s):
        if not part: continue
        if part == '[[': red = True; continue
        if part == ']]': red = False; continue
        c = 'C00000' if red else color
        if part.startswith('$'):
            p.append(omath(part[1:-1], 'C00000' if red else None))
        else:
            p.append(trun(part, bold, c))


class Builder:
    def __init__(self, doc):
        b = list(doc.element.body)
        import unicodedata
        txt = lambda e: unicodedata.normalize('NFC', ''.join(t.text or '' for t in e.iter(w('t'))))
        self.T = {}
        self.T['H'] = next(e for e in b if e.tag == w('p') and unicodedata.normalize('NFC','টাইপ ৮') in txt(e))
        self.T['SH'] = next(e for e in b if txt(e).strip() == unicodedata.normalize('NFC','লিখিত প্রশ্নের বিস্তারিত সমাধান'))
        self.T['Q'] = next(e for e in b if txt(e).startswith(unicodedata.normalize('NFC','প্রশ্ন T-05')))
        self.T['SOL'] = next(e for e in b if txt(e).strip() == unicodedata.normalize('NFC','সমাধান :'))
        self.T['SUB'] = next(e for e in b if txt(e).startswith(unicodedata.normalize('NFC','ধাপ ১')))
        self.T['L'] = next(e for e in b if txt(e).startswith(unicodedata.normalize('NFC',' আমরা জানি')))
        self.T['A'] = next(e for e in b if txt(e).startswith(unicodedata.normalize('NFC','∴ নির্ণেয়')))
        self.T['N'] = next(e for e in b if txt(e).startswith(unicodedata.normalize('NFC','★')))

    def shell(self, k):
        p = copy.deepcopy(self.T[k])
        for c in list(p):
            if c.tag != w('pPr'): p.remove(c)
        return p

    def block(self, blk):
        k = blk[0]; out = []
        if k == 'H':
            p = self.shell('H'); p.append(trun(' ' + blk[1], sz=28)); out.append(p)
        elif k == 'SH':
            p = self.shell('SH'); p.append(trun(blk[1], True, '0033CC', 28)); out.append(p)
        elif k == 'Q':
            p = self.shell('Q'); p.append(trun('প্রশ্ন %s : ' % blk[1], True, 'C00000'))
            rich(p, blk[2], True)
            if len(blk) > 3 and blk[3]: p.append(trun('  ' + blk[3], True))
            out.append(p)
            s = self.shell('SOL'); s.append(trun('সমাধান :', True, '1F3864')); out.append(s)
        elif k == 'SUB':
            p = self.shell('SUB'); p.append(trun(blk[1], True, 'C00000', 26)); out.append(p)
        elif k == 'L':
            p = self.shell('L'); p.append(trun(' ')); rich(p, blk[1]); out.append(p)
        elif k == 'A':
            p = self.shell('A'); p.append(trun('∴ ', True)); rich(p, blk[1], True); out.append(p)
        elif k == 'N':
            p = self.shell('N'); p.append(trun('★ ', True, 'C55A11')); rich(p, blk[1]); out.append(p)
        else:
            raise ValueError(k)
        return out


# ---------------- question box with figure (chem sheet)
from docx.shared import Cm


def _jc(p, v='center'):
    pp = p.find(w('pPr')); j = etree.SubElement(pp, w('jc')); j.set(w('val'), v)


def qfig(self, doc, label, src, intro, fig, after, parts, figdir='fig'):
    out = []
    p = self.shell('Q'); p.append(trun('প্রশ্ন %s : ' % label, True, 'C00000'))
    p.append(trun(src, True, '1F3864')); p.append(trun('  ')); rich(p, intro, True); out.append(p)
    if fig:
        from PIL import Image
        path = '%s/%s.png' % (figdir, fig)
        wpx = Image.open(path).width
        tmp = doc.add_paragraph(); r = tmp.add_run(); r.add_picture(path, width=Cm(min(15.5, wpx * 12.5 / 1750, 4.6 * wpx / Image.open(path).height)))
        p = self.shell('Q'); _jc(p); p.append(r._r); tmp._p.getparent().remove(tmp._p); out.append(p)
    for a in after:
        p = self.shell('Q'); _jc(p); rich(p, a, True); out.append(p)
    for k, t in parts:
        p = self.shell('Q'); p.append(trun('(%s) ' % k, True, 'C00000')); rich(p, t, True); out.append(p)
    s = self.shell('SOL'); s.append(trun('সমাধান :', True, '1F3864'))
    kn = s.find(w('pPr')).find(w('keepNext'))
    if kn is not None: kn.getparent().remove(kn)
    out.append(s)
    return out


Builder.qfig = qfig


def _ex_block(self, blk):
    out = []
    t = blk[1]
    if '|' in t:
        k, t = t.split('|', 1)
        p = self.shell('SUB'); p.append(trun('(%s) এর সমাধান' % k, True, 'C00000', 26)); out.append(p)
    p = self.shell('L')
    pp = p.find(w('pPr'))
    if pp.find(w('keepNext')) is None:
        kn = etree.Element(w('keepNext')); pp.find(w('pStyle')).addnext(kn)
    p.append(trun(' ')); rich(p, t, False, '1F3864'); out.append(p)
    return out


_old_block = Builder.block
Builder.block = lambda self, blk: _ex_block(self, blk) if blk[0] == 'EX' else _old_block(self, blk)


# ---------------- \ce{} chemical formulas, \text with m:nor, display lines
SUBS = {chr(0x2080 + i): str(i) for i in range(10)}
_orig_parse = parse


def ce_nodes(txt):
    out = []
    i = 0
    while i < len(txt):
        ch = txt[i]
        if ch in SUBS:
            j = i
            while j < len(txt) and txt[j] in SUBS: j += 1
            base = out.pop()
            out.append(('script', base, None, [('t', ''.join(SUBS[c] for c in txt[i:j]))])); i = j; continue
        if ch == '→':
            out.append(('t', '  →  ')); i += 1; continue
        if ch == '+':
            out.append(('t', ' + ')); i += 1; continue
        if ch == ' ': i += 1; continue
        out.append(('t', ch)); i += 1
    return out


def parse(s, i=0, stop=None):
    # pre-expand \ce{...} into a placeholder handled here
    if '\\ce{' in s and stop is None and i == 0:
        out = []
        pos = 0
        for mm in re.finditer(r'\\ce\{([^}]*)\}', s):
            if mm.start() > pos:
                out += _orig_parse(s[pos:mm.start()])[0]
            out += ce_nodes(mm.group(1)); pos = mm.end()
        if pos < len(s): out += _orig_parse(s[pos:])[0]
        return out, len(s)
    return _orig_parse(s, i, stop)


def mrun(text, plain, color, nor=False):
    r = etree.Element(m('r'))
    if plain:
        rp = etree.SubElement(r, m('rPr'))
        if nor: etree.SubElement(rp, m('nor'))
        else: etree.SubElement(rp, m('sty')).set(m('val'), 'p')
    wp = etree.SubElement(r, w('rPr'))
    f = etree.SubElement(wp, w('rFonts'))
    fn = 'Times New Roman' if nor else 'Cambria Math'
    for k in ('ascii', 'hAnsi', 'cs'): f.set(w(k), fn)
    if color: etree.SubElement(wp, w('color')).set(w('val'), color)
    t = etree.SubElement(r, m('t')); t.text = text; t.set(XS, 'preserve')
    return r


_emit0 = emit


def emit(nodes, parent, color):
    # text nodes -> normal-text runs (keep spaces, upright Times)
    buf = []
    for ix_, n in enumerate(nodes):
        if n[0] == 't':
            if buf: _emit0(buf, parent, color); buf = []
            parent.append(mrun(n[1], True, color, nor=True))
        elif n[0] == 'fn':
            if buf: _emit0(buf, parent, color); buf = []
            pv = nodes[ix_ - 1] if ix_ else None
            parent.append(mrun((chr(0x2009) if pv and pv[0] == 'c' and pv[1].isalpha() else '') + n[1], True, color))
        elif n[0] == 'det':
            if buf: _emit0(buf, parent, color); buf = []
            dd = etree.SubElement(parent, m('d')); dp = etree.SubElement(dd, m('dPr'))
            etree.SubElement(dp, m('begChr')).set(m('val'), '|'); etree.SubElement(dp, m('endChr')).set(m('val'), '|')
            mm = etree.SubElement(etree.SubElement(dd, m('e')), m('m'))
            mp = etree.SubElement(mm, m('mPr'))
            etree.SubElement(mp, m('cGpRule')).set(m('val'), '1')
            mc = etree.SubElement(etree.SubElement(mp, m('mcs')), m('mc')); mcp = etree.SubElement(mc, m('mcPr'))
            etree.SubElement(mcp, m('count')).set(m('val'), str(len(n[1][0])))
            etree.SubElement(mcp, m('mcJc')).set(m('val'), 'center')
            for row in n[1]:
                assert len(row) == len(n[1][0])
                mr = etree.SubElement(mm, m('mr'))
                for cell in row: emit(cell, etree.SubElement(mr, m('e')), color)
        elif n[0] in ('g', 'd', 'f', 'rad', 'script'):
            if buf: _emit0(buf, parent, color); buf = []
            if n[0] == 'g': emit(n[1], parent, color)
            elif n[0] == 'd':
                dd = etree.SubElement(parent, m('d')); emit(n[1], etree.SubElement(dd, m('e')), color)
            elif n[0] == 'f':
                f = etree.SubElement(parent, m('f'))
                emit(n[1], etree.SubElement(f, m('num')), color); emit(n[2], etree.SubElement(f, m('den')), color)
            elif n[0] == 'rad':
                _emit0([n], parent, color)
            else:
                b, sup, sub = n[1:]
                tag = 'sSubSup' if (sup and sub) else ('sSup' if sup else 'sSub')
                sx = etree.SubElement(parent, m(tag))
                emit([b], etree.SubElement(sx, m('e')), color)
                if sub is not None: emit(sub, etree.SubElement(sx, m('sub')), color)
                if sup is not None: emit(sup, etree.SubElement(sx, m('sup')), color)
        else:
            buf.append(n)
    if buf: _emit0(buf, parent, color)


def omath(tex, color=None):
    o = etree.Element(m('oMath'))
    nodes, _ = parse(tex)
    emit(nodes, o, color)
    return o


BN_RE = re.compile('[\u0980-\u09ff]')


def as_display(s):
    """if a line has no Bengali/highlight, merge into one math string (text parts -> \text{})"""
    if '$' not in s or BN_RE.search(s) or '[[' in s: return None
    parts = re.split(r'(\$[^$]*\$)', s)
    tex = ''
    for p in parts:
        if not p: continue
        if p.startswith('$'): tex += p[1:-1]
        else:
            if '{' in p or '}' in p: return None
            tex += '\\text{%s}' % p
    return tex


def _L_block(self, blk):
    tex = as_display(blk[1])
    if tex is None:
        return _block1(self, blk)
    p = self.shell('L')
    para = etree.SubElement(p, m('oMathPara'))
    pr = etree.SubElement(para, m('oMathParaPr'))
    etree.SubElement(pr, m('jc')).set(m('val'), 'center' if '\\ce{' in tex else 'left')
    para.append(omath(tex))
    return [p]


# make rich() use new omath (module-level name lookup)
_block1 = Builder.block
Builder.block = lambda self, blk: _L_block(self, blk) if blk[0] == 'L' else _block1(self, blk)


# ---------------- formula label line (bold, small space above, kept with next)
def _lb_block(self, blk):
    p = self.shell('L')
    pp = p.find(w('pPr'))
    pp.find(w('pStyle')).addnext(etree.Element(w('keepNext')))
    sp = pp.find(w('spacing'))
    if sp is None:
        sp = etree.SubElement(pp, w('spacing'))
    sp.set(w('before'), '100')
    p.append(trun(' ')); rich(p, blk[1], True, '1F3864')
    return [p]


_block2 = Builder.block
Builder.block = lambda self, blk: _lb_block(self, blk) if blk[0] == 'LB' else _block2(self, blk)
