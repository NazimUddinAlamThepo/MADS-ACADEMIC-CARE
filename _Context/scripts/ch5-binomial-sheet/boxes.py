# -*- coding: utf-8 -*-
"""Colourful boxed formula groups."""
from lxml import etree
from engine import w

PAL = [  # fill, border, label colour
    ('DEEBF7', '2E75B6', '1F4E79'),   # blue
    ('E2F0D9', '70AD47', '385723'),   # green
    ('FBE5D6', 'ED7D31', '843C0C'),   # orange
    ('EADCF4', '7030A0', '4B2366'),   # purple
    ('D9F2F2', '1F9E9E', '0E5A5A'),   # teal
]
NOTE = ('FFF2CC', 'BF9000', '7F6000')


def group(F):
    """turn a formula list into [('BOX', colour, [blocks]), ...]; SH passes through"""
    out, cur, k = [], None, 0
    for b in F:
        if b[0] in ('SH', 'IMG'):
            cur = None; out.append(b); continue
        if b[0] == 'N':
            cur = None; out.append(('BOX', NOTE, [b])); continue
        starts = b[0] == 'LB' or (b[0] == 'L' and '$' not in b[1])
        if cur is None or (starts and '$' in cur[2][-1][1] and cur[2][-1][0] != 'LB') or b[0] == 'LB':
            cur = ('BOX', PAL[k % len(PAL)], []); k += 1; out.append(cur)
        cur[2].append(b)
    return out


def _after(pp, names):
    last = None
    for c in pp:
        if etree.QName(c).localname in names: last = c
    return last


def _el(tag, parent=None, **attrs):
    e = etree.Element(w(tag)) if parent is None else etree.SubElement(parent, w(tag))
    for k, v in attrs.items(): e.set(w(k), v)
    return e


def style(paras, colour):
    """wrap the paragraphs in a one-cell coloured table; returns the table element"""
    fill, border, lab = colour
    tbl = _el('tbl'); tp = _el('tblPr', tbl)
    _el('tblW', tp, w='5000', type='pct')
    _el('jc', tp, val='center')
    bd = _el('tblBorders', tp)
    for side in ('top', 'left', 'bottom', 'right'):
        _el(side, bd, val='single', sz='12', space='0', color=border)
    _el('shd', tp, val='clear', color='auto', fill=fill)
    cm = _el('tblCellMar', tp)
    for side, v in (('top', '50'), ('left', '140'), ('bottom', '70'), ('right', '140')):
        _el(side, cm, w=v, type='dxa')
    _el('tblLayout', tp, type='fixed')
    g = _el('tblGrid', tbl); _el('gridCol', g, w='10998')
    tr = _el('tr', tbl); trp = _el('trPr', tr); _el('cantSplit', trp)
    tc = _el('tc', tr); tcp = _el('tcPr', tc); _el('tcW', tcp, w='5000', type='pct')
    _el('shd', tcp, val='clear', color='auto', fill=fill)
    for k, p in enumerate(paras):
        pp = p.find(w('pPr'))
        for tag in ('pBdr', 'shd', 'keepNext', 'pageBreakBefore'):
            o = pp.find(w(tag))
            if o is not None: pp.remove(o)
        sp = pp.find(w('spacing'))
        if sp is not None:
            sp.set(w('before'), '0' if k == 0 else sp.get(w('before'), '0') if p.get('_lb') == '1' else '0')
            sp.set(w('after'), '0')
        ind = pp.find(w('ind'))
        if ind is not None:
            for a in list(ind.attrib): del ind.attrib[a]
            ind.set(w('left'), '0'); ind.set(w('firstLine'), '0')
        if p.get('_lb') == '1':
            for r in p.iter(w('r')):
                rp = r.find(w('rPr'))
                if rp is None: continue
                c = rp.find(w('color'))
                if c is None: c = etree.SubElement(rp, w('color'))
                c.set(w('val'), lab)
            del p.attrib['_lb']
        M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
        for op in p.iter(M + 'oMathPara'):
            opp = op.find(M + 'oMathParaPr')
            if opp is None:
                opp = etree.Element(M + 'oMathParaPr'); op.insert(0, opp)
            jc = opp.find(M + 'jc')
            if jc is None: jc = etree.SubElement(opp, M + 'jc')
            jc.set(M + 'val', 'center')
        tc.append(p)
    return tbl


def spacer(B):
    p = B.shell('L')
    pp = p.find(w('pPr'))
    sp = pp.find(w('spacing'))
    if sp is None: sp = etree.SubElement(pp, w('spacing'))
    sp.set(w('before'), '0'); sp.set(w('after'), '0'); sp.set(w('line'), '100'); sp.set(w('lineRule'), 'exact')
    return p


def render(B, items):
    """returns paragraphs for a grouped formula list (non-SH items only; SH/IMG handled by caller)"""
    out = []
    first = True
    for it in items:
        if not first: out.append(spacer(B))
        first = False
        paras = []
        for b in it[2]:
            ps = B.block(b)
            if b[0] == 'LB':
                for p in ps: p.set('_lb', '1')
            paras += ps
        out.append(style(paras, it[1]))
    return out
