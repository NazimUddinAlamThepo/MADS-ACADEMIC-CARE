# 4K PNGs -> image-only PPTX (with answer notes) + lossless 144-ppi PDF
import sys, glob, json, os, img2pdf
from pptx import Presentation
from pptx.util import Inches
png, out_pptx, out_pdf, meta = sys.argv[1:5]
fs = sorted(glob.glob(os.path.join(png, "Slide *.png")))
notes = json.load(open(meta, encoding="utf-8"))["notes"]
p = Presentation(); p.slide_width, p.slide_height = Inches(13.333), Inches(7.5)
for i, f in enumerate(fs):
    s = p.slides.add_slide(p.slide_layouts[6])
    s.shapes.add_picture(f, 0, 0, p.slide_width, p.slide_height)
    if i < len(notes) and notes[i]:
        s.notes_slide.notes_text_frame.text = notes[i]
p.core_properties.author = "Mahi Alam Dipu"
p.save(out_pptx)
open(out_pdf, "wb").write(img2pdf.convert(fs, layout_fun=img2pdf.get_fixed_dpi_layout_fun((144, 144))))
print(len(fs), "slides ->", os.path.basename(out_pptx), os.path.basename(out_pdf))
