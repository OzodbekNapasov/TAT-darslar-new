param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '13-dars. Formatlash\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 130
$xl = $script:Xl
try {
  $ws = $wb.Worksheets.Item(1)
  $ws.Name = 'Dorixona'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  $hdr = @('Dori nomi', 'Dozasi', 'Narxi', 'Soni (dona)', 'Yaroqlilik muddati')
  $rows = @(
    @('Paratsetamol', '500 mg', 19600, 65, '23.10.2026'),
    @('Amoksitsillin', '250 mg', 11200, 64, '19.05.2028'),
    @('Ibuprofen', '200 mg', 10800, 43, '04.05.2026'),
    @('Analgin', '500 mg', 16300, 53, '02.11.2026'),
    @('Seftriakson', '1 g', 13700, 57, '04.11.2028'),
    @('Omeprazol', '20 mg', 18600, 90, '27.10.2027'),
    @('Loratadin', '10 mg', 4100, 84, '09.03.2027'),
    @('No-shpa', '40 mg', 10400, 26, '28.07.2026'))
  $ws.Range('A1').Value2 = 'DORIXONA ZAXIRASI'
  for ($c = 0; $c -lt 5; $c++) { $ws.Cells.Item(3, $c + 1).Value2 = $hdr[$c] }
  for ($r = 0; $r -lt 8; $r++) {
    $ws.Cells.Item($r + 4, 1).Value2 = $rows[$r][0]
    $ws.Cells.Item($r + 4, 2).Value2 = $rows[$r][1]
    $ws.Cells.Item($r + 4, 3).Value2 = [double]$rows[$r][2]
    $ws.Cells.Item($r + 4, 4).Value2 = [double]$rows[$r][3]
    $ws.Cells.Item($r + 4, 5).FormulaLocal = $rows[$r][4]
  }
  $ws.Columns.Item(1).ColumnWidth = 16; $ws.Columns.Item(2).ColumnWidth = 10; $ws.Columns.Item(3).ColumnWidth = 12
  $ws.Columns.Item(4).ColumnWidth = 13; $ws.Columns.Item(5).ColumnWidth = 20
  $ws.Range('A4').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '13-xom'

  # Sarlavha: birlashtirish + shrift
  $ws.Range('A1:E1').Merge()
  $ws.Range('A1').HorizontalAlignment = -4108
  $ws.Range('A1').Font.Size = 14; $ws.Range('A1').Font.Bold = $true
  $ws.Range('A1').Select() | Out-Null
  Shot '13-birlash'

  # Ctrl+T dialogi
  $ws.Range('A3:E11').Select() | Out-Null
  DialogShot '13-ctrlt' { Keys '^t' }
  # Smart jadval
  $lo = $ws.ListObjects.Add(1, $ws.Range('A3:E11'), [Type]::Missing, 1)
  $ws.Range('C4:C11').NumberFormatLocal = '# ##0" so''m"'
  $ws.Range('E4:E11').NumberFormatLocal = 'ДД.ММ.ГГГГ'
  $ws.Range('A3:E11').Borders.LineStyle = 1
  $ws.Range('A3:E3').Font.Bold = $true
  $ws.Columns.Item(3).ColumnWidth = 14
  $ws.Range('C4:C11').HorizontalAlignment = -4152
  $ws.Range('C5').Select() | Out-Null
  Shot '13-tayyor'

  # Chegaralar menyusi
  $ws.Range('A3:E11').Select() | Out-Null
  ClickAt 240 120
  Shot '13-chegara'
  Keys '{ESC}'

  # Son formati ro'yxati
  $ws.Range('C4:C11').Select() | Out-Null
  ClickAt 553 81
  Shot '13-son-spisok'
  Keys '{ESC}'

  # Format ячеек (Ctrl+1)
  $ws.Range('C4:C11').Select() | Out-Null
  ClickAt 553 81
  DialogShot '13-format-yacheek' { ClickAt 595 638 }

  $ws.Range('C5').Select() | Out-Null
}
finally { Stop-Xl $wb }
