param($src,$dst)
$ErrorActionPreference='Stop'
$w=New-Object -ComObject Word.Application
try{ $w.Visible=$false; $w.DisplayAlerts=0
$d=$w.Documents.Open($src,$false,$true)
Write-Output "pages: $($d.ComputeStatistics(2))"
$d.ExportAsFixedFormat($dst,17); $d.Close(0)
} finally { $w.Quit([ref]0) }
