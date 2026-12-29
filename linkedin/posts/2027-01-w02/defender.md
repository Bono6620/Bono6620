# Tue 2027-01-12 09:00 · image defender.png

FIRST COMMENT:
defender_exclusions.ps1 (free to use):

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

---

Attackers don't always disable your antivirus. Often they just tell it to look away.

One line of PowerShell adds a Defender exclusion, and from then on everything in that folder, with that extension, or run by that process is never scanned. Ransomware groups and info-stealers do this all the time, and it rarely raises an alert.

Here's a free PowerShell script that audits it. It's in the first comment 👇

What it does:
↳ Lists every Defender exclusion: paths, extensions, processes
↳ Flags the risky ones: Temp, AppData, ProgramData, Downloads, a whole drive, wildcards, .exe/.dll/.ps1
↳ Pulls Defender event 5007 (configuration changed) to show WHEN exclusions were changed

How to run it:
Open PowerShell as Administrator and run .\defender_exclusions.ps1
(Since recent Windows builds, only admins can see exclusions at all.)

What to do with the results:
1. Every exclusion should have an owner and a reason. No owner, no exclusion.
2. A "Risky" exclusion added recently is an incident until proven otherwise.
3. Manage exclusions centrally (Intune/GPO) and alert on local changes. MDE customers can turn on Tamper Protection for exclusions.

Exclusions are one of the quietest ways to blind an endpoint. Five minutes to check.

When did you last review yours? 👇

🔔 Follow me for free scripts that help you hunt attackers.

#Cybersecurity #PowerShell #ThreatHunting #MicrosoftDefender #Windows
