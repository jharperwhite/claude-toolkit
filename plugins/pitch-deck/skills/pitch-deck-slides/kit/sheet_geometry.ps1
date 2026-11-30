param([string]$model, [string]$spec, [string]$out)
# Read-only: opens the model (a copy is fine) and writes the size and position data of each range listed in the spec
# ([{key, tab, range}] or, with range "used", the sheet's used range). Nothing is saved.
$items = Get-Content -Raw -Encoding UTF8 $spec | ConvertFrom-Json
$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false; $xl.DisplayAlerts = $false; $xl.AskToUpdateLinks = $false
$geo = [ordered]@{}
try {
  $wb = $xl.Workbooks.Open($model, 0, $true)
  foreach ($it in $items) {
    $ws = $wb.Worksheets.Item($it.tab)
    if ($it.range -eq "used") { $rng = $ws.UsedRange } else { $rng = $ws.Range($it.range) }
    $rws = @(); for ($i = 1; $i -le $rng.Rows.Count; $i++) { $x = $rng.Rows.Item($i); $rws += ,@([double]($x.Top - $rng.Top), [double]$x.Height) }
    $cs = @(); for ($j = 1; $j -le $rng.Columns.Count; $j++) { $x = $rng.Columns.Item($j); $cs += ,@([double]($x.Left - $rng.Left), [double]$x.Width) }
    $geo[$it.key] = [ordered]@{ tab = $it.tab; range = $rng.Address($false, $false); w = [double]$rng.Width; h = [double]$rng.Height; rows = $rws; cols = $cs; vals = @() }
  }
  $wb.Close($false)
} finally { $xl.Quit(); [System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl) | Out-Null }
$geo | ConvertTo-Json -Depth 6 | Out-File -Encoding utf8 $out
Write-Output "ranges measured: $($geo.Keys.Count)"
