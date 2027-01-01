# Make a docx black & white: text black, fills/borders grey by luminance, images greyscale
import sys, re, zipfile, io, shutil
from PIL import Image
def g(h, light=False):
    if h.lower() in ('auto', '000000', 'ffffff'): return h
    r, gg, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    y = round(.299*r + .587*gg + .114*b)
    if light: y = max(y, 225)          # band fills stay pale on paper
    return '%02X%02X%02X' % (y, y, y)
def fix(x):
    x = re.sub(r'(<w:color [^>]*?w:val=")([0-9A-Fa-f]{6})"', r'\g<1>000000"', x)
    x = re.sub(r'(w:fill=")([0-9A-Fa-f]{6})"', lambda m: m.group(1) + g(m.group(2), True) + '"', x)
    x = re.sub(r'(<w:(?:top|left|bottom|right|insideH|insideV|between|bar|start|end)\b[^>]*?w:color=")([0-9A-Fa-f]{6})"', lambda m: m.group(1) + g(m.group(2)) + '"', x)
    x = re.sub(r' w:theme(?:Color|Fill|Shade|Tint|FillShade|FillTint)="[^"]*"', '', x)
    x = re.sub(r'<w:highlight [^>]*/>', '', x)
    return x
import os, glob
KEEP = {open(p, 'rb').read() for p in glob.glob('fig/color_*.png')}   # colour figures stay in colour
for f in sys.argv[1:]:
    zi = zipfile.ZipFile(f); buf = io.BytesIO(); zo = zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED)
    for it in zi.infolist():
        d = zi.read(it.filename)
        if it.filename.endswith('.xml'): d = fix(d.decode('utf-8')).encode('utf-8')
        elif re.search(r'media/.*\.(png|jpe?g)$', it.filename, re.I) and d not in KEEP:
            im = Image.open(io.BytesIO(d)); o = io.BytesIO()
            (im.convert('LA') if im.mode in ('RGBA', 'LA', 'P') else im.convert('L')).save(o, 'PNG' if it.filename.lower().endswith('png') else 'JPEG'); d = o.getvalue()
        zo.writestr(it, d)
    zo.close(); zi.close(); open(f, 'wb').write(buf.getvalue())
    print('bw', f)
