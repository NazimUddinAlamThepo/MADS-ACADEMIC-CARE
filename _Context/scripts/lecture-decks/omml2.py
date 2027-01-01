"""Sheet math markup -> native Office Math (OMML) inside a python-pptx deck.

Marker runs whose text is ⟦i⟧ are replaced by equations MATHS[i] = {m, c, sz}.
Supported markup (the lecture-sheet dialect):
  \\frac{a}{b}  \\sqrt{a}  x^{..}  x_{..}  ( ) auto-sized  \\left \\right (dropped)  \\{ \\}
  \\le \\ge \\ne \\approx \\to  \\,  \\text{বাংলা}
  sin cos tan cot sec cosec ln log written as plain words (sinx, cos^{2}x, sin\\left(..\\right))
"""
import re, zipfile, shutil
from xml.sax.saxutils import escape

A14 = "http://schemas.microsoft.com/office/drawing/2010/main"
MNS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
GREEK_ITALIC = set("αβγδεθλμφψω")
FUNCS = ("cosec", "sin", "cos", "tan", "cot", "sec", "ln", "log")
LB, RB = "\ue000", "\ue001"           # literal braces

st = {"frac": 0, "sup": 0, "c": "FFC000", "sz": 2400}


def prep(s):
    s = s.replace("\\{", LB).replace("\\}", RB)
    s = s.replace("\\left", "").replace("\\right", "")
    s = s.replace("\\,", "\u2009")
    for a, b in (("\\le", "≤"), ("\\ge", "≥"), ("\\ne", "≠"), ("\\approx", "≈"), ("\\to", "→"), ("\\,", "\u2009")):
        s = re.sub(re.escape(a) + r"(?![a-zA-Z])", b, s)
    s = re.sub(r"(?<![A-Za-z\\])(cosec|sin|cos|tan|cot|sec|ln|log)", r"\\\1 ", s)
    return s


def arpr(italic, bn=False):
    sz = st["sz"]
    if st["sup"]:
        sz = int(sz * 0.8)
    elif st["frac"]:
        sz = int(sz * 1.1)
    face = "Shonar Bangla" if bn else "Cambria Math"
    extra = '<a:cs typeface="Shonar Bangla"/>' if bn else ""
    return (f'<a:rPr lang="{"bn-BD" if bn else "en-US"}" sz="{sz}" b="1" i="{1 if italic else 0}"><a:solidFill><a:srgbClr val="{st["c"]}"/></a:solidFill>'
            f'<a:latin typeface="{face}"/>{extra}</a:rPr>')


def ctrl():
    return f"<m:ctrlPr>{arpr(True)}</m:ctrlPr>"


def run(text, italic):
    sty = "bi" if italic else "b"
    return f'<m:r><m:rPr><m:sty m:val="{sty}"/></m:rPr>{arpr(italic)}<m:t>{escape(text)}</m:t></m:r>'


def textrun(text):
    return f'<m:r><m:rPr><m:nor/></m:rPr>{arpr(False, True)}<m:t xml:space="preserve">{escape(text)}</m:t></m:r>'


def is_var(c):
    return (c.isascii() and c.isalpha()) or c in GREEK_ITALIC


def braced(s, i):
    assert s[i] == "{", (s, i)
    depth, j = 0, i
    while True:
        if s[j] == "{": depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0: return s[i + 1:j], j + 1
        j += 1


def seq(s):
    out, i = [], 0
    while i < len(s):
        x, i = atom(s, i)
        if x: out.append(x)
    return "".join(out)


def scripts(s, i, x):
    while i < len(s) and s[i] in "^_":
        kind = s[i]
        if s[i + 1] == "{":
            sub, i = braced(s, i + 1)
        else:
            sub, i = s[i + 1], i + 2
        st["sup"] += 1
        sx = seq(sub)
        st["sup"] -= 1
        if kind == "^":
            x = f"<m:sSup><m:sSupPr>{ctrl()}</m:sSupPr><m:e>{x}</m:e><m:sup>{sx}</m:sup></m:sSup>"
        else:
            x = f"<m:sSub><m:sSubPr>{ctrl()}</m:sSubPr><m:e>{x}</m:e><m:sub>{sx}</m:sub></m:sSub>"
    return x, i


def atom(s, i):
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    c = s[i]
    if c == "\\":
        m = re.match(r"\\([a-zA-Z]+)", s[i:])
        cmd = m.group(1); i += len(m.group(0))
        if cmd == "frac":
            a, i = braced(s, i); b, i = braced(s, i)
            st["frac"] += 1
            x = f"<m:f><m:fPr>{ctrl()}</m:fPr><m:num>{seq(a)}</m:num><m:den>{seq(b)}</m:den></m:f>"
            st["frac"] -= 1
        elif cmd == "sqrt":
            a, i = braced(s, i)
            x = f'<m:rad><m:radPr><m:degHide m:val="1"/>{ctrl()}</m:radPr><m:deg/><m:e>{seq(a)}</m:e></m:rad>'
        elif cmd == "text":
            a, i = braced(s, i)
            x = textrun(a)
        elif cmd in FUNCS:
            name = run(cmd, False)
            while i < len(s) and s[i] == " ":
                i += 1
            name, i = scripts(s, i, name)
            arg, i = func_arg(s, i)
            if not arg:
                return name, i
            x = f"<m:func><m:funcPr>{ctrl()}</m:funcPr><m:fName>{name}</m:fName><m:e>{arg}</m:e></m:func>"
            return x, i
        else:
            raise ValueError(f"unknown command \\{cmd} in {s!r}")
    elif c == "{":
        a, i = braced(s, i)
        x = seq(a)
    elif c == "(":
        depth, j = 0, i
        while j < len(s):
            if s[j] == "(": depth += 1
            elif s[j] == ")":
                depth -= 1
                if depth == 0: break
            j += 1
        if j >= len(s):                     # unmatched '(' (interval like (−1, 1]) -> literal
            x = run("(", False); i += 1
        else:
            x = f"<m:d><m:dPr>{ctrl()}</m:dPr><m:e>{seq(s[i + 1:j])}</m:e></m:d>"
            i = j + 1
    elif c in (LB, RB):
        x = run("{" if c == LB else "}", False); i += 1
    elif is_var(c):
        x = run(c, True); i += 1
    elif c.isdigit():
        j = i
        while j < len(s) and (s[j].isdigit() or s[j] == "."): j += 1
        x = run(s[i:j], False); i = j
    elif "\u0980" <= c <= "\u09ff":
        j = i
        while j < len(s) and ("\u0980" <= s[j] <= "\u09ff" or s[j] in ". "): j += 1
        x = textrun(s[i:j]); i = j
    else:
        x = run(c, False); i += 1
    return scripts(s, i, x)


def func_arg(s, i):
    while i < len(s) and s[i] == " ":
        i += 1
    if i < len(s) and (s[i].isdigit() or is_var(s[i])):
        j = i
        while j < len(s) and (s[j].isdigit() or is_var(s[j]) or s[j] == "°"): j += 1
        x = seq(s[i:j])
        return x, j
    if i < len(s) and s[i] in "({\\":
        return atom(s, i)
    return "", i


def linear(s):
    s = s.replace("\\{", "{").replace("\\}", "}").replace("\\left", "").replace("\\right", "")
    for _ in range(4):
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", s)
        s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
    for a, b in (("\\le", "≤"), ("\\ge", "≥"), ("\\ne", "≠"), ("\\approx", "≈"), ("\\to", "→"), ("\\,", " ")):
        s = s.replace(a, b)
    s = re.sub(r"\^\{([^{}]*)\}", r"^\1", s)
    return re.sub(r"_\{([^{}]*)\}", r"\1", s)


def equation(e):
    st["c"], st["sz"] = e["c"], e["sz"]
    return f"<a14:m><m:oMath>{seq(prep(e['m']))}</m:oMath></a14:m>"


RUN_RE = re.compile(r"<a:r>(<a:rPr(?:(?!<a:r>|</a:r>).)*?)<a:t>⟦(\d+)⟧</a:t></a:r>", re.S)
SP_RE = re.compile(r"<p:sp>(?:(?!</p:sp>).)*?⟦\d+⟧.*?</p:sp>", re.S)


def convert_shape(sp, MATHS):
    choice = RUN_RE.sub(lambda m: equation(MATHS[int(m.group(2))]), sp)
    fallback = RUN_RE.sub(lambda m: f"<a:r>{m.group(1)}<a:t>{escape(linear(MATHS[int(m.group(2))]['m']))}</a:t></a:r>", sp)
    return (f'<mc:AlternateContent xmlns:mc="{MC}"><mc:Choice xmlns:a14="{A14}" Requires="a14">{choice}</mc:Choice>'
            f"<mc:Fallback>{fallback}</mc:Fallback></mc:AlternateContent>")


def convert(deck, MATHS):
    tmp = deck + ".tmp"
    with zipfile.ZipFile(deck) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                x = data.decode("utf-8")
                if "⟦" in x:
                    x = SP_RE.sub(lambda m: convert_shape(m.group(0), MATHS), x)
                    x = x.replace("<p:sld ", f'<p:sld xmlns:m="{MNS}" ', 1)
                data = x.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, deck)
