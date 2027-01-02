# Thu 2027-01-14 09:00 · image rdp.png

FIRST COMMENT:
rdp_logons.ps1 (free to use):

# Who logged in over RDP, and who tried? Run as Administrator.
$since = (Get-Date).AddDays(-7)
function Get-Logons($id) {
  Get-WinEvent -FilterHashtable @{LogName='Security'; Id=$id; StartTime=$since} -EA SilentlyContinue |
  ForEach-Object { $d = @{ Time = $_.TimeCreated }
    ([xml]$_.ToXml()).Event.EventData.Data | ForEach-Object { $d[$_.Name] = $_.'#text' }
    [pscustomobject]$d }
}
"`n== Successful RDP logons (4624, type 10) =="
Get-Logons 4624 | Where-Object LogonType -eq '10' |
  Select-Object Time, @{n='User';e={"$($_.TargetDomainName)\$($_.TargetUserName)"}}, IpAddress |
  Sort-Object Time -Descending | Format-Table -AutoSize
"== Failed logons by source IP (4625, type 3/10) =="
# With NLA on, failed RDP shows as type 3
Get-Logons 4625 | Where-Object { $_.LogonType -in '3','10' -and $_.IpAddress -notin '-','::1','127.0.0.1' } |
  Group-Object IpAddress | Sort-Object Count -Descending |
  Select-Object -First 15 Count, Name, @{n='Users';e={($_.Group.TargetUserName | Sort-Object -Unique) -join ','}} |
  Format-Table -AutoSize

---

RDP is still one of the most common ways attackers get into Windows servers. Usually with a valid password, often at 3 AM, from an IP nobody recognizes.

Windows already logs every one of those logins. Most people just never look.

Here's a free PowerShell script that does the looking for you. It's in the first comment 👇

What it shows (last 7 days):
↳ Every successful RDP login (event 4624, logon type 10): time, user, source IP
↳ Failed logons grouped by source IP (event 4625), with the usernames each IP tried
↳ Covers NLA, where failed RDP attempts show up as logon type 3

How to read it:
↳ One IP, hundreds of failures, many usernames = password spraying
↳ Failures followed by a success from the same IP = investigate now
↳ A successful login at an odd hour, from an IP outside your ranges = ask the user, today

How to run it:
Open PowerShell as Administrator and run .\rdp_logons.ps1

Then fix the root cause:
1. RDP should never face the internet directly. Put it behind a VPN or an RD Gateway with MFA.
2. Turn on account lockout and NLA.
3. Forward 4624/4625 to your SIEM so you don't depend on someone running a script.

When did you last check who logs into your servers? 👇

🔔 Follow me for free scripts that help you hunt attackers.

#Cybersecurity #PowerShell #ThreatHunting #Windows #RDP
