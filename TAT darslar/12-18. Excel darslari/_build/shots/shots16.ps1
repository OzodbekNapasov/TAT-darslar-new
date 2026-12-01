param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '16-dars. Filtr va saralash\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 120
$xl = $script:Xl
function Dlg([string]$name) {
  Start-Sleep -Milliseconds 1500
  & powershell -NoProfile -ExecutionPolicy Bypass -File $script:Cap -Hwnd $script:Hwnd -Out (Join-Path $script:Out "$name.png") -Delay 0 -Dialog
  [System.Windows.Forms.SendKeys]::SendWait('{ESC}'); Start-Sleep -Milliseconds 700
}
try {
  $src = (Get-ChildItem (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '16-dars. Filtr va saralash') -Filter "*boshlang*.xlsx").FullName
  $sb = $xl.Workbooks.Open($src, 0, $true)
  $ws = $wb.Worksheets.Item(1)
  $sb.Worksheets.Item('1-variant').UsedRange.Copy($ws.Range('A1')) | Out-Null
  $sb.Close($false)
  $wb.Activate(); $ws.Name = 'Bemorlar'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  Widths $ws @(6, 22, 8, 16, 10, 8)
  $ws.Range('A1').Font.Size = 14
  $xl.ActiveWindow.Zoom = 120
  $ws.Range('A4').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '16-xom'

  # Saralash dialogi
  $ws.Range('A3:F33').Select() | Out-Null
  ClickTab 'Dannye'
  $ws.Range('C4').Select() | Out-Null
  ClickAt 505 113
  Dlg '16-sort-dialog'

  $ws.Sort.SortFields.Clear()
  [void]$ws.Sort.SortFields.Add($ws.Range('C4:C33'), 0, 2)
  $ws.Sort.SetRange($ws.Range('A3:F33')); $ws.Sort.Header = 1; $ws.Sort.Apply()
  $ws.Range('C4').Select() | Out-Null
  Shot '16-saralandi'

  # Filtr
  $ws.Range('A3:F33').Select() | Out-Null
  Keys '^+l'
  $ws.Range('A3').Select() | Out-Null
  Shot '16-filtr'
  ClickAt 626 327
  Start-Sleep -Milliseconds 600
  Shot '16-filtr-menyu'
  Keys '{ESC}'

  $ws.Range('A3:F33').AutoFilter(4, 'Xirurgiya') | Out-Null
  $ws.Range('A3:F33').AutoFilter(3, '>60') | Out-Null
  $ws.Range('A3').Select() | Out-Null
  Shot '16-filtr-natija'
  $ws.ShowAllData(); $ws.AutoFilterMode = $false

  # Shartli formatlash
  $fc = $ws.Range('E4:E33').FormatConditions.Add(1, 5, '=37,5')
  $fc.Interior.Color = 13551615; $fc.Font.Color = 393372
  $ws.Range('E4').Select() | Out-Null
  Shot '16-shartli'

  # Ro'yxat (Проверка данных)
  $ws.Range('D4:D33').Validation.Delete()
  $ws.Range('D4:D33').Validation.Add(3, 1, 1, 'Terapiya;Kardiologiya;Pediatriya;Nevrologiya;Xirurgiya') | Out-Null
  $ws.Range('D4:D33').Select() | Out-Null
  ClickTab 'Dannye'
  ClickAt 797 125
  Dlg '16-validatsiya'
  $ws.Range('D6').Select() | Out-Null
  Keys '%{DOWN}'
  Shot '16-spisok'
  Keys '{ESC}'

  # Закрепить области
  $ws.Range('A4').Select() | Out-Null
  $xl.ActiveWindow.FreezePanes = $true
  $xl.ActiveWindow.ScrollRow = 18
  $ws.Range('B22').Select() | Out-Null
  ClickTab 'Vid'
  Shot '16-zakrep'
}
finally { Stop-Xl $wb }
