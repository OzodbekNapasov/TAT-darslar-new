param(
  [Parameter(Mandatory = $true)][long]$Hwnd,
  [Parameter(Mandatory = $true)][string]$Out,
  [int]$Delay = 0,
  [string]$Keys = "",
  [switch]$Dialog
)
# Excel oynasining skrinshotini oladi (DWM chegarasi bo'yicha), sarlavhadagi ism/avatarni yopadi.
# -Dialog: ochiq dialog bor (oldinga chiqarmaydi). -Keys: suratdan keyin yuboriladigan tugmalar (masalan "{ESC}").
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System; using System.Runtime.InteropServices;
public class CW {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern int GetClassName(IntPtr h, System.Text.StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int s);
}
"@
[CW]::SetProcessDPIAware() | Out-Null
if ($Delay -gt 0) { Start-Sleep -Milliseconds $Delay }
$h = [IntPtr]$Hwnd
if (-not $Dialog) {
  [CW]::SetWindowPos($h, [IntPtr](-1), 60, 40, 1180, 700, 0x40) | Out-Null
  [CW]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 700
}
$r = New-Object CW+RECT
[CW]::DwmGetWindowAttribute($h, 9, [ref]$r, 16) | Out-Null
$ox = $r.L; $oy = $r.T; $ex = $r.R; $ey = $r.B; $script:rects = New-Object System.Collections.ArrayList
if ($Dialog) {
  $pid0 = [uint32]0; [CW]::GetWindowThreadProcessId($h, [ref]$pid0) | Out-Null
  $cb = [CW+EnumProc]{ param($hh, $l)
    $p2 = [uint32]0; [CW]::GetWindowThreadProcessId($hh, [ref]$p2) | Out-Null
    if ($p2 -eq $pid0 -and [CW]::IsWindowVisible($hh)) {
      $sb = New-Object System.Text.StringBuilder 256; [CW]::GetClassName($hh, $sb, 256) | Out-Null
      $rq = New-Object CW+RECT; [CW]::DwmGetWindowAttribute($hh, 9, [ref]$rq, 16) | Out-Null
      if ($hh -ne $script:h -and $sb.ToString() -ne 'XLMAIN' -and ($rq.R - $rq.L) -gt 250 -and ($rq.B - $rq.T) -gt 150) {
        $rr = New-Object CW+RECT; [CW]::DwmGetWindowAttribute($hh, 9, [ref]$rr, 16) | Out-Null
        [void]$script:rects.Add(@($rr.L, $rr.T, ($rr.R - $rr.L), ($rr.B - $rr.T)))
        if ($rr.L -lt $script:ox) { $script:ox = $rr.L }; if ($rr.T -lt $script:oy) { $script:oy = $rr.T }
        if ($rr.R -gt $script:ex) { $script:ex = $rr.R }; if ($rr.B -gt $script:ey) { $script:ey = $rr.B }
      }
    }
    return $true }
  [CW]::EnumWindows($cb, [IntPtr]::Zero) | Out-Null
}
$mw = $r.R - $r.L
$w = $ex - $ox; $hh = $ey - $oy
$bmp = New-Object System.Drawing.Bitmap $w, $hh
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.Clear([System.Drawing.Color]::White)
$g.CopyFromScreen($r.L, $r.T, ($r.L - $ox), ($r.T - $oy), (New-Object System.Drawing.Size $mw, ($r.B - $r.T)))
foreach ($q in $script:rects) { $g.CopyFromScreen($q[0], $q[1], ($q[0] - $ox), ($q[1] - $oy), (New-Object System.Drawing.Size $q[2], $q[3])) }
$mx = $r.L - $ox; $my = $r.T - $oy
$bg = $bmp.GetPixel($mx + $mw - 350, $my + 18)
$br = New-Object System.Drawing.SolidBrush $bg
$g.FillRectangle($br, $mx + $mw - 338, $my + 3, 152, 30)
$br.Dispose(); $g.Dispose()
New-Item -ItemType Directory -Force (Split-Path $Out) | Out-Null
$bmp.Save($Out, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
if ($Keys -ne "") { Start-Sleep -Milliseconds 200; [System.Windows.Forms.SendKeys]::SendWait($Keys) }
"saved $(Split-Path $Out -Leaf) ${w}x${hh}"
