# 2026-12-30T09:00:00 Cairo · image admins.png

FIRST COMMENT:
Copy-paste version (read-only, run as admin) 👇

# 1) Who is in local Administrators right now
Get-LocalGroupMember -Group 'Administrators' |
  Select-Object Name, ObjectClass, PrincipalSource
# If this errors on some machines, use: net localgroup administrators

# 2) Enabled local accounts
Get-LocalUser | Where-Object Enabled |
  Select-Object Name, LastLogon, PasswordLastSet, Description

# 3) Accounts created (4720) or added to a local group (4732) in the last 7 days
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4720,4732; StartTime=(Get-Date).AddDays(-7)} -ErrorAction SilentlyContinue |
  Select-Object TimeCreated, Id, @{n='Detail';e={($_.Message -replace '\s+',' ').Substring(0,[Math]::Min(300,($_.Message -replace '\s+',' ').Length))}}

---

After a breach, one of the first things attackers do is quietly add an account to the local Administrators group.

It's simple, it survives reboots, and it often stays there for months because nobody looks.

The 3 checks in the first comment answer:
↳ Who is in local Administrators right now?
↳ Which local accounts are enabled, and when did they last log in?
↳ Was any account created (event 4720) or added to a local group (event 4732) in the last 7 days?

How to read the output:
↳ Every admin should have a name you can tie to a person or a service. If you can't, that's your first question
↳ Watch for accounts that mimic real ones: "Adminstrator", "svc_backup1", "helpdesk$"
↳ A local account created on a server that nobody remembers creating = investigate today
↳ No 4720/4732 events at all? Check that auditing of account management is enabled, or you're blind here

Everything here is read-only. It changes nothing.

This pairs well with the scheduled-task and services checks from the last two weeks. Same idea: know what "normal" looks like, so the odd thing stands out.

How many local admins are on your average server? 👇

🔔 Follow me for blue-team scripts you can run today.

#Cybersecurity #PowerShell #ThreatHunting #Windows #BlueTeam
