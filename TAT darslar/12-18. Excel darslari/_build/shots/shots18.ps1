param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '18-dars. Yakuniy ish\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 100
$xl = $script:Xl
try {
  $ws = $wb.Worksheets.Item(1); $ws.Name = 'Laboratoriya'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  $d = @(@(1,'Nazarov Jasur','Koagulogramma',80000,3), @(2,'Ergasheva Zarina','Xolesterin',45000,3), @(3,'Saidova Shahnoza','Biokimyo',120000,1),
         @(4,'Usmonova Sevara','Biokimyo',120000,1), @(5,'Toshmatova Sevara','Biokimyo',120000,1), @(6,'Qodirova Nilufar','Glyukoza',25000,3),
         @(7,'Qodirov Sardor','Umumiy qon',35000,2), @(8,'Rustamova Shahnoza','Xolesterin',45000,1))
  Fill $ws 3 1 @(,@('№','Bemor','Tahlil turi','Narxi (so''m)','Soni','Jami (so''m)'))
  Fill $ws 4 1 $d
  Widths $ws @(5, 20, 16, 14, 8, 14)
  $ws.Range('A1').Value2 = 'LABORATORIYA: QON TAHLILLARI'
  $ws.Range('A1:F1').Merge(); $ws.Range('A1').HorizontalAlignment = -4108; $ws.Range('A1').Font.Size = 14; $ws.Range('A1').Font.Bold = $true
  $ws.Range('A3:F3').Font.Bold = $true
  $ws.Range('D4:D11').NumberFormatLocal = '# ##0'
  $ws.Range('A4').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '18-xom'

  # A daraja
  $ws.Range('F4').FormulaLocal = '=D4*E4'
  $ws.Range('F4:F11').FillDown() | Out-Null
  $ws.Range('F4:F11').NumberFormatLocal = '# ##0'
  $ws.Range('A3:F11').Borders.LineStyle = 1
  $ws.Range('F5').Select() | Out-Null
  Shot '18-A'

  # B daraja
  $ws.Range('A13').Value2 = 'Umumiy summa:';   $ws.Range('F13').FormulaLocal = '=СУММ(F4:F11)'
  $ws.Range('A14').Value2 = 'O''rtacha summa:'; $ws.Range('F14').FormulaLocal = '=СРЗНАЧ(F4:F11)'
  $ws.Range('F13:F14').NumberFormatLocal = '# ##0'
  $ws.Range('A13:A16').Font.Bold = $true
  $ws.Sort.SortFields.Clear()
  [void]$ws.Sort.SortFields.Add($ws.Range('F4:F11'), 0, 2)
  $ws.Sort.SetRange($ws.Range('A3:F11')); $ws.Sort.Header = 1; $ws.Sort.Apply()
  $ws.Range('A3:F11').AutoFilter() | Out-Null
  $ws.Range('F13').Select() | Out-Null
  Shot '18-B'

  # C daraja
  $ws.Range('A15').Value2 = 'Eng katta summa:';  $ws.Range('F15').FormulaLocal = '=МАКС(F4:F11)'
  $ws.Range('A16').Value2 = 'Eng kichik summa:'; $ws.Range('F16').FormulaLocal = '=МИН(F4:F11)'
  $ws.Range('F15:F16').NumberFormatLocal = '# ##0'
  $fc = $ws.Range('F4:F11').FormatConditions.Add(1, 5, '=$F$14')
  $fc.Interior.Color = 13551615; $fc.Font.Color = 393372
  $u = $ws.Range('B3:B11;F3:F11')
  $co = $ws.ChartObjects().Add(592, 14, 268, 250)
  $ch = $co.Chart
  $ch.ChartType = 51
  $ch.SetSourceData($u, 2)
  $ch.HasTitle = $true; $ch.ChartTitle.Text = 'Bemorlar bo''yicha tahlil summasi'
  $ch.HasLegend = $false
  $ws.Range('F16').Select() | Out-Null
  Shot '18-C'
}
finally { Stop-Xl $wb }
