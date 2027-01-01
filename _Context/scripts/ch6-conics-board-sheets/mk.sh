export PYTHONIOENCODING=utf-8
one(){ m=$1; python build.py $m b_$m.docx && STRIPCASE=1 python ../ch7-board-sheets/enh.py b_$m.docx o_$m.docx >/dev/null && { [ $m = q ] && python col3.py o_q.docx; true; }
powershell -ExecutionPolicy Bypass -File ../ch7-lecture-sheets/ep.ps1 "$(cygpath -w "$PWD/o_$m.docx")" "$(cygpath -w "$PWD/o_$m.pdf")"; python ../ch7-board-sheets/ov.py o_$m.pdf
python -c "
import pymupdf,glob,os
[os.remove(f) for f in glob.glob('p_$m[0-9]*.png')]
d=pymupdf.open('o_$m.pdf')
for i in range(len(d)): d[i].get_pixmap(dpi=75).save(f'p_$m{i+1:02}.png')
from PIL import Image
fs=sorted(glob.glob('p_$m[0-9]*.png'))
for k in range(0,len(fs),4):
    im=[Image.open(x) for x in fs[k:k+4]]; w,h=im[0].size; s=Image.new('RGB',(w*2,h*2),'white')
    for z,x in enumerate(im): s.paste(x,(z%2*w,z//2*h))
    s.save(f's_$m{k//4+1:02}.png')
"; }
rm -f s_*.png; one full & one q & wait
