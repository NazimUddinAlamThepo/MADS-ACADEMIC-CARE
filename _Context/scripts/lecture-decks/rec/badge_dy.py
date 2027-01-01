# Measure where the first text line of each question sits, so the number badge can be centred on it.
# usage: badge_dy.py <pngdir> <out.json>   -> {"<slide no>": dy_inches}
import sys, json, glob, os
import numpy as np
from PIL import Image

PX = 3840 / 13.333          # px per inch
M = 0.15
BADGE_CY = M + 0.02 + 0.26  # current badge centre (in)
out = {}
for f in sorted(glob.glob(os.path.join(sys.argv[1], "Slide *.png"))):
    n = int(os.path.basename(f)[6:-4])
    a = np.asarray(Image.open(f).convert("RGB")).astype(int)
    # badge present? gold block at top-left
    bx0, by0 = int((M + 0.1) * PX), int((M + 0.15) * PX)
    if not (a[by0, bx0, 0] > 200 and a[by0, bx0, 2] < 80):
        continue
    x0 = int((M + 0.62 + 0.13 + 0.02) * PX)
    reg = a[int(M * PX) - 10:int(2.2 * PX), x0:int(13.1 * PX)]
    gold = (reg[..., 0] > 150) & (reg[..., 1] > 100) & (reg[..., 2] < 90)
    white = (reg[..., 0] > 150) & (reg[..., 1] > 150) & (reg[..., 2] > 150)   # fallback ink (any bright text)
    ink = (gold | white).sum(1)
    rows = np.nonzero(ink > 2)[0]
    if not len(rows):
        continue
    # first line: contiguous block of inked rows, tolerating gaps < 22 px (fraction bars, superscripts)
    blocks, start = [], rows[0]
    end = start
    for r in rows[1:]:
        if r - end > 22:
            blocks.append((start, end)); start = r
        end = r
    blocks.append((start, end))
    # first block that is a real text line (superscripts / fraction parts above it carry little ink)
    top = max(ink[s:e + 1].max() for s, e in blocks)
    start, end = next((s, e) for s, e in blocks if ink[s:e + 1].max() >= 0.5 * top)
    blk = ink[start:end + 1]
    dense = np.nonzero(blk >= 0.3 * blk.max())[0]
    cy = (start + (dense[0] + dense[-1]) / 2 + int(M * PX) - 10) / PX
    out[str(n)] = round(cy - BADGE_CY, 3)
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(out)
