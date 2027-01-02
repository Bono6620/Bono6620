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
