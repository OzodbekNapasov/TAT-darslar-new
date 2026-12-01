# Haqiqiy Excel'ni boshqarish va skrinshot olish kutubxonasi (dot-source qiling: . .\lib.ps1)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System; using System.Runtime.InteropServices;
public class LW {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint dx, uint dy, uint d, UIntPtr e);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
}
"@
[LW]::SetProcessDPIAware() | Out-Null

$script:Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$script:Cap = Join-Path $script:Here 'capshot.ps1'
$script:Xl = $null
$script:Out = $null
# Oyna: ekranda (60,40), 1180x700 piksel. Lenta yorliqlarining x koordinatalari (oyna ichida, y=50)
$script:Tabs = @{ 'Fayl' = 31; 'Glavnaya' = 97; 'Vstavka' = 165; 'Risovanie' = 241; 'Razmetka' = 356; 'Formuly' = 466; 'Dannye' = 540; 'Recenz' = 636; 'Vid' = 720 }

function Start-Xl([string]$OutDir, [int]$Zoom = 130) {
  $script:Out = $OutDir
  New-Item -ItemType Directory -Force $OutDir | Out-Null
  $script:Xl = New-Object -ComObject Excel.Application
  $xl = $script:Xl
  $xl.Visible = $true; $xl.DisplayAlerts = $false
  $xl.WindowState = -4143
  $script:Hwnd = [long]$xl.Hwnd
  [LW]::SetWindowPos([IntPtr]$script:Hwnd, [IntPtr](-1), 60, 40, 1180, 700, 0x40) | Out-Null
  Start-Sleep -Milliseconds 800
  $wb = $xl.Workbooks.Add()
  while ($wb.Worksheets.Count -gt 1) { $wb.Worksheets.Item($wb.Worksheets.Count).Delete() }
  $xl.ActiveWindow.Zoom = $Zoom
  # Oddiy Excel ko'rinishi: Calibri 11
  $st = $wb.Styles.Item(1); $st.Font.Name = 'Calibri'; $st.Font.Size = 11
  return $wb
}

function Stop-Xl($wb) {
  try { $wb.Close($false) } catch {}
  try { $script:Xl.Quit() } catch {}
  [void][Runtime.InteropServices.Marshal]::ReleaseComObject($script:Xl)
  [GC]::Collect()
}

function Shot([string]$Name, [int]$Delay = 0) {
  [LW]::SetCursorPos(60 + 600, 40 + 690) | Out-Null; Start-Sleep -Milliseconds 500
  & powershell -NoProfile -ExecutionPolicy Bypass -File $script:Cap -Hwnd $script:Hwnd -Out (Join-Path $script:Out "$Name.png") -Delay $Delay
}

# Dialog ochib suratga olish: $Open dialogni ochadi (SendKeys); keyin sinxron suratga olinadi va {ESC} yuboriladi
function DialogShot([string]$Name, [scriptblock]$Open, [int]$Delay = 1800) {
  $outp = Join-Path $script:Out "$Name.png"
  try { & $Open } catch { Write-Host "dialog ochishda: $_" }
  Start-Sleep -Milliseconds $Delay
  & powershell -NoProfile -ExecutionPolicy Bypass -File $script:Cap -Hwnd $script:Hwnd -Out $outp -Delay 0 -Dialog
  [System.Windows.Forms.SendKeys]::SendWait('{ESC}')
  Start-Sleep -Milliseconds 700
}

# Lenta yorlig'ini sichqoncha bilan bosish (Tabs kalitlaridan biri)
function ClickTab([string]$Key) {
  $x = 60 + $script:Tabs[$Key]; $y = 40 + 50
  [LW]::SetCursorPos($x, $y) | Out-Null
  Start-Sleep -Milliseconds 150
  [LW]::mouse_event(2, 0, 0, 0, [UIntPtr]::Zero); [LW]::mouse_event(4, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 600
  [LW]::SetCursorPos(60 + 600, 40 + 690) | Out-Null   # sichqonchani chetga
}

function Keys([string]$k) { [LW]::SetForegroundWindow([IntPtr]$script:Hwnd) | Out-Null; [System.Windows.Forms.SendKeys]::SendWait($k); Start-Sleep -Milliseconds 500 }

function ClickAt([int]$x, [int]$y) {   # oyna ichidagi koordinata (1180x700 skrinshot sistemasi)
  [LW]::SetCursorPos(60 + $x, 40 + $y) | Out-Null
  Start-Sleep -Milliseconds 150
  [LW]::mouse_event(2, 0, 0, 0, [UIntPtr]::Zero); [LW]::mouse_event(4, 0, 0, 0, [UIntPtr]::Zero)
  Start-Sleep -Milliseconds 700
}
function MouseAway() { [LW]::SetCursorPos(60 + 600, 40 + 690) | Out-Null }

# Jadvalni to'ldirish: $rows — massivlar massivi; son — [double], qolgani matn; '=' bilan boshlansa formula (FormulaLocal)
function Fill($ws, [int]$r0, [int]$c0, $rows) {
  for ($r = 0; $r -lt $rows.Count; $r++) {
    for ($c = 0; $c -lt $rows[$r].Count; $c++) {
      $v = $rows[$r][$c]
      if ($null -eq $v) { continue }
      $cell = $ws.Cells.Item($r0 + $r, $c0 + $c)
      if ($v -is [string]) { if ($v.StartsWith('=')) { $cell.FormulaLocal = $v } else { $cell.Value2 = $v } }
      else { $cell.Value2 = [double]$v }
    }
  }
}
function Style($ws, [string]$hdr, [string]$all) {
  $ws.Range($hdr).Font.Bold = $true
  $ws.Range($all).Borders.LineStyle = 1
}
function Widths($ws, $w) { for ($i = 0; $i -lt $w.Count; $i++) { $ws.Columns.Item($i + 1).ColumnWidth = $w[$i] } }
