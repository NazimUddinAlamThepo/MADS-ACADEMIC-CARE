import pymupdf as f,sys
d=f.open(sys.argv[1]);pre=sys.argv[2];dpi=int(sys.argv[3]) if len(sys.argv)>3 else 100
for n in range(0,d.page_count,2):
  W,H=d[0].rect.width,d[0].rect.height;o=f.open();p=o.new_page(width=W*2,height=H)
  for k in (0,1):
    if n+k<d.page_count:p.show_pdf_page(f.Rect(k*W,0,(k+1)*W,H),d,n+k)
  p.get_pixmap(dpi=dpi).save(f'{pre}{n//2+1}.png')
print(d.page_count)
