# Ferme proprement (WM_CLOSE) la fenêtre principale d'un EmuHawk, par son PID : BizHawk enregistre alors config.ini.
# Stop-Process (restart_research.ps1) le tue sans enregistrer ; CloseMainWindow ne marche pas quand la console Lua est
# ouverte (#18). Vérifier la ligne de commande du PID avant (ne fermer que son propre EmuHawk).
#   powershell.exe -ExecutionPolicy Bypass -File closewin.ps1 -ProcessId <pid>
param([int]$ProcessId)
Add-Type @"
using System; using System.Runtime.InteropServices; using System.Text;
public class CW {
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
}
"@
$found = @()
[CW]::EnumWindows({ param($h, $p) $id = 0; [void][CW]::GetWindowThreadProcessId($h, [ref]$id)
  if ($id -eq $ProcessId -and [CW]::IsWindowVisible($h)) { $s = New-Object Text.StringBuilder 512; [void][CW]::GetWindowText($h, $s, 512); $script:found += ,@($h, $s.ToString()) }; $true }, [IntPtr]::Zero) | Out-Null
foreach ($w in $found) { "fenetre : $($w[1])"; if ($w[1] -like '*- BizHawk') { [void][CW]::PostMessage($w[0], 0x10, [IntPtr]::Zero, [IntPtr]::Zero); "WM_CLOSE envoye" } }
