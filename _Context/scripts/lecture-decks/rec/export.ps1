param([string]$editable, [string]$pngDir)
# Export every slide of the editable deck to a 3840x2160 PNG via PowerPoint (correct Bengali shaping + equations).
# PowerPoint can crash after many 4K exports in one session, so on any failure it is restarted and the slide retried.
if (Test-Path $pngDir) { Remove-Item "$pngDir\Slide *.png" -Force -Confirm:$false }
else { New-Item -ItemType Directory -Path $pngDir | Out-Null }

function Open-Deck {
  $script:pp = New-Object -ComObject PowerPoint.Application
  $script:p = $script:pp.Presentations.Open($editable, $true, $false, $false)
}
function Close-Deck {
  try { $script:p.Close() } catch {}
  try { $script:pp.Quit() } catch {}
  Get-Process POWERPNT -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
}

Add-Type -AssemblyName System.Drawing
Open-Deck
$n = $p.Slides.Count
for ($i = 1; $i -le $n; $i++) {
  $file = Join-Path $pngDir ("Slide {0:D2}.png" -f $i)
  for ($try = 1; $try -le 3; $try++) {
    try {
      $p.Slides.Item($i).Export($file, "PNG", 3840, 2160)
      $img = [System.Drawing.Image]::FromFile($file); $ok = ($img.Width -eq 3840); $img.Dispose()
      if ($ok) { break }
    } catch {
      "slide $i attempt $try failed, restarting PowerPoint"
      Close-Deck; Start-Sleep -Seconds 2; Open-Deck
    }
  }
  # restart every 8 slides to keep PowerPoint healthy
  if ($i % 8 -eq 0 -and $i -lt $n) { Close-Deck; Open-Deck }
}
Close-Deck
"exported $n slides to $pngDir"
