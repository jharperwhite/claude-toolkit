param([string]$pptx, [string]$model, [string]$spec)
# Appendix screenshots of the model. For every placeholder named "PIC|<key>" in the deck, copies the range the spec gives for that key as a
# vector picture and fits it inside the placeholder (aspect kept, centred across, top aligned). The spec is a JSON list of
# {key, tab, range, hide_cols:[..], hide_rows:[..]}; hidden columns and rows are left out of the picture and put back afterwards.
# The model is opened read-only and never saved (a copy works too).
$items = Get-Content -Raw -Encoding UTF8 $spec | ConvertFrom-Json
$map = @{}; foreach ($it in $items) { $map[$it.key] = $it }
$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false; $xl.DisplayAlerts = $false; $xl.AskToUpdateLinks = $false
$ppt = New-Object -ComObject PowerPoint.Application
$n = 0
try {
  $wb = $xl.Workbooks.Open($model, 0, $true)
  foreach ($op in @($ppt.Presentations)) { if ($op.FullName -eq $pptx) { $op.Saved = -1; $op.Close() } }
  $pres = $ppt.Presentations.Open($pptx, 0, 0, -1)
  foreach ($slide in @($pres.Slides)) {
    $names = @(); foreach ($sh in @($slide.Shapes)) { if ($sh.Name -like "PIC|*") { $names += $sh.Name } }
    foreach ($nm in $names) {
      $ph = $slide.Shapes.Item($nm)
      $it = $map[$nm.Substring(4)]
      if ($null -eq $it) { throw "no spec for $nm" }
      $ws = $wb.Worksheets.Item($it.tab)
      $ws.Activate()
      $hc = @(); $hr = @()
      foreach ($c in @($it.hide_cols)) { if ($c) { foreach ($col in $ws.Range($c).EntireColumn.Columns) { if (-not $col.Hidden) { $col.Hidden = $true; $hc += $col } } } }
      foreach ($r in @($it.hide_rows)) { if ($r) { $rr = $ws.Range($r).EntireRow; if (-not $rr.Hidden) { $rr.Hidden = $true; $hr += $rr } } }
      $rng = $ws.Range($it.range)
      $done = $false
      for ($try = 0; $try -lt 4 -and -not $done; $try++) {
        try { $rng.CopyPicture(2, -4147); Start-Sleep -Milliseconds 450; $pic = $slide.Shapes.PasteSpecial(2).Item(1); $done = $true } catch { Start-Sleep -Milliseconds 800 }
      }
      foreach ($col in $hc) { $col.Hidden = $false }
      foreach ($rr in $hr) { $rr.Hidden = $false }
      if (-not $done) { throw "could not paste $nm" }
      $pic.LockAspectRatio = -1
      $k = [Math]::Min($ph.Width / $pic.Width, $ph.Height / $pic.Height)
      $pic.Width = $pic.Width * $k
      $pic.Left = $ph.Left + ($ph.Width - $pic.Width) / 2
      $pic.Top = $ph.Top
      $pic.Name = "Model: " + $it.key
      $ph.Delete()
      $n++
    }
  }
  $pres.Save(); $pres.Close(); $wb.Close($false)
} finally {
  $xl.Quit(); [System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl) | Out-Null
}
Write-Output "placed $n model pictures"
