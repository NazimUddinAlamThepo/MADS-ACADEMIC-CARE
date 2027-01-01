# DU deck pipeline: editable deck -> 4K PNGs -> 4K image PPTX + lossless 4K PDF
$S = $PSScriptRoot
$dir = "D:\HSC\Math By MAD's Academy\Lecture Design"
$base = "DU 2026-27 - Math - Blank Questions"
$editable = Join-Path $dir "$base (Editable).pptx"
$pngDir = Join-Path $dir "$base - 4K PNG"
$pptx = Join-Path $dir "$base.pptx"
$pdf = Join-Path $dir "$base.pdf"
Set-Location $S
node build_du.js $editable; if (-not $?) { exit 1 }
python omml.py $editable "$S\math.json"; if (-not $?) { exit 1 }
& "$S\export.ps1" $editable $pngDir
node image_deck.js $pngDir $pptx "$S\notes.json"; if (-not $?) { exit 1 }
python -c "import img2pdf,glob,sys; f=sorted(glob.glob(sys.argv[1]+'/Slide *.png')); open(sys.argv[2],'wb').write(img2pdf.convert(f, layout_fun=img2pdf.get_fixed_dpi_layout_fun((144,144)))); print('pdf', len(f), 'pages')" $pngDir $pdf
python "$S\strip_dirs.py" $pptx
python "$S\strip_dirs.py" $editable
