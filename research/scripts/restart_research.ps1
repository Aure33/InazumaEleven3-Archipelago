# (Re)lance le BizHawk de recherche de Claude avec la télécommande (ou une autre session Lua).
# Ne ferme que les EmuHawk de recherche qui jouent IE3 (« BizHawk-research » et « ie3_research ») : jamais celui de
# l'utilisateur, ni celui d'une session de recherche d'un autre jeu (IE1 et IE2 partagent le même BizHawk).
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1                  # relancer avec remote.lua
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1 -Lua <session>   # ex. trace_session.luases
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1 -NoStart         # seulement fermer
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1 -Rom ie3_spark.nds  # ROM DS de référence
param([switch]$NoStart, [string]$Lua = "$env:USERPROFILE\archipelago\ie3_research\remote.lua", [string]$Rom = "ie3_ogre_eu.3ds")
$research = "$env:USERPROFILE\archipelago"
Get-CimInstance Win32_Process -Filter "Name='EmuHawk.exe'" | ForEach-Object {
  if ($_.CommandLine -like "*BizHawk-research*" -and $_.CommandLine -like "*ie3_research*") { Stop-Process -Id $_.ProcessId; "ferme $($_.ProcessId)" } else { "laisse $($_.ProcessId)" }
}
Start-Sleep 3
if (-not $NoStart) {
  (Start-Process -FilePath "$research\BizHawk-research\EmuHawk.exe" -ArgumentList "--lua=$Lua", "$research\ie3_research\$Rom" -PassThru).Id
}
