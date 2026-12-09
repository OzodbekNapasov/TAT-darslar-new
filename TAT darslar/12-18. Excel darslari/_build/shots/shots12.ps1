param([string]$Out)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class W {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int s);
}
"@
[W]::SetProcessDPIAware() | Out-Null
New-Item -ItemType Directory -Force $Out | Out-Null

$xl = New-Object -ComObject Excel.Application
$xl.Visible = $true
$xl.DisplayAlerts = $false
$wb = $xl.Workbooks.Add()
$h = [IntPtr]$xl.Hwnd
$xl.WindowState = -4143
[W]::ShowWindow($h, 1) | Out-Null
[W]::SetWindowPos($h, [IntPtr](-1), 60, 40, 1180, 700, 0x40) | Out-Null   # topmost, 1180x700 px
Start-Sleep -Milliseconds 800

function Shot($name) {
  [W]::SetWindowPos($h, [IntPtr](-1), 60, 40, 1180, 700, 0x40) | Out-Null
  [W]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 900
  $r = New-Object W+RECT
  [W]::DwmGetWindowAttribute($h, 9, [ref]$r, 16) | Out-Null
  $w = $r.R - $r.L; $hh = $r.B - $r.T
  $bmp = New-Object System.Drawing.Bitmap $w, $hh
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($r.L, $r.T, 0, 0, $bmp.Size)
  # Foydalanuvchi ismi va avatarini (sarlavha satri o'ng tomoni) fon rangi bilan yopish
  $bg = $bmp.GetPixel($w - 350, 18)
  $br = New-Object System.Drawing.SolidBrush $bg
  $g.FillRectangle($br, $w - 338, 3, 152, 30)
  $br.Dispose()
  $bmp.Save((Join-Path $Out "$name.png"), [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
  "saved $name ${w}x${hh}"
}

try {
  # ---------- 1-varaq: 1-variant jadvali ----------
  while ($wb.Worksheets.Count -gt 1) { $wb.Worksheets.Item($wb.Worksheets.Count).Delete() }
  $ws = $wb.Worksheets.Item(1)
  $ws.Name = 'Bemorlar'
  $xl.ActiveWindow.Zoom = 130
  $ws.Range('A1').FormulaLocal = "Terapiya bo'limi bemorlari"
  $hdr = @('№', 'F.I.Sh.', "Tug'ilgan sana", 'Jinsi', 'Palata')
  for ($i = 0; $i -lt 5; $i++) { $ws.Cells.Item(3, $i + 1).FormulaLocal = $hdr[$i] }
  $rows = @(
    @('Sobirov Javohir', '24.07.1972', 'Erkak', '9'),
    @("Saidov Ulug'bek", '24.02.1990', 'Erkak', '6'),
    @('Rustamova Feruza', '18.09.1955', 'Ayol', '5'),
    @('Saidova Dilnoza', '05.08.1968', 'Ayol', '11'),
    @('Yusupov Anvar', '19.12.1995', 'Erkak', '5'),
    @('Ismoilov Jasur', '12.12.1951', 'Erkak', '6'),
    @('Sobirova Nilufar', '03.07.1979', 'Ayol', '7'),
    @('Qodirova Shahnoza', '16.09.1987', 'Ayol', '2'))
  $ws.Range('A4').Value2 = 1
  $ws.Range('A4').AutoFill($ws.Range('A4:A11'), 2) | Out-Null   # xlFillSeries
  for ($r = 0; $r -lt 8; $r++) { for ($c = 0; $c -lt 4; $c++) { $ws.Cells.Item($r + 4, $c + 2).FormulaLocal = $rows[$r][$c] } }
  $ws.Range('A:E').EntireColumn.AutoFit() | Out-Null
  $ws.Range('A1').ColumnWidth = 5
  $ws.Range('B4').Select() | Out-Null
  $wb.Worksheets.Add([Type]::Missing, $ws) | Out-Null   # 2-varaq, Bemorlar dan keyin
  $ws.Activate()
  $ws.Range('B4').Select() | Out-Null
  Shot 'excel-oyna'

  # Katak manzili
  $ws.Range('C7').Select() | Out-Null
  Shot 'excel-manzil'
  # Diapazon
  $ws.Range('A3:E11').Select() | Out-Null
  Shot 'excel-diapazon'

  # ---------- Ma'lumot turlari ----------
  $t = $wb.Worksheets.Add([Type]::Missing, $ws)
  $t.Name = 'Turlar'
  $t.Activate()
  $xl.ActiveWindow.Zoom = 130
  $t.Range('A1').FormulaLocal = 'Kiritilgan qiymat'
  $t.Range('B1').FormulaLocal = 'Excel nima deb tushundi'
  $t.Range('A1:B1').Font.Bold = $true
  $vals = @(
    @('Rustamova Feruza', 'matn - chapga'),
    @('36,6', 'son - o''ngga'),
    @('36.6', 'MATN! (nuqta bilan kasr)'),
    @('05.03.1985', 'sana - o''ngga'),
    @('05,03,1985', 'MATN! (vergul bilan sana)'),
    @('12 kg', 'MATN! (harf bor)'),
    @('=2+3', 'formula - natija 5'))
  for ($i = 0; $i -lt $vals.Count; $i++) {
    $t.Cells.Item($i + 2, 1).FormulaLocal = $vals[$i][0]
    $t.Cells.Item($i + 2, 2).Value2 = $vals[$i][1]
  }
  $t.Range('B2:B8').Font.Italic = $true
  $t.Range('B2:B8').Font.Color = 0x666666
  $t.Range('A:B').EntireColumn.AutoFit() | Out-Null
  $t.Range('A1').ColumnWidth = 22
  $t.Range('A8').Select() | Out-Null
  Shot 'excel-turlar'

  # ---------- ##### ----------
  $ws.Activate()
  $ws.Range('C:C').ColumnWidth = 6
  $ws.Range('C5').Select() | Out-Null
  Shot 'excel-panjara'
  $ws.Range('C:C').EntireColumn.AutoFit() | Out-Null

  # ---------- Avtoto'ldirish ----------
  $f = $wb.Worksheets.Add([Type]::Missing, $wb.Worksheets.Item($wb.Worksheets.Count))
  $f.Name = 'Avtotoldirish'
  $xl.ActiveWindow.Zoom = 130
  $heads = @('1 (Ctrl bilan)', '1 (Ctrl siz)', 'Hafta kuni', 'Oy', 'Sana', 'Matn + son', 'Matn')
  $starts = @('1', '1', 'Понедельник', 'Январь', '01.12.2026', 'Palata 1', 'Hamshira')
  $types = @(2, 1, 0, 0, 0, 0, 0)   # 2=xlFillSeries 1=xlFillCopy 0=default
  for ($c = 0; $c -lt 7; $c++) {
    $f.Cells.Item(1, $c + 1).Value2 = $heads[$c]
    $f.Cells.Item(2, $c + 1).FormulaLocal = $starts[$c]
    $src = $f.Cells.Item(2, $c + 1)
    $dst = $f.Range($f.Cells.Item(2, $c + 1), $f.Cells.Item(9, $c + 1))
    $src.AutoFill($dst, $types[$c]) | Out-Null
  }
  $f.Range('A1:G1').Font.Bold = $true
  $f.Range('A2:G2').Interior.Color = 0xD9F2E2
  $f.Range('A:G').EntireColumn.AutoFit() | Out-Null
  $f.Range('G9').Select() | Out-Null
  Shot 'excel-avto'
}
finally {
  $wb.Close($false)
  $xl.Quit()
  [void][Runtime.InteropServices.Marshal]::ReleaseComObject($xl)
  [GC]::Collect()
}
