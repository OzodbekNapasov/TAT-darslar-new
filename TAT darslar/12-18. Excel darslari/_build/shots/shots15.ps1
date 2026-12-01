param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '15-dars. Funksiyalar\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 120
$xl = $script:Xl
try {
  $ws = $wb.Worksheets.Item(1); $ws.Name = 'Qabul'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  $ws.Range('A1').Value2 = 'Shifokorlar qabul qilgan bemorlar soni'
  $ws.Range('A1:J1').Merge(); $ws.Range('A1').HorizontalAlignment = -4108; $ws.Range('A1').Font.Size = 14; $ws.Range('A1').Font.Bold = $true
  Fill $ws 3 1 @(,@('Shifokor','Du','Se','Chor','Pay','Ju','Jami','O''rtacha','Eng ko''p','Eng kam'))
  $d = @(@('Dr. Ergashev',19,23,23,11,25), @('Dr. Toshmatov',24,15,19,29,22), @('Dr. Saidov',26,19,10,10,10), @('Dr. Yusupov',23,17,16,29,15),
         @('Dr. Jo''rayev',13,18,21,24,25), @('Dr. Rahimov',18,18,29,23,20), @('Dr. Qodirov',18,13,14,22,15), @('Dr. Mirzayev',30,19,19,21,26))
  Fill $ws 4 1 $d
  Widths $ws @(16,6,6,7,6,6,8,10,10,9)
  $ws.Range('A3:J3').Font.Bold = $true
  $ws.Range('A3:J11').Borders.LineStyle = 1
  $ws.Range('G4').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '15-xom'

  # Мастер функций (fx tugmasi)
  ClickAt 232 187
  Start-Sleep -Milliseconds 1200
  & powershell -NoProfile -ExecutionPolicy Bypass -File $script:Cap -Hwnd $script:Hwnd -Out (Join-Path $script:Out '15-master.png') -Delay 0 -Dialog
  [System.Windows.Forms.SendKeys]::SendWait('{ESC}'); Start-Sleep -Milliseconds 700

  # Avtosumma ro'yxati
  ClickAt 927 78
  Shot '15-avtosumma'
  Keys '{ESC}'

  # Funksiyalar
  $ws.Range('G4').FormulaLocal = '=СУММ(B4:F4)'
  $ws.Range('H4').FormulaLocal = '=СРЗНАЧ(B4:F4)'
  $ws.Range('I4').FormulaLocal = '=МАКС(B4:F4)'
  $ws.Range('J4').FormulaLocal = '=МИН(B4:F4)'
  $ws.Range('H4').NumberFormatLocal = '0,0'
  $ws.Range('H4').Select() | Out-Null
  Shot '15-g4j4'

  $ws.Range('G4:J11').FillDown() | Out-Null
  $ws.Range('H4:H11').NumberFormatLocal = '0,0'
  $ws.Range('A3:J11').Borders.LineStyle = 1
  $ws.Range('A13').Value2 = 'Ro''yxatdagilar soni:'; $ws.Range('G13').FormulaLocal = '=СЧЁТЗ(A4:A11)'
  $ws.Range('A14').Value2 = 'Kiritilgan sonlar soni:'; $ws.Range('G14').FormulaLocal = '=СЧЁТ(B4:F11)'
  $ws.Range('A15').Value2 = 'Hafta bo''yicha jami:'; $ws.Range('G15').FormulaLocal = '=СУММ(G4:G11)'
  $ws.Range('A13:A15').Font.Bold = $true
  $ws.Range('I8').Select() | Out-Null
  Shot '15-hammasi'

  $ws.Range('G14').Select() | Out-Null
  Shot '15-schet'

  # holat satridagi tezkor hisob
  $ws.Range('B4:F4').Select() | Out-Null
  Shot '15-status'
  $ws.Range('G4').Select() | Out-Null
}
finally { Stop-Xl $wb }
