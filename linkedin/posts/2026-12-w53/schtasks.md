# 2026-12-27T09:00:00 Cairo · image schtasks.png

FIRST COMMENT:
Copy-paste version (read-only, run as admin) 👇

# Scheduled tasks whose actions launch script engines / LOLBins, or look encoded
Get-ScheduledTask | Where-Object State -ne 'Disabled' | ForEach-Object {
  $t = $_
  foreach ($a in $t.Actions) {
    if ($a.Execute) {
      [pscustomobject]@{
        Task   = $t.TaskPath + $t.TaskName
        Author = $t.Author
        Run    = $a.Execute
        Args   = $a.Arguments
      }
    }
  }
} | Where-Object {
  $_.Run  -match '(?i)powershell|pwsh|cmd\.exe|wscript|cscript|mshta|rundll32|regsvr32' -or
  $_.Args -match '(?i)-enc|FromBase64|http'
} | Format-List

# Then check who signed what it runs:
# Get-AuthenticodeSignature "<path>"

---

Run keys get all the attention. Scheduled tasks quietly do the same job.

MITRE T1053.005. An attacker registers a task that runs at boot, at logon, or every few minutes. It survives reboots, can run as SYSTEM, and hides among 150+ legitimate tasks on a normal Windows box.

What gives it away is usually the action, not the name.

The script in the first comment lists enabled tasks whose action:
↳ Launches a script engine or LOLBin: powershell, cmd, wscript, cscript, mshta, rundll32, regsvr32
↳ Or has arguments with -enc, FromBase64, or a URL

How to read the output:
↳ Expect noise. Windows itself uses rundll32 in some built-in tasks
↳ Don't skip \Microsoft\Windows\. Attackers name tasks to blend in there on purpose
↳ Red flags: encoded commands, paths in Temp, AppData or ProgramData, a blank or odd Author, a task you can't tie to any installed software

Nothing here changes the system. It only shows what's there.

Pair it with last week's services check and the WMI one, and you've covered three of the most common Windows persistence spots.

What's the sneakiest task name you've ever found? 👇

🔔 Follow me for blue-team scripts you can run today.

#cybersecurity #PowerShell #blueteam
