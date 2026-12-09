param([string]$OutDir = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '17-dars. Diagrammalar\images'))
. "$PSScriptRoot\lib.ps1"
$wb = Start-Xl $OutDir 100
$xl = $script:Xl
try {
  $src = (Get-ChildItem (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) '17-dars. Diagrammalar') -Filter "*boshlang*.xlsx").FullName
  $sb = $xl.Workbooks.Open($src, 0, $true)
  $ws = $wb.Worksheets.Item(1)
  $sb.Worksheets.Item('1-variant').UsedRange.Copy($ws.Range('A1')) | Out-Null
  Write-Host ("used: " + $sb.Worksheets.Item('1-variant').UsedRange.Address())
  $sb.Close($false)
  $wb.Activate(); $ws.Name = 'Harorat'
  $ws.Cells.Font.Name = 'Calibri'; $ws.Cells.Font.Size = 11
  $xl.ActiveWindow.Zoom = 100
  $ws.Range('A1').Select() | Out-Null
  ClickTab 'Glavnaya'
  Shot '17-xom'

  # Chiziqli grafik (1-qator)
  $ws.Range('A3:F4').Select() | Out-Null
  $co = $ws.ChartObjects().Add(470, 14, 330, 250)
  $ch = $co.Chart
  $ch.ChartType = 4
  $ch.SetSourceData($ws.Range('A3:F4'), 1)
  $ch.HasTitle = $true; $ch.ChartTitle.Text = 'Qodirova Shahnoza: harorat'
  $ch.HasLegend = $false
  $ax = $ch.Axes(1); $ax.HasTitle = $true; $ax.AxisTitle.Text = 'Kun'
  $ay = $ch.Axes(2); $ay.HasTitle = $true; $ay.AxisTitle.Text = 'Harorat, °C'
  $co.Select() | Out-Null
  ClickTab 'Vstavka'
  Shot '17-grafik'

  # Doiraviy diagramma (A11:B16)
  $co.Delete() | Out-Null
  $co2 = $ws.ChartObjects().Add(470, 14, 330, 270)
  $c2 = $co2.Chart
  $c2.ChartType = 5
  $c2.SetSourceData($ws.Range('A11:B16'), 2)
  $c2.HasTitle = $true; $c2.ChartTitle.Text = 'Bemorlar bo''limlar bo''yicha'
  $c2.SeriesCollection(1).HasDataLabels = $true
  $dl = $c2.SeriesCollection(1).DataLabels()
  $dl.ShowPercentage = $true; $dl.ShowValue = $false
  $co2.Select() | Out-Null
  Shot '17-krug'

  # Ustunli
  $co2.Delete() | Out-Null
  $co3 = $ws.ChartObjects().Add(470, 14, 330, 250)
  $c3 = $co3.Chart
  $c3.ChartType = 51
  $c3.SetSourceData($ws.Range('A11:B16'), 2)
  $c3.HasTitle = $true; $c3.ChartTitle.Text = 'Bo''limlar bo''yicha bemorlar soni'
  $c3.HasLegend = $false
  $co3.Select() | Out-Null
  Shot '17-ustun'
  $co3.Delete() | Out-Null

  # Sparklayn
  $sg = $ws.Range('G4:G9').SparklineGroups.Add(1, 'B4:F9')
  $sg.Points.Highpoint.Visible = $true
  $sg.Points.Highpoint.Color.Color = 255
  $ws.Range('G4').Select() | Out-Null
  $xl.ActiveWindow.ScrollColumn = 1
  ClickTab 'Vstavka'
  Shot '17-sparklayn'
}
finally { Stop-Xl $wb }
