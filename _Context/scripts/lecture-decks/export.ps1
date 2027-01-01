param([string]$deck, [string]$pngDir, [int]$width = 3840)
# Export every slide to PNG through PowerPoint (correct Bengali shaping + equations).
# Only the POWERPNT process started here is ever stopped.
$height = [int]($width * 9 / 16)
if (Test-Path $pngDir) { Remove-Item "$pngDir\Slide *.png" -Force -Confirm:$false } else { New-Item -ItemType Directory -Path $pngDir | Out-Null }
for ($w = 0; $w -lt 30 -and (Get-Process POWERPNT -ErrorAction SilentlyContinue); $w++) { Start-Sleep 1 }
if (Get-Process POWERPNT -ErrorAction SilentlyContinue) { "PowerPoint is already open - not touching it"; exit 2 }
$script:mine = $null
function Open-Deck {
  $before = @(Get-Process POWERPNT -ErrorAction SilentlyContinue | ForEach-Object Id)
  $script:pp = New-Object -ComObject PowerPoint.Application
  Start-Sleep -Milliseconds 500
  $after = @(Get-Process POWERPNT -ErrorAction SilentlyContinue | ForEach-Object Id)
  $new = $after | Where-Object { $before -notcontains $_ }
  if ($new) { $script:mine = $new[0] }
  $script:p = $script:pp.Presentations.Open($deck, $true, $false, $false)
}
function Close-Deck {
  try { $script:p.Close() } catch {}
  try { $script:pp.Quit() } catch {}
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($script:pp) | Out-Null
  Start-Sleep -Milliseconds 800
  if ($script:mine) { Stop-Process -Id $script:mine -Force -ErrorAction SilentlyContinue }
  $script:mine = $null
}
Add-Type -AssemblyName System.Drawing
Open-Deck
$n = $p.Slides.Count
for ($i = 1; $i -le $n; $i++) {
  $file = Join-Path $pngDir ("Slide {0:D3}.png" -f $i)
  for ($try = 1; $try -le 3; $try++) {
    try {
      $p.Slides.Item($i).Export($file, "PNG", $width, $height)
      $img = [System.Drawing.Image]::FromFile($file); $ok = ($img.Width -eq $width); $img.Dispose()
      if ($ok) { break }
    } catch { "slide $i attempt $try failed, restarting"; Close-Deck; Start-Sleep -Seconds 2; Open-Deck }
  }
  if ($width -gt 2000 -and $i % 10 -eq 0 -and $i -lt $n) { Close-Deck; Open-Deck }
}
Close-Deck
"exported $n slides"

