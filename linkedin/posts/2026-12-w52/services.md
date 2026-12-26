# 2026-12-21T17:00:00 Cairo · image services.png

FIRST COMMENT:
Copy-paste version (read-only, run as admin) 👇

# 1) Auto-start services running from outside the usual folders
Get-CimInstance Win32_Service |
  Where-Object {
    $_.StartMode -eq 'Auto' -and $_.PathName -and
    $_.PathName -notmatch '(?i)^"?C:\\(Windows|Program Files)'
  } |
  Select-Object Name, DisplayName, State, StartName, PathName

# 2) Bonus: unquoted service paths with spaces (T1574.009)
Get-CimInstance Win32_Service |
  Where-Object {
    $_.PathName -and $_.PathName -notmatch '^"' -and
    ($_.PathName -split '\.exe')[0] -match ' '
  } |
  Select-Object Name, StartMode, PathName

---

Scheduled tasks, Run keys, WMI... and the one people forget: services.

Creating a Windows service is one of the oldest persistence tricks (MITRE T1543.003). It starts at boot, usually runs as SYSTEM, and blends in with hundreds of legitimate entries in services.msc.

The tell is often the path.

Legit services almost always run from:
↳ C:\Windows\
↳ C:\Program Files\ or Program Files (x86)

A service set to start automatically from Temp, a user profile, or a random folder in ProgramData deserves a second look.

The script in the first comment does two read-only checks:
1. Auto-start services whose binary lives outside those folders
2. Bonus: unquoted service paths with spaces (T1574.009), a classic privilege escalation gap

How to read the output:
↳ Expect some noise. Microsoft Defender, for example, runs from C:\ProgramData\Microsoft\Windows Defender\Platform
↳ Check who signed the binary: Get-AuthenticodeSignature "<path>"
↳ Red flags: unsigned, odd name, created recently, running as LocalSystem from a writable folder

Nothing here changes the system. It just shows you what's there.

What's the strangest service you've ever found on a production box? 👇

🔔 Follow me for blue-team scripts you can run today.

#cybersecurity #PowerShell #blueteam
