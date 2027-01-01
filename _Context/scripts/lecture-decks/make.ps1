$S = $PSScriptRoot
$dir = "D:\HSC\Math By MAD's Academy\Lecture Design\M-1-1-Chapter 7 (Graph, Domain & Range)"
if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
foreach ($pair in @(@("blank", "Blank Questions"), @("solution", "Solution"))) {
  $mode = $pair[0]; $base = "Ch7 Graph, Domain & Range - " + $pair[1]
  $ed = Join-Path $dir "$base (Editable).pptx"
  $env:PYTHONIOENCODING = "utf-8"
  python "$S\build.py" $mode $ed
  & "$S\export.ps1" $ed (Join-Path $dir "$base - 4K PNG") 3840 | Select-Object -Last 1
  python "$S\finish.py" (Join-Path $dir "$base - 4K PNG") (Join-Path $dir "$base.pptx") (Join-Path $dir "$base.pdf") "$ed.meta.json"
  Remove-Item "$ed.meta.json" -Force -Confirm:$false
}
