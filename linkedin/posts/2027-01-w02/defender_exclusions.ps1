# Defender exclusions audit. Run PowerShell as Administrator.
# Attackers add exclusions so their tools are never scanned.
$p = Get-MpPreference
$all = @(
  $p.ExclusionPath      | ForEach-Object { [pscustomobject]@{Type='Path';      Value=$_} }
  $p.ExclusionExtension | ForEach-Object { [pscustomobject]@{Type='Extension'; Value=$_} }
  $p.ExclusionProcess   | ForEach-Object { [pscustomobject]@{Type='Process';   Value=$_} }
) | Where-Object { $_.Value }
$bad = 'Temp|AppData|Public|ProgramData|Downloads|^[A-Za-z]:\\?$|\*|^\.?(exe|dll|ps1|bat|vbs|js)$'
$all | Select-Object Type, Value, @{n='Risky';e={$_.Value -match $bad}} |
  Sort-Object Risky -Descending | Format-Table -AutoSize

# When were exclusions changed? Event 5007 = Defender config changed
Get-WinEvent -FilterHashtable @{
  LogName='Microsoft-Windows-Windows Defender/Operational'; Id=5007 } `
  -MaxEvents 500 -ErrorAction SilentlyContinue |
  Where-Object { $_.Message -match 'Exclusions' } |
  Select-Object TimeCreated, @{n='Detail';e={
    ($_.Message -split "`n" | Where-Object { $_ -match 'New value' }) -join ' '}} |
  Format-Table -Wrap
