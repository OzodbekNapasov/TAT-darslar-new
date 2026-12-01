param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '14-dars. Sodda formulalar\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 130
$xl = $script:Xl
try {
  $ws = $wb.Worksheets.Item(1); $ws.Name = 'Sotuv'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  $d = @(@('Paratsetamol',8500,26), @('Ibuprofen',14900,17), @('Analgin',11200,20), @('Loratadin',7600,15),
         @('Omeprazol',8100,25), @('No-shpa',9500,32), @('Sitramon',11000,33), @('Aspirin',14900,40))
  $ws.Range('A1').Value2 = 'Dorixona: sotilgan dorilar'
  $ws.Range('A1:D1').Merge(); $ws.Range('A1').HorizontalAlignment = -4108; $ws.Range('A1').Font.Size = 14; $ws.Range('A1').Font.Bold = $true
  Fill $ws 3 1 @(,@('Dori nomi', 'Narxi (so''m)', 'Soni', 'Jami (so''m)'))
  Fill $ws 4 1 $d
  Widths $ws @(16, 14, 9, 14)
  $ws.Range('A3:D3').Font.Bold = $true
  $ws.Range('D4').FormulaLocal = '=B4*C4'
  $ws.Range('D4').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '14-d4'

  # F2 — formula tahrirlash rejimi (ranglangan manzillar)
  $ws.Range('D5').FormulaLocal = '=B5*C5'
  $ws.Range('D5').Select() | Out-Null
  Keys '{F2}'
  Shot '14-f2'
  Keys '{ESC}'

  # marker bilan nusxalash
  $ws.Range('D4:D11').FillDown() | Out-Null
  $ws.Range('C12').Value2 = 'Jami:'; $ws.Range('C12').Font.Bold = $true
  $ws.Range('D12').FormulaLocal = '=D4+D5+D6+D7+D8+D9+D10+D11'
  $ws.Range('D12').Font.Bold = $true
  $ws.Range('B4:B11').NumberFormatLocal = '# ##0'; $ws.Range('D4:D12').NumberFormatLocal = '# ##0'
  Style $ws 'A3:D3' 'A3:D12'
  $ws.Range('D7').Select() | Out-Null
  Shot '14-marker'

  $ws.Range('D12').Select() | Out-Null
  Shot '14-jami'

  # formulalarni ko'rsatish
  $xl.ActiveWindow.DisplayFormulas = $true
  $ws.Columns.Item(4).ColumnWidth = 30
  $ws.Range('D6').Select() | Out-Null
  ClickTab 'Formuly'
  Shot '14-formuly'
  $xl.ActiveWindow.DisplayFormulas = $false
  $ws.Columns.Item(4).ColumnWidth = 14
  ClickTab 'Glavnaya'

  # narx o'zgarsa
  $ws.Range('B4').Value2 = [double]10000
  $ws.Range('B4').Select() | Out-Null
  Shot '14-ozgardi'
}
finally { Stop-Xl $wb }
