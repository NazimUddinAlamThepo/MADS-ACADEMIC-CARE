"""Replace ⟦i⟧ marker runs in a pptxgenjs deck with native Office Math (OMML) equations.

Markup per math segment:
  letters -> bold italic variables (Greek too, except π); digits/operators upright
  x^2, x^{...}        superscript on the previous atom
  ( ... )             auto-sized parentheses (an unmatched ')' is literal, for intervals like [0, ∞) )
  \\frac{a}{b}         stacked fraction
  \\sqrt{..}           square root
  \\vec{a} \\hat{ı}     arrow / hat accents
  \\mat{a & b ; c & d} matrix in parentheses (';' separates rows)
  \\int{..}            integral of the braced expression
  \\lim{x→1}           lim with subscript, applied to the next atom
  \\sin \\cos \\tan \\ln  upright function names applied to the next atom
Shapes holding math are wrapped in mc:AlternateContent (a14 choice + plain-text fallback), as PowerPoint does.
"""
import json, re, sys, zipfile, shutil
from xml.sax.saxutils import escape

deck, mathfile = sys.argv[1], sys.argv[2]
MATHS = json.load(open(mathfile, encoding="utf-8"))
GOLD, SZ, FRAC_SZ = "FFC000", 3000, 3600
A14 = "http://schemas.microsoft.com/office/drawing/2010/main"
MNS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
GREEK_ITALIC = set("αβγδεθλμφψω")
FUNCS = ("sin", "cos", "tan", "cot", "sec", "ln", "log")

state = {"frac": 0, "sup": 0}


def arpr(italic):
    sz = FRAC_SZ if (state["frac"] and not state["sup"]) else SZ
    return (f'<a:rPr lang="en-US" sz="{sz}" b="1" i="{1 if italic else 0}"><a:solidFill><a:srgbClr val="{GOLD}"/></a:solidFill>'
            f'<a:latin typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/></a:rPr>')


def ctrl():
    return f"<m:ctrlPr>{arpr(True)}</m:ctrlPr>"


def run(text, italic):
    sty = "bi" if italic else "b"
    return f'<m:r><m:rPr><m:sty m:val="{sty}"/></m:rPr>{arpr(italic)}<m:t>{escape(text)}</m:t></m:r>'


def is_var(c):
    return (c.isascii() and c.isalpha()) or c in GREEK_ITALIC or c in "ıȷ"


def braced(s, i):
    """s[i] == '{' -> (inner text, index after matching '}')."""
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


def atom(s, i):
    """Parse one element starting at i (with any trailing ^superscript). Returns (xml, next index)."""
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
            state["frac"] += 1
            x = f"<m:f><m:fPr>{ctrl()}</m:fPr><m:num>{seq(a)}</m:num><m:den>{seq(b)}</m:den></m:f>"
            state["frac"] -= 1
        elif cmd == "sqrt":
            a, i = braced(s, i)
            x = f'<m:rad><m:radPr><m:degHide m:val="1"/>{ctrl()}</m:radPr><m:deg/><m:e>{seq(a)}</m:e></m:rad>'
        elif cmd in ("vec", "hat"):
            a, i = braced(s, i)
            ch = "\u20d7" if cmd == "vec" else "\u0302"
            x = f'<m:acc><m:accPr><m:chr m:val="{ch}"/>{ctrl()}</m:accPr><m:e>{seq(a)}</m:e></m:acc>'
        elif cmd == "mat":
            a, i = braced(s, i)
            rows = [[seq(cell.strip()) for cell in r.split("&")] for r in a.split(";")]
            n = len(rows[0])
            mr = "".join("<m:mr>" + "".join(f"<m:e>{c}</m:e>" for c in r) + "</m:mr>" for r in rows)
            x = (f'<m:d><m:dPr>{ctrl()}</m:dPr><m:e><m:m><m:mPr><m:mcs><m:mc><m:mcPr><m:count m:val="{n}"/>'
                 f'<m:mcJc m:val="center"/></m:mcPr></m:mc></m:mcs>{ctrl()}</m:mPr>{mr}</m:m></m:e></m:d>')
        elif cmd == "int":
            a, i = braced(s, i)
            x = (f'<m:nary><m:naryPr><m:chr m:val="∫"/><m:limLoc m:val="subSup"/><m:subHide m:val="1"/>'
                 f'<m:supHide m:val="1"/>{ctrl()}</m:naryPr><m:sub/><m:sup/><m:e>{seq(a)}</m:e></m:nary>')
        elif cmd == "lim":
            a, i = braced(s, i)
            arg, i = atom(s, i)
            name = f'<m:limLow><m:limLowPr>{ctrl()}</m:limLowPr><m:e>{run("lim", False)}</m:e><m:lim>{seq(a)}</m:lim></m:limLow>'
            x = f"<m:func><m:funcPr>{ctrl()}</m:funcPr><m:fName>{name}</m:fName><m:e>{arg}</m:e></m:func>"
        elif cmd in FUNCS:
            arg, i = func_arg(s, i)
            x = f"<m:func><m:funcPr>{ctrl()}</m:funcPr><m:fName>{run(cmd, False)}</m:fName><m:e>{arg}</m:e></m:func>"
        else:
            raise ValueError(f"unknown command \\{cmd} in {s!r}")
    elif c == "(":
        depth, j = 0, i
        while True:
            if s[j] == "(": depth += 1
            elif s[j] == ")":
                depth -= 1
                if depth == 0: break
            j += 1
        x = f"<m:d><m:dPr>{ctrl()}</m:dPr><m:e>{seq(s[i + 1:j])}</m:e></m:d>"
        i = j + 1
    elif is_var(c):
        x = run(c, True); i += 1
    elif c.isdigit():
        j = i
        while j < len(s) and (s[j].isdigit() or s[j] == "."): j += 1
        x = run(s[i:j], False); i = j
    else:
        x = run(c, False); i += 1
    # trailing superscripts
    while i < len(s) and s[i] == "^":
        if s[i + 1] == "{":
            sup, i = braced(s, i + 1)
        else:
            sup, i = s[i + 1], i + 2
        state["sup"] += 1
        sx = seq(sup)
        state["sup"] -= 1
        x = f"<m:sSup><m:sSupPr>{ctrl()}</m:sSupPr><m:e>{x}</m:e><m:sup>{sx}</m:sup></m:sSup>"
    return x, i


def func_arg(s, i):
    """Argument of sin/cos/...: one atom, or a run of digits+letters like 2θ or 4x."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i < len(s) and (s[i].isdigit() or is_var(s[i])):
        j = i
        while j < len(s) and (s[j].isdigit() or is_var(s[j])): j += 1
        return seq(s[i:j]), j
    return atom(s, i)


SUP = str.maketrans("0123456789−", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def linear(s):
    """Plain-text fallback for apps without equation support."""
    for _ in range(3):
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", s)
        s = re.sub(r"\\(?:vec|hat)\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\int\{([^{}]*)\}", r"∫\1", s)
        s = re.sub(r"\\lim\{([^{}]*)\}", r"lim(\1) ", s)
        s = re.sub(r"\\mat\{([^{}]*)\}", lambda m: "[" + m.group(1).replace("&", " ") + "]", s)
    s = re.sub(r"\\([a-z]+)", r"\1 ", s)
    s = re.sub(r"\^\{([^{}]*)\}", lambda m: "^(" + m.group(1) + ")", s)
    return re.sub(r"\^([0-9−])", lambda m: m.group(1).translate(SUP), s)


RUN_RE = re.compile(r"<a:r>(<a:rPr(?:(?!<a:r>|</a:r>).)*?)<a:t>⟦(\d+)⟧</a:t></a:r>", re.S)
SP_RE = re.compile(r"<p:sp>(?:(?!</p:sp>).)*?⟦\d+⟧.*?</p:sp>", re.S)


def convert_shape(sp):
    choice = RUN_RE.sub(lambda m: f"<a14:m><m:oMath>{seq(MATHS[int(m.group(2))])}</m:oMath></a14:m>", sp)
    fallback = RUN_RE.sub(lambda m: f"<a:r>{m.group(1)}<a:t>{escape(linear(MATHS[int(m.group(2))]))}</a:t></a:r>", sp)
    return (f'<mc:AlternateContent xmlns:mc="{MC}"><mc:Choice xmlns:a14="{A14}" Requires="a14">{choice}</mc:Choice>'
            f"<mc:Fallback>{fallback}</mc:Fallback></mc:AlternateContent>")


if __name__ == "__main__":
    tmp = deck + ".tmp"
    with zipfile.ZipFile(deck) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                x = data.decode("utf-8")
                if "⟦" in x:
                    x = SP_RE.sub(lambda m: convert_shape(m.group(0)), x)
                    x = x.replace("<p:sld ", f'<p:sld xmlns:m="{MNS}" ', 1)
                data = x.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, deck)
    print("converted", len(MATHS), "equations")
