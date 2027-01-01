# -*- coding: utf-8 -*-
"""Black/gold 16:9 lecture decks from the Ch7 graph sheet (gr.py).
usage: python build.py <blank|solution> <out.pptx> [adjust.json]
adjust.json: {"brk": {"<key>": [step indices that start a new slide]}, "dy": {"<slide no>": badge dy}}
"""
import sys, os, re, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "gr", "b"))
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
import omml2
from PIL import Image

MODE, OUT = sys.argv[1], sys.argv[2]
ADJ = json.load(open(sys.argv[3], encoding="utf-8")) if len(sys.argv) > 3 and os.path.exists(sys.argv[3]) else {}
BRK, DY = ADJ.get("brk", {}), ADJ.get("dy", {})
SOL = MODE == "solution"

import gr
D = gr.D
FIG = os.path.join(os.path.dirname(__file__), "figsrc", "fig")

GOLD, DIM, WHITE, BG, CARD, LINE = "FFC000", "BF9000", "FFFFFF", "000000", "161616", "3A3A3A"
BN, LAT = "Shonar Bangla", "Cambria"
W, H, M = 13.333, 7.5, 0.15
BOTTOM = H - 0.48
BND = lambda n: str(n).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))
Q_SZ, ST_SZ, OPT_SZ, TB_SZ = 24, 22, 22, 18

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
LAYOUT = prs.slide_layouts[6]
MATHS, NOTES, KEYS = [], [], []


# ---------------------------------------------------------------- text helpers
def rgb(h): return RGBColor.from_string(h)


def set_font(r, face, size, color, bold=True, bn=False):
    f = r.font
    f.size, f.bold = Pt(size), bold
    f.color.rgb = rgb(color)
    rPr = r._r.get_or_add_rPr()
    rPr.set("lang", "bn-BD" if bn else "en-US")
    for tag in ("a:latin", "a:cs"):
        e = rPr.find(qn(tag))
        if e is None:
            e = etree.SubElement(rPr, qn(tag))
        e.set("typeface", face)


def add_text_run(p, text, size, color, bold=True):
    # split Bengali / Latin
    for part in re.split(r"([A-Za-z][A-Za-z0-9 ().,'\-:]*[A-Za-z0-9).:]|[A-Za-z])", text):
        if not part:
            continue
        r = p.add_run()
        r.text = part
        latin = bool(re.search(r"[A-Za-z]", part))
        set_font(r, LAT if latin else BN, size, color, bold, bn=not latin)


def add_math_run(p, m, size, color):
    MATHS.append({"m": m, "c": color, "sz": int(size * 100)})
    r = p.add_run()
    r.text = f"⟦{len(MATHS) - 1}⟧"
    set_font(r, LAT, size, color)


def rich(p, s, size, color, hi=GOLD):
    """$math$, [[answer]] (inside math, gold), **bold** (outside math, gold)."""
    parts = s.split("$")
    for k, seg in enumerate(parts):
        if not seg:
            continue
        if k % 2:                                   # math
            for j, piece in enumerate(split_ans(seg)):
                if piece.strip():
                    add_math_run(p, piece, size, hi if j % 2 else color)
        else:
            for j, t in enumerate(seg.split("**")):
                if t:
                    add_text_run(p, t, size, hi if j % 2 else color)


def split_ans(seg):
    """'a=[[b]]c' -> ['a=', 'b', 'c'] (odd = answer). Falls back to whole-gold if braces would break."""
    if "[[" not in seg:
        return [seg]
    out, i = [], 0
    while True:
        a = seg.find("[[", i)
        if a < 0:
            out.append(seg[i:]); break
        j = seg.find("]]", a + 2)
        while seg.startswith("]]]", j):
            j += 1
        out += [seg[i:a], seg[a + 2:j]]
        i = j + 2
    ok = all(p.count("{") - p.count("\\{") == p.count("}") - p.count("\\}") for p in out)
    if not ok:
        return ["", seg.replace("[[", "").replace("]]", "")]
    return out


def textbox(s, x, y, w, h, paras, size, color, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.0, gap=4, name=None):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    bodyPr = tf._txBody.find(qn("a:bodyPr"))
    for e in list(bodyPr):
        bodyPr.remove(e)
    for k, para in enumerate(paras):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        p.space_after = Pt(gap)
        txt, sz_, col_ = para if isinstance(para, tuple) else (para, size, color)
        rich(p, txt, sz_, col_)
        if not re.sub(r"\$[^$]*\$", "", txt).replace("*", "").strip():   # math-only paragraph: keep it inline (left)
            r = p.add_run(); r.text = "\u00A0"; set_font(r, BN, sz_, col_, bn=True)
    if name:
        tb.name = name
    return tb


def rect(s, x, y, w, h, fill, line=None, r=0.08, name=None):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = min(0.5, r / min(w, h))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if name:
        sh.name = name
    return sh


# ---------------------------------------------------------------- size estimate (inches)
def em_math(m):
    m = omml2.linear(m)
    w = 0
    for ch in m:
        if ch in "=+−-⇒≤≥≠<>→×·≈∈": w += 1.0
        elif ch in " \u2009": w += 0.25
        elif ch in "()[]{}|,.;:": w += 0.35
        elif "\u0980" <= ch <= "\u09ff": w += 0.5
        else: w += 0.58
    return w


def frac_shrink(m):
    # a fraction is laid out stacked: count only the wider half
    while True:
        mm = re.search(r"\\frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}", m)
        if not mm:
            return m
        a, b = mm.group(1), mm.group(2)
        m = m[:mm.start()] + "{" + (a if len(a) >= len(b) else b) + "}" + m[mm.end():]


def em_text(t):
    w = 0
    for ch in t:
        if "\u0980" <= ch <= "\u09ff":
            w += 0 if ch in "\u09be\u09bf\u09c0\u09c1\u09c2\u09c3\u09c7\u09c8\u09cb\u09cc\u09cd\u0981\u0982\u0983\u09bc" else 0.62
        elif ch == " ": w += 0.28
        else: w += 0.52
    return w


def width_in(s, size):
    em = 0
    for k, seg in enumerate(s.replace("[[", "").replace("]]", "").replace("**", "").split("$")):
        em += em_math(frac_shrink(seg)) if k % 2 else em_text(seg)
    return em * size / 72


def para_h(s, size, width):
    lines = max(1, math.ceil(width_in(s, size) / (width * 0.97)))
    tall = 1.0
    if "\\frac" in s:
        tall = 1.75 if re.search(r"\\frac\{[^$]*\\frac", s) else 1.55
    elif "\\sqrt" in s or "^{" in s:
        tall = 1.15
    return lines * size / 72 * 1.22 * tall + 4 / 72


def paras_h(ps, size, width):
    return sum(para_h(p if isinstance(p, str) else p[0], p[1] if isinstance(p, tuple) else size, width) for p in ps)


# ---------------------------------------------------------------- slide parts
PAGE = [0]


def new_slide(key=None):
    s = prs.slides.add_slide(LAYOUT)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(BG)
    PAGE[0] += 1
    tb = s.shapes.add_textbox(Inches(M), Inches(H - 0.34), Inches(7), Inches(0.28))
    tf = tb.text_frame; tf.margin_left = tf.margin_top = tf.margin_bottom = 0
    r = tf.paragraphs[0].add_run(); r.text = "Mahi Alam Dipu  |  RUET, CSE  |  MAD's Academic Care"
    set_font(r, LAT, 11, DIM, bold=False)
    tb.name = "Footer"
    tb = s.shapes.add_textbox(Inches(W - M - 0.8), Inches(H - 0.34), Inches(0.8), Inches(0.28))
    tf = tb.text_frame; tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    r = p.add_run(); r.text = str(PAGE[0]); set_font(r, LAT, 11, GOLD)
    tb.name = "Page number"
    NOTES.append("")
    KEYS.append(key)
    return s


def badge(s, label):
    w = 0.62 if len(label) <= 2 else 0.35 + 0.2 * len(label)
    dy = DY.get(str(PAGE[0]), 0)
    sh = rect(s, M, M + 0.02 + dy, w, 0.52, GOLD, r=0.1, name="Q number")
    tf = sh.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; set_font(r, BN, 24, BG, bn=True)
    return M + w + 0.15


def heading(s, text, y, x=M):
    tb = textbox(s, x, y, W - x - M, 0.5, [text], 24, GOLD, name="Heading")
    for r in tb.text_frame.paragraphs[0].runs:
        r.font.underline = True
    return y + 0.62


def divider(tag, title, sub=None):
    s = new_slide()
    sh = rect(s, (W - 7.6) / 2, 2.0, 7.6, 1.1, GOLD, r=0.12, name="Section")
    tf = sh.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    add_text_run(p, tag, 46, BG)
    textbox(s, M, 3.45, W - 2 * M, 1.2, [title], 40, GOLD, align=PP_ALIGN.CENTER)
    if sub:
        textbox(s, M, 4.75, W - 2 * M, 0.9, [sub], 30, WHITE, align=PP_ALIGN.CENTER)


def subdivider(title):
    s = new_slide()
    textbox(s, M, 3.0, W - 2 * M, 1.2, [title], 40, GOLD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def table(s, rows, cols, x, y, wmax, size=TB_SZ, head=True):
    tot = sum(cols)
    ws = [c / tot * wmax for c in cols]
    y0 = y
    for ri, row in enumerate(rows):
        rh = 0.5
        for ci, cell in enumerate(row):
            need = para_h(cell, size, ws[ci] - 0.12) * (1.25 if '\\frac' in cell else 1) + 0.14 if cell else 0.5
            rh = max(rh, need)
        cx = x
        for ci, cell in enumerate(row):
            first = (ri == 0 and head) or ci == 0
            sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(y), Inches(ws[ci]), Inches(rh))
            sh.fill.solid(); sh.fill.fore_color.rgb = rgb("1E1E1E" if first else BG)
            sh.line.color.rgb = rgb(LINE); sh.line.width = Pt(1); sh.shadow.inherit = False
            if cell:
                textbox(s, cx + 0.06, y, ws[ci] - 0.12, rh, [cell], size, GOLD if first else WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            cx += ws[ci]
        y += rh
    return y


def table_h(rows, cols, wmax, size=TB_SZ):
    tot = sum(cols); ws = [c / tot * wmax for c in cols]
    return sum(max([0.5] + [para_h(c, size, ws[i] - 0.12) * (1.25 if '\\frac' in c else 1) + 0.14 for i, c in enumerate(r) if c]) for r in rows)


def image(s, name, x, y, wmax, hmax):
    f = os.path.join(FIG, name + ".png")
    iw, ih = Image.open(f).size
    w = min(wmax, hmax * iw / ih); h = w * ih / iw
    s.shapes.add_picture(f, Inches(x + (wmax - w) / 2), Inches(y), Inches(w), Inches(h))
    return y + h


def img_h(name, wmax):
    iw, ih = Image.open(os.path.join(FIG, name + ".png")).size
    return wmax * ih / iw


# ---------------------------------------------------------------- MCQ parsing
OPT_RE = re.compile(r"\s{2,}\(([a-d])\)\s+")


def split_q(q):
    parts = OPT_RE.split(q)
    if len(parts) == 9:
        return parts[0].strip(), [parts[i + 1].strip() for i in range(1, 9, 2)]
    return q, None


def answer_letter(lines):
    for l in lines:
        m = re.search(r"\*\*\(([a-d])\)\*\*", l)
        if m:
            return "abcd".index(m.group(1))
    return -1


def opt_len(o):
    return width_in(o, OPT_SZ)


def options(s, opts, x, y, w, hi=-1):
    longest = max(opt_len(o) for o in opts) + 0.7
    cols = 4 if longest <= (w - 0.42) / 4 - 0.2 else 2 if longest <= (w - 0.14) / 2 - 0.2 else 1
    frac = any("\\frac" in o for o in opts)
    rh = 0.95 if frac else 0.62
    gap = 0.14
    cw = (w - gap * (cols - 1)) / cols
    for k, o in enumerate(opts):
        r_, c_ = divmod(k, cols)
        bx, by = x + c_ * (cw + gap), y + r_ * (rh + 0.1)
        rh_k = rh
        if cols == 1:
            rh_k = max(rh, para_h(o, OPT_SZ, cw - 0.9) + 0.12)
        on = k == hi
        rect(s, bx, by, cw, rh_k, GOLD if on else CARD, GOLD if on else LINE, name=f"Card {'ABCD'[k]}")
        tb = s.shapes.add_textbox(Inches(bx + 0.15), Inches(by), Inches(cw - 0.25), Inches(rh_k))
        tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        r = p.add_run(); r.text = f"({'ABCD'[k]})  "; set_font(r, LAT, OPT_SZ, BG if on else WHITE)
        rich(p, o, OPT_SZ, BG if on else GOLD, hi=BG if on else GOLD)
        if cols == 1:
            y_next = by + rh_k + 0.1
    rows = math.ceil(len(opts) / cols)
    if cols == 1:
        return y_next - 0.1
    return y + rows * rh + (rows - 1) * 0.1


def options_h(opts, w):
    longest = max(opt_len(o) for o in opts) + 0.7
    cols = 4 if longest <= (w - 0.42) / 4 - 0.2 else 2 if longest <= (w - 0.14) / 2 - 0.2 else 1
    rh = 0.95 if any("\\frac" in o for o in opts) else 0.62
    if cols == 1:
        cw = w
        return sum(max(rh, para_h(o, OPT_SZ, cw - 0.9) + 0.12) + 0.1 for o in opts) - 0.1
    rows = math.ceil(4 / cols)
    return rows * rh + (rows - 1) * 0.1


# ---------------------------------------------------------------- question / solution slides
def plain(s):
    return omml2.linear(s.replace("[[", "").replace("]]", "").replace("**", "").replace("$", ""))


def question_block(s, label, q, src, hi=-1):
    tx = badge(s, label)
    stem, opts = split_q(q)
    paras = [stem + (f"  ‹{src}›" if src else "")]
    tb = textbox(s, tx, M, W - M - tx, 1.5, [], Q_SZ, GOLD, name="Question")
    p = tb.text_frame.paragraphs[0]; p.line_spacing = 1.0
    rich(p, stem, Q_SZ, GOLD)
    if src:
        add_text_run(p, "  [" + src + "]", 16, DIM, bold=False)
    y = M + para_h(stem + "  [" + src + "]" if src else stem, Q_SZ, W - M - tx) + 0.12
    if opts:
        y = options(s, opts, tx, y, W - M - tx, hi) + 0.05
    return tx, y + 0.12


def solve_slide(label, key, q, src, lines, attach):
    stem, opts = split_q(q)
    hi = answer_letter(lines) if SOL else -1
    s = new_slide(key)
    tx, y = question_block(s, label, q, src, hi)
    ans = [re.sub(r"\$|\[\[|\]\]", "", a) for l in lines for a in re.findall(r"\[\[(.*?)\]\]", l)]
    NOTES[-1] = "উত্তর: " + ("(" + "ABCD"[answer_letter(lines)] + ") " if answer_letter(lines) >= 0 else "") + "; ".join(omml2.linear(a) for a in ans)
    if not SOL:
        return
    width = W - M - tx
    cont = [False]

    def fresh():
        nonlocal s, y
        s = new_slide(key)
        x0 = badge(s, label)
        textbox(s, x0, M + 0.04, 5, 0.5, ["সমাধান (চলমান)"], 22, GOLD)
        y = M + 0.75

    if lines:
        textbox(s, tx, y, 2.6, 0.45, ["সমাধান:"], 22, GOLD).text_frame.paragraphs[0].runs[0].font.underline = True
        y += 0.52
        breaks = set(BRK.get(key, []))
        chunk = []
        for k, l in enumerate(lines):
            h = para_h(l, ST_SZ, width)
            if chunk and (k in breaks or y + paras_h(chunk, ST_SZ, width) + h > BOTTOM):
                textbox(s, tx, y, width, paras_h(chunk, ST_SZ, width), chunk, ST_SZ, WHITE, name="Steps")
                fresh()
                chunk = []
            chunk.append(l)
        hh = paras_h(chunk, ST_SZ, width)
        textbox(s, tx, y, width, hh, chunk, ST_SZ, WHITE, name="Steps")
        y += hh + 0.1
    for a in attach:
        kind = a[0]
        if kind == "TABW":
            th = table_h(a[2], a[1], width)
            if y + th > BOTTOM:
                fresh()
            y = table(s, a[2], a[1], tx, y, width) + 0.15
        elif kind in ("IMG", "IMGF"):
            name = a[1]
            need = min(img_h(name, width), BOTTOM - M - 0.75)
            if y + max(2.6, min(need, 3.4)) > BOTTOM:
                fresh()
            y = image(s, name, tx, y, width, min(BOTTOM - y, 5.6)) + 0.12
        elif kind == "PRF":
            for l in a[3]:
                hh = para_h(l, ST_SZ, width)
                if y + hh > BOTTOM:
                    fresh()
                textbox(s, tx, y, width, hh, [l], ST_SZ, WHITE, name="Note")
                y += hh


# ---------------------------------------------------------------- concept slides
def concept(items, key):
    s = new_slide(key)
    y = M + 0.05
    width = W - 2 * M
    head = None

    def fresh():
        nonlocal s, y
        s = new_slide(key)
        y = M + 0.05
        if head:
            y = heading(s, head + "  (চলমান)", y)

    def flow(lines):
        nonlocal y
        chunk, y0 = [], y
        for l in lines:
            h = para_h(l, ST_SZ, width)
            if y0 + paras_h(chunk, ST_SZ, width) + h > BOTTOM:
                if chunk:
                    textbox(s, M, y0, width, paras_h(chunk, ST_SZ, width), chunk, ST_SZ, WHITE)
                fresh(); chunk, y0 = [], y
            chunk.append(l)
        if chunk:
            hh = paras_h(chunk, ST_SZ, width)
            textbox(s, M, y0, width, hh, chunk, ST_SZ, WHITE)
            y = y0 + hh + 0.1

    for it in items:
        k = it[0]
        if k == "C":
            if y > M + 0.1 and y + 2.4 > BOTTOM:
                head = None
                fresh()
            head = it[1]
            y = heading(s, it[1], y)
        elif k == "DEF":
            ps = [f"**{a}:**  {b}" for a, b in it[1]]
            hh = paras_h(ps, ST_SZ, width)
            if y + hh > BOTTOM: fresh()
            textbox(s, M, y, width, hh, ps, ST_SZ, WHITE); y += hh + 0.1
        elif k == "PRF":
            flow(it[3])
        elif k in ("TABW", "REC"):
            rows = it[2] if k == "TABW" else it[1]
            cols = it[1] if k == "TABW" else [1] * len(rows[0])
            if k == "REC":
                cols = [1, 2.6] if len(rows[0]) == 2 else [1] * len(rows[0])
            th = table_h(rows, cols, width)
            if y + th > BOTTOM: fresh()
            y = table(s, rows, cols, M, y, width, head=True) + 0.15
        elif k in ("IMG", "IMGF"):
            need = img_h(it[1], width)
            if y + min(need, 3.0) > BOTTOM: fresh()
            y = image(s, it[1], M, y, width, min(BOTTOM - y, 5.4)) + 0.12
        elif k == "P":
            ps = [f"**{BND(i + 1)}.**  {q}" + (f"      **উত্তর:** ${a[1:-1]}$" if SOL and a.startswith("$") and a.endswith("$") and a.count("$") == 2 else (f"      **উত্তর:** {a}" if SOL else ""))
                  for i, (q, a) in enumerate(it[1])]
            y = heading(s, "নিজে করো", y) if y < M + 0.1 else heading(s, "নিজে করো", y)
            for l in ps:
                hh = para_h(l, ST_SZ, width)
                if y + hh > BOTTOM: fresh()
                textbox(s, M, y, width, hh, [l], ST_SZ, WHITE); y += hh + 0.06


# ---------------------------------------------------------------- walk the sheet
def title_slide():
    s = new_slide()
    sh = rect(s, (W - 8.4) / 2, 1.35, 8.4, 1.0, GOLD, r=0.12, name="Tag")
    tf = sh.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    add_text_run(p, "Higher Math 1st Paper  |  Chapter 7", 34, BG)
    textbox(s, M, 2.75, W - 2 * M, 1.3, ["ত্রিকোণমিতিক ফাংশনের লেখচিত্র"], 56, GOLD, align=PP_ALIGN.CENTER)
    textbox(s, M, 4.15, W - 2 * M, 0.9, ["ডোমেন, রেঞ্জ, পর্যায় ও লেখচিত্র" + ("  —  সমাধান" if SOL else "")], 36, WHITE, align=PP_ALIGN.CENTER)


title_slide()
t = 0; n = 0
i = 0
while i < len(D):
    d = D[i]
    k = d[0]
    if k == "H":
        t += 1; n = 0
        tag, _, title = d[1].partition(" : ")
        divider(tag, title)
        i += 1
    elif k == "X":
        n += 1
        label = f"{BND(t)}.{BND(n)}"
        attach = []
        if len(d) > 4 and d[4]:
            attach.append(("IMG", d[4]))
        j = i + 1
        while j < len(D) and D[j][0] not in ("X", "H", "C", "P"):
            attach.append(D[j]); j += 1
        solve_slide(label, f"X{t}.{n}", d[1], d[2], d[3], attach)
        i = j
    else:
        # concept run: C plus following non-X items (a C directly followed by X becomes a sub-divider)
        j = i
        items = []
        while j < len(D) and D[j][0] not in ("X", "H"):
            if D[j][0] == "C" and items and items[-1][0] != "C" and j + 1 < len(D) and D[j + 1][0] == "X":
                break
            items.append(D[j]); j += 1
        if all(x[0] == "C" for x in items):
            for x in items:
                subdivider(x[1])
        else:
            concept(items, f"K{i}")
        i = j

prs.save(OUT)
omml2.convert(OUT, MATHS)
# speaker notes (answers) are added after conversion through python-pptx again
p2 = Presentation(OUT)
for s, note in zip(p2.slides, NOTES):
    if note:
        s.notes_slide.notes_text_frame.text = note
p2.save(OUT)
json.dump({"keys": KEYS, "notes": NOTES}, open(OUT + ".meta.json", "w", encoding="utf-8"), ensure_ascii=False)
print("slides", len(prs.slides), "equations", len(MATHS))
