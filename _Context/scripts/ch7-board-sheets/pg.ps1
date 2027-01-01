param($src)
$w=New-Object -ComObject Word.Application
try{ $w.Visible=$false; $w.DisplayAlerts=0
$d=$w.Documents.Open($src,$false,$true)
$nums=@('৩.৩৮','৪.২৪','৫.৩৪','৬.৩৩','৭.২৩','৯.২৮','১০.৩৫')
foreach($n in $nums){ $r=$d.Content; $f=$r.Find; $f.ClearFormatting()
 if($f.Execute($n)){ Write-Output "$n $($r.Information(3))" } else { Write-Output "$n notfound" } }
$d.Close(0) } finally { $w.Quit([ref]0) }
