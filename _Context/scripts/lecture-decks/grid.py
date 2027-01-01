import sys,glob
from PIL import Image,ImageDraw
src,pre=sys.argv[1],sys.argv[2]; per=9; cols=3
fs=sorted(glob.glob(src+'/Slide *.png'))
tw,th=800,450
for g in range(0,len(fs),per):
    im=Image.new('RGB',(cols*tw+(cols-1)*6, 3*th+12),(90,90,90))
    for k,f in enumerate(fs[g:g+per]):
        t=Image.open(f).convert('RGB').resize((tw,th))
        ImageDraw.Draw(t).text((5,5),f.split('Slide ')[1][:-4],fill=(255,0,0))
        im.paste(t,((k%cols)*(tw+6),(k//cols)*(th+6)))
    im.save(f'{pre}{g//per+1:02d}.png')
print((len(fs)+per-1)//per)
