# v3: realistic UI-screen scenes (built in HTML so the screens look like real screenshots), varied layouts.
# usage: python3 scene3.py out.html <kind> "TAG" "headline" "footer" rtl|ltr [layout]
import sys,random,os
out,kind,tag,h,foot,d=sys.argv[1:7]; layout=sys.argv[7] if len(sys.argv)>7 else 'bottom'
R=random.Random(hash(out)%1000)
FD=os.path.abspath('fonts')
ff=''.join(f"@font-face{{font-family:Cairo;font-weight:{w};src:url('file://{FD}/cairo-{s}-{w}-normal.woff2')}}" for w in (700,900) for s in ('arabic','latin'))
PAL={'windows':('#0a63c9','#7cc4ff'),'breach':('#ff3b4f','#ff8a96'),'phone':('#ff9f1a','#ffd08a'),'ransom':('#e50914','#ff6b6b'),'firewall':('#ff6a00','#ffb27a'),'linux':('#8b5cf6','#c4b5fd'),'ps':('#2f7fe0','#9cc9ff'),'py':('#f2c94c','#4b8bbe'),'mfa':('#e0245e','#ff9ab8'),'settings':('#22c55e','#86efac'),'kev':('#ef4444','#fca5a5'),'roadmap':('#14b8a6','#99f6e4'),'webconfig':('#a855f7','#e9d5ff')}
A,A2=PAL.get(kind,PAL.get(kind.split('_')[0],('#ef4444','#fca5a5')))
def bokeh(n,cols):
  return ''.join(f'<div style="position:absolute;left:{R.randint(-80,1080)}px;top:{R.randint(-80,1350)}px;width:{(s:=R.randint(40,180))}px;height:{s}px;border-radius:50%;background:{R.choice(cols)};opacity:{R.uniform(.08,.35):.2f};filter:blur({R.randint(4,22)}px)"></div>' for _ in range(n))
def lines(n,cols,w=(25,95)):
  return ''.join(f'<div style="height:9px;margin:9px 0;width:{R.randint(*w)}%;border-radius:4px;background:{R.choice(cols)};opacity:.85"></div>' for _ in range(n))
S={}
S['windows']=f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 60%,#4aa3ff 0%,#0b4fb3 35%,#05224f 70%,#020c1e 100%)"></div>
<div style="position:absolute;left:60px;top:60px;width:640px;height:400px;background:#0c0c0c;border:1px solid #333;border-radius:8px;box-shadow:0 20px 60px #000a;font:17px 'JetBrains Mono';color:#cfcfcf;overflow:hidden">
 <div style="height:36px;background:#1f1f1f;display:flex;align-items:center;padding:0 14px;font:14px Inter;color:#ddd;gap:10px"><span style="color:#5aa9ff">❯_</span> Administrator: Windows PowerShell<span style="margin-left:auto;letter-spacing:14px">— ☐ ✕</span></div>
 <div style="padding:14px 18px;line-height:1.55">PS C:\\&gt; Get-SmbConnection<br><span style="color:#888">ServerName  ShareName  UserName       Dialect</span><br>FS-01       C$         CORP\\svc_bkp   3.1.1<br>FS-01       ADMIN$     <span style="color:#ff5d5d">NT AUTHORITY</span>  3.1.1<br><span style="color:#ff5d5d">WARNING: SMB signing not required</span><br><span style="color:#ff5d5d">WARNING: relayed session established</span><br>PS C:\\&gt; <span style="background:#ccc">&nbsp;</span></div></div>
<div style="position:absolute;right:50px;top:300px;width:440px;background:#202020f2;border-radius:10px;box-shadow:0 20px 60px #000c;font:16px Inter;color:#fff;padding:20px 22px;border-left:5px solid #ff4d4f">
 <div style="display:flex;gap:12px;align-items:center;font-weight:700;font-size:17px"><span style="width:30px;height:30px;border-radius:50%;background:#ff4d4f;display:inline-flex;align-items:center;justify-content:center">!</span>Windows Security</div>
 <div style="margin-top:10px;font-weight:700">Threat detected: suspicious SMB activity</div>
 <div style="margin-top:6px;color:#bbb;font-size:14px">An unsigned session from 10.0.4.23 accessed ADMIN$. Action recommended.</div>
 <div style="margin-top:14px;display:flex;gap:10px"><span style="background:#0a63c9;padding:7px 16px;border-radius:5px;font-size:14px">Review</span><span style="background:#3a3a3a;padding:7px 16px;border-radius:5px;font-size:14px">Dismiss</span></div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:56px;background:#1c1c1ce8;display:flex;justify-content:center;align-items:center;gap:22px">{''.join(f'<div style="width:30px;height:30px;border-radius:7px;background:{c}"></div>' for c in ['#3c8cff','#ffd23f','#2bd96b','#ff6b6b','#9b8cff','#3ad0ff'])}</div>'''
S['breach']=f'''<div style="position:absolute;inset:0;background:#0b0f14"></div>
<div style="position:absolute;inset:0;padding:30px 34px;font:18px 'JetBrains Mono';color:#9fb3c8;line-height:1.6">
<span style="color:#58d68d">attacker@vps</span>:~$ curl -s https://cloud-mgmt/axis/services/AdminService -d @payload.xml<br>
<span style="color:#ff5d6c">[+] RCE confirmed · uid=0(root)</span><br>
<span style="color:#58d68d">attacker@vps</span>:~$ psql -h db-internal -c "SELECT email,device,token FROM customers"<br>
<div style="margin:10px 0;border:1px solid #233142;border-radius:6px;overflow:hidden">
<div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;background:#152131;color:#d6e4f0;padding:8px 12px;font-weight:700"><span>email</span><span>device</span><span>token</span></div>
{''.join(f'<div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;padding:6px 12px;border-top:1px solid #1b2836"><span>{R.choice("amsjklrt")}{"•"*R.randint(5,8)}@{R.choice(["corp","bank","health","gov"])}.com</span><span>{R.choice(["iPhone 15","Galaxy S24","Win11-LT","MacBook"])}</span><span style="color:#ff8a96">{"".join(R.choice("abcdef0123456789") for _ in range(6))}••••</span></div>' for _ in range(8))}
</div><span style="color:#ffcf5c">[*] exfiltrating 2.3 GB → 185.••.••.17</span>
<div style="margin-top:10px;height:16px;background:#1b2836;border-radius:8px;overflow:hidden"><div style="width:73%;height:100%;background:linear-gradient(90deg,#ff3b4f,#ff8a96)"></div></div></div>'''
S['phone']=f'''<div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 20%,#ffb347,#ff5e62 40%,#2b1055 85%)"></div>
<div style="position:absolute;left:0;right:0;top:70px;text-align:center;color:#fff;font:600 30px Inter">Tuesday, December 29</div>
<div style="position:absolute;left:0;right:0;top:105px;text-align:center;color:#fff;font:700 150px 'Inter Display'">9:41</div>
{''.join(f'<div style="position:absolute;left:40px;right:40px;top:{t}px;background:#ffffffd9;backdrop-filter:blur(10px);border-radius:26px;padding:20px 22px;font:18px Inter;color:#111;display:flex;gap:16px;box-shadow:0 10px 30px #0004"><div style="width:52px;height:52px;border-radius:13px;background:{c};flex:none"></div><div style="flex:1"><div style="display:flex;justify-content:space-between;font-weight:700;font-size:16px;color:#444"><span>{a}</span><span>now</span></div><div style="font-weight:800;margin-top:3px">{ti}</div><div style="color:#333;margin-top:2px">{b}</div></div></div>' for t,c,a,ti,b in [(330,'linear-gradient(#8e8e93,#3a3a3c)','SETTINGS','Security Response available','Install now to fix an actively exploited flaw.'),(470,'#25d366','WHATSAPP','Unknown device','Your account was opened on a new device.'),(610,'#ff3b30','MESSAGES','+1 (555) 0199','Your package is on hold. Confirm: bit.ly/…')])}'''
S['ransom']=f'''<div style="position:absolute;inset:0;background:#120000"></div>
<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,#0000 0 3px,#0003 3px 4px)"></div>
<div style="position:absolute;inset:0;padding:40px 44px;font:20px 'JetBrains Mono';color:#ffb3b3;line-height:1.55">
<div style="font:900 54px 'Inter Display';color:#ff2b2b;letter-spacing:1px">YOUR NETWORK<br>HAS BEEN ENCRYPTED</div>
<div style="margin-top:18px">All servers, backups and workstations were encrypted<br>with AES-256 + RSA-4096. 312 GB of data copied.</div>
<div style="margin-top:22px;display:flex;gap:16px">{''.join(f'<div style="border:2px solid #ff2b2b;border-radius:8px;padding:10px 16px;text-align:center"><div style="font:900 48px JetBrains Mono;color:#fff">{v}</div><div style="font-size:14px">{l}</div></div>' for v,l in [('02','DAYS'),('23','HOURS'),('59','MIN'),('41','SEC')])}</div>
<div style="margin-top:22px">Price doubles when the timer hits zero.</div>
<div style="margin-top:8px">BTC: bc1q••••••••••••••••••••7k2</div>
<div style="margin-top:18px;color:#ff6b6b">C:\\Finance\\Q4.xlsx.locked<br>C:\\HR\\payroll.db.locked<br>\\\\FS-01\\Backups\\full.vbk.locked</div></div>'''
S['firewall']=f'''<div style="position:absolute;inset:0;background:#f4f6f9"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:150px;background:#1f2937;padding:24px 18px;font:15px Inter;color:#9ca3af;line-height:2.4"><div style="color:#fff;font-weight:800;font-size:18px;margin-bottom:12px">EdgeGuard</div>Dashboard<br><span style="color:#fff">Threat Log</span><br>VPN<br>Policies<br>System</div>
<div style="position:absolute;left:150px;right:0;top:0;height:60px;background:#fff;border-bottom:1px solid #e5e7eb;display:flex;align-items:center;padding:0 24px;font:700 20px Inter;color:#111">Threat Log<span style="margin-left:auto;background:#fee2e2;color:#b91c1c;font-size:14px;padding:6px 12px;border-radius:20px">● 47 critical</span></div>
<div style="position:absolute;left:174px;right:24px;top:84px;background:#fff;border:1px solid #e5e7eb;border-radius:10px;font:15px Inter;color:#374151;overflow:hidden">
<div style="display:grid;grid-template-columns:90px 1fr 140px 110px;padding:12px 16px;background:#f9fafb;font-weight:700"><span>Time</span><span>Event</span><span>Source</span><span>Severity</span></div>
{''.join(f'<div style="display:grid;grid-template-columns:90px 1fr 140px 110px;padding:11px 16px;border-top:1px solid #f0f1f3"><span>05:{50-i:02d}</span><span>{e}</span><span style="font-family:JetBrains Mono;font-size:13px">{R.randint(23,212)}.{R.randint(1,250)}.••.{R.randint(2,250)}</span><span style="color:{c};font-weight:700">{s}</span></div>' for i,(e,s,c) in enumerate([('Auth bypass on /sslvpn/login','CRITICAL','#dc2626'),('Admin session created (no MFA)','CRITICAL','#dc2626'),('Config exported','HIGH','#ea580c'),('New local admin: support2','CRITICAL','#dc2626'),('Outbound tunnel opened','HIGH','#ea580c'),('Firmware check failed','MEDIUM','#ca8a04'),('Auth bypass on /sslvpn/login','CRITICAL','#dc2626'),('Login from new country','HIGH','#ea580c')]))}
</div>'''
S['linux']=f'''<div style="position:absolute;inset:0;background:#300a24"></div>
<div style="position:absolute;inset:0;padding:30px 34px;font:19px 'JetBrains Mono';color:#e6e6e6;line-height:1.6">
<span style="color:#8ae234">root@prod-db-02</span>:<span style="color:#729fcf">~</span># ls -la /lib/systemd/system | grep -v dpkg<br>
-rw-r--r-- 1 root root  412 Jan  3  <span style="color:#ff6b6b">dbus-helper.service</span><br>
<span style="color:#8ae234">root@prod-db-02</span>:<span style="color:#729fcf">~</span># cat /lib/systemd/system/dbus-helper.service<br>
[Service]<br>ExecStart=<span style="color:#ff6b6b">/usr/lib/.cache/.kworker -c 45.••.••.9:443</span><br>Restart=always<br>
<span style="color:#8ae234">root@prod-db-02</span>:<span style="color:#729fcf">~</span># stat -c %y /usr/lib/.cache/.kworker<br><span style="color:#fce94f">2025-12-27 03:14:07 (running 367 days)</span><br>
<span style="color:#8ae234">root@prod-db-02</span>:<span style="color:#729fcf">~</span># ss -tnp | grep kworker<br>ESTAB 0 0 10.0.2.15:51544 45.••.••.9:443 users:(("<span style="color:#ff6b6b">.kworker</span>",pid=811))<br>
<span style="color:#8ae234">root@prod-db-02</span>:<span style="color:#729fcf">~</span># <span style="background:#e6e6e6">&nbsp;</span></div>'''

PSW=lambda title,body:f"""<div style="position:absolute;inset:0;background:#012456"></div><div style="position:absolute;left:0;right:0;top:0;height:40px;background:#1f1f1f;display:flex;align-items:center;padding:0 16px;font:15px Inter;color:#ddd;gap:10px"><span style="color:#5aa9ff">❯_</span> {title}<span style="margin-left:auto;letter-spacing:14px">— ☐ ✕</span></div><div style="position:absolute;left:0;right:0;top:40px;bottom:0;padding:18px 22px;font:19px 'JetBrains Mono';color:#eee;line-height:1.55;white-space:pre">{body}</div>"""
Y='<span style="color:#ffff66">';Rd='<span style="color:#ff6b6b">';G='<span style="color:#7CFC9A">';Gy='<span style="color:#9fb0c8">';E='</span>'
S['ps_admins']=PSW('Administrator: Windows PowerShell',f"""PS C:\\&gt; {Y}Get-WinEvent{E} -FilterHashtable @{{
>>   LogName='Security'; Id=4720,4732 }} -MaxEvents 6
{Gy}TimeCreated          Id   Message{E}
29/12 03:12:41     4720  A user account was created
                         Account: {Rd}svc_update${E}
29/12 03:12:58     4732  Member added to Administrators
                         Member: {Rd}svc_update${E}
28/12 11:04:10     4732  Member added to Administrators
                         Member: CORP\\it.helpdesk
PS C:\\&gt; {Y}Get-LocalGroupMember{E} Administrators
{Gy}Name                    PrincipalSource{E}
WS-114\\Administrator    Local
CORP\\Domain Admins      ActiveDirectory
WS-114\\{Rd}svc_update${E}       {Rd}Local  ← who made this?{E}""")
S['ps_defender']=PSW('Administrator: Windows PowerShell',f"""PS C:\\&gt; {Y}Get-MpPreference{E} | Select Exclusion*

{Gy}ExclusionPath      :{E} {{C:\\Program Files\\Backup,
                      {Rd}C:\\Users\\Public\\Libraries{E},
                      {Rd}C:\\ProgramData\\svc{E}}}
{Gy}ExclusionExtension :{E} {{{Rd}.dll{E}, .log}}
{Gy}ExclusionProcess   :{E} {{{Rd}rundll32.exe{E}}}

PS C:\\&gt; {Y}Get-WinEvent{E} Microsoft-Windows-Windows Defender/
>> Operational | ? Id -eq 5007 | select -First 2
{Gy}TimeCreated         Id    Message{E}
29/12 02:41:07    5007  Exclusions\\Paths\\{Rd}C:\\ProgramData\\svc{E}
29/12 02:41:09    5007  Exclusions\\Processes\\{Rd}rundll32.exe{E}""")
S['ps_rdp']=PSW('Administrator: Windows PowerShell',f"""PS C:\\&gt; .\\{Y}rdp_logons.ps1{E} -Days 7
{Gy}Time               User              SourceIP        Type{E}
28/12 22:14:03   CORP\\admin       10.0.1.20       10
28/12 23:58:41   CORP\\{Rd}backup_svc{E}  {Rd}185.••.••.77{E}     10
29/12 00:02:12   CORP\\{Rd}backup_svc{E}  {Rd}185.••.••.77{E}     10
29/12 03:31:55   CORP\\{Rd}administrator{E} {Rd}45.••.••.190{E}    10

{Gy}Failed RDP logons (4625) last 24h:{E} {Rd}2,814{E}
{Gy}Top source:{E} {Rd}45.••.••.190  (1,902 attempts){E}
{Y}[!] Successful logon after brute force: administrator{E}""")
S['py_webshell']=f"""<div style="position:absolute;inset:0;background:#1e1e1e"></div><div style="position:absolute;left:0;right:0;top:0;height:40px;background:#2d2d2d;display:flex;align-items:center;padding:0 16px;gap:8px">{''.join(f'<span style="width:14px;height:14px;border-radius:50%;background:{c}"></span>' for c in ['#ff5f57','#febc2e','#28c840'])}<span style="margin-left:14px;font:15px Inter;color:#bbb">root@web-01: ~</span></div>
<div style="position:absolute;left:0;right:0;top:40px;bottom:0;padding:18px 22px;font:19px 'JetBrains Mono';color:#ddd;line-height:1.6;white-space:pre">{G}root@web-01{E}:~# python3 {Y}webshell_hunt.py{E} /var/www --days 7
{Gy}[*] scanning 18,442 files ...{E}
{Rd}[HIGH]{E} /var/www/html/wp-content/uploads/{Rd}cache.php{E}
       eval(base64_decode($_POST['x']))   modified 2d ago
{Rd}[HIGH]{E} /var/www/html/images/{Rd}thumb.phtml{E}
       system($_REQUEST['c'])             modified 3d ago
{Y}[MED]{E}  /var/www/html/admin/upload.php
       move_uploaded_file(...) no ext check
{Gy}[*] 2 likely webshells · 1 suspicious · 7 days{E}
{G}root@web-01{E}:~# <span style="background:#ddd">&nbsp;</span></div>"""
S['mfa']=f"""<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 20%,#3b0d24,#0b0710 70%)"></div>
<div style="position:absolute;left:0;right:0;top:70px;text-align:center;color:#fff;font:600 30px Inter">Tuesday, December 29</div>
<div style="position:absolute;left:0;right:0;top:105px;text-align:center;color:#fff;font:700 150px 'Inter Display'">2:07</div>
{''.join(f'<div style="position:absolute;left:{40+i*6}px;right:{40-i*6}px;top:{330+i*120}px;background:#ffffffe6;border-radius:26px;padding:18px 22px;font:18px Inter;color:#111;box-shadow:0 10px 30px #0006;opacity:{1-i*0.12:.2f}"><div style="display:flex;justify-content:space-between;font-weight:700;font-size:15px;color:#555"><span>AUTHENTICATOR</span><span>{["now","now","1m ago","1m ago","2m ago"][i]}</span></div><div style="font-weight:800;margin-top:4px">Approve sign-in?</div><div style="color:#333">corp\\\\you · {["Moscow, RU","Moscow, RU","Unknown","Moscow, RU","Unknown"][i]}</div></div>' for i in range(5))}"""
S['settings']=f"""<div style="position:absolute;inset:0;background:#f2f2f7"></div>
<div style="position:absolute;left:30px;right:30px;top:60px;font:800 44px Inter;color:#000">Security</div>
{''.join(f'<div style="position:absolute;left:24px;right:24px;top:{150+i*112}px;background:#fff;border-radius:18px;padding:22px 24px;display:flex;align-items:center;gap:18px;font:600 22px Inter;color:#111"><div style="width:42px;height:42px;border-radius:10px;background:{c}"></div><div style="flex:1">{t}<div style="font:400 16px Inter;color:#8e8e93;margin-top:3px">{sub}</div></div><div style="width:70px;height:42px;border-radius:21px;background:#34c759;position:relative"><div style="position:absolute;right:4px;top:4px;width:34px;height:34px;border-radius:50%;background:#fff"></div></div></div>' for i,(t,sub,c) in enumerate([("Stolen Device Protection","Face ID required away from home","#007aff"),("Automatic Updates","Security Responses","#8e8e93"),("Lockdown Mode","For high-risk users","#5856d6"),("SIM PIN","Stops SIM swap on stolen phone","#34c759"),("USB Accessories","Locked when screen is off","#ff9500"),("Advanced Data Protection","End-to-end iCloud","#ff2d55")]))}"""
S['kev']=f"""<div style="position:absolute;inset:0;background:#0f172a"></div>
<div style="position:absolute;left:0;right:0;top:0;height:64px;background:#111c34;border-bottom:1px solid #1e2a44;display:flex;align-items:center;padding:0 26px;font:800 22px Inter;color:#e2e8f0">Patch Queue<span style="margin-left:auto;font:600 15px Inter;color:#94a3b8">sorted by: <span style="color:#fca5a5">exploited first</span></span></div>
<div style="position:absolute;left:24px;right:24px;top:86px;font:16px Inter;color:#cbd5e1">
<div style="display:grid;grid-template-columns:1.5fr 80px 130px 150px;padding:12px 16px;color:#94a3b8;font-weight:700"><span>Vulnerability</span><span>CVSS</span><span>Exploited</span><span>Priority</span></div>
{''.join(f'<div style="display:grid;grid-template-columns:1.5fr 80px 130px 150px;padding:13px 16px;margin-bottom:8px;background:#111c34;border-radius:10px;border-left:4px solid {pc}"><span style="font-family:JetBrains Mono;font-size:15px">{n}</span><span style="font-weight:800;color:{cc}">{cv}</span><span style="font-weight:700;color:{ec}">{ex}</span><span style="font-weight:800;color:{pc}">{p}</span></div>' for n,cv,cc,ex,ec,p,pc in [("VPN auth bypass","7.5","#fbbf24","● KEV","#f87171","PATCH NOW","#ef4444"),("Firewall mgmt RCE","8.1","#fb923c","● KEV","#f87171","PATCH NOW","#ef4444"),("Mail gateway RCE","9.0","#f87171","● in the wild","#f87171","PATCH NOW","#ef4444"),("Lab server RCE","9.8","#f87171","no","#64748b","next cycle","#64748b"),("Print driver LPE","7.8","#fbbf24","no","#64748b","next cycle","#64748b"),("Old intranet XSS","6.1","#facc15","no","#64748b","backlog","#475569")])}</div>"""
S['roadmap']=f"""<div style="position:absolute;inset:0;background:#ffffff"></div>
<div style="position:absolute;left:40px;right:40px;top:40px;font:800 36px Inter;color:#111">🛡️ Blue Team — free roadmap</div>
<div style="position:absolute;left:40px;top:96px;font:500 18px Inter;color:#6b7280">0 EGP · 6 months · 1 hour a day</div>
{''.join(f'<div style="position:absolute;left:40px;right:40px;top:{150+i*82}px;display:flex;align-items:center;gap:18px;padding:16px 20px;border:1px solid #e5e7eb;border-radius:14px;font:600 21px Inter;color:#111;background:{"#f0fdfa" if d else "#fff"}"><div style="width:30px;height:30px;border-radius:8px;border:2px solid {"#14b8a6" if d else "#d1d5db"};background:{"#14b8a6" if d else "#fff"};color:#fff;display:flex;align-items:center;justify-content:center;font-size:18px">{"✓" if d else ""}</div><span style="flex:1">{t}</span><span style="font:600 15px Inter;color:#6b7280">{w}</span></div>' for i,(t,w,d) in enumerate([("Networking basics (Net Academy)","month 1",1),("Windows + Linux admin","month 1",1),("SC-900 on Microsoft Learn","month 2",1),("SOC Level 1 on TryHackMe","month 3",0),("SIEM: write your first detections","month 4",0),("MITRE ATT&amp;CK + log analysis","month 5",0),("Home lab + write-ups on LinkedIn","month 6",0)]))}"""
S['webconfig']=f"""<div style="position:absolute;inset:0;background:#1e1e1e"></div><div style="position:absolute;left:0;right:0;top:0;height:42px;background:#252526;display:flex;align-items:flex-end;padding-left:12px;gap:2px;font:15px Inter"><div style="background:#1e1e1e;color:#fff;padding:10px 18px">web.config</div><div style="color:#888;padding:10px 18px">Global.asax</div></div>
<div style="position:absolute;left:0;right:0;top:42px;bottom:0;padding:18px 0;font:18px 'JetBrains Mono';line-height:1.7;white-space:pre;color:#d4d4d4">{''.join(f'<div style="padding-left:16px;{"background:#5a1d1d" if hl else ""}"><span style="color:#858585;display:inline-block;width:44px">{i+1}</span>{l}</div>' for i,(l,hl) in enumerate([('<span style="color:#808080">&lt;?xml version="1.0"?&gt;</span>',0),('<span style="color:#569cd6">&lt;configuration&gt;</span>',0),('  <span style="color:#569cd6">&lt;system.web&gt;</span>',0),('    <span style="color:#569cd6">&lt;compilation</span> <span style="color:#9cdcfe">debug</span>=<span style="color:#ce9178">"false"</span>/&gt;',0),('    <span style="color:#569cd6">&lt;machineKey</span>',1),('      <span style="color:#9cdcfe">validationKey</span>=<span style="color:#ce9178">"7A1F9C04E2B8••••••••••••3D"</span>',1),('      <span style="color:#9cdcfe">decryptionKey</span>=<span style="color:#ce9178">"B04E91CC7F••••••••••••A2"</span>',1),('      <span style="color:#9cdcfe">validation</span>=<span style="color:#ce9178">"HMACSHA256"</span> /&gt;',1),('    <span style="color:#6a9955">&lt;!-- copied from a GitHub sample in 2019 --&gt;</span>',0),('  <span style="color:#569cd6">&lt;/system.web&gt;</span>',0),('<span style="color:#569cd6">&lt;/configuration&gt;</span>',0)]))}</div>"""

screen=S[kind]
side='right' if d=='rtl' else 'left'
hf="Cairo" if d=='rtl' else "'Inter Display'"
# layouts: device tilted on blurred desk with bokeh; headline block placement varies
if layout=='bottom':
  dev_css='left:70px;top:120px;width:940px;height:690px;transform:perspective(1800px) rotateX(6deg) rotateY(-8deg) rotateZ(1deg)'
  head_css=f'left:0;right:0;bottom:0;height:470px;background:linear-gradient(to bottom,transparent,#000e 30%,#000 60%);padding:150px 64px 0'
elif layout=='side':
  dev_css=f'{"left" if d=="rtl" else "right"}:-200px;top:150px;width:820px;height:1040px;transform:perspective(1800px) rotateY({"14" if d=="rtl" else "-14"}deg)'
  head_css=f'{side}:0;top:0;bottom:0;width:560px;background:linear-gradient({"to left" if d=="rtl" else "to right"},#000 55%,transparent);padding:400px 60px 0'
else: # top
  dev_css='left:80px;top:470px;width:920px;height:760px;transform:perspective(1800px) rotateX(-5deg) rotateY(7deg)'
  head_css='left:0;right:0;top:0;height:470px;padding:130px 64px 0;background:linear-gradient(#000 70%,transparent)'
if kind in ('phone','mfa','settings'):
  dev_css=('left:300px;top:110px;width:480px;height:980px;border-radius:70px;transform:perspective(1800px) rotateY(-12deg) rotateZ(-4deg)' if layout!='side' else f'{"left" if d=="rtl" else "right"}:20px;top:180px;width:470px;height:960px;border-radius:70px;transform:perspective(1800px) rotateY({"16" if d=="rtl" else "-16"}deg)')
frame='border:14px solid #0b0b0b;border-radius:70px' if kind=='phone' else 'border:16px solid #0b0b0b;border-bottom-width:30px;border-radius:18px'
html=f'''<html><head><style>{ff}body{{margin:0;width:1080px;height:1350px;overflow:hidden;position:relative;background:#050608}}</style></head><body>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,{A}55,transparent 60%),linear-gradient(#0d0f12,#050506)"></div>
{bokeh(26,[A,A2,'#ffffff','#3ad0ff'])}
<div style="position:absolute;left:-10%;right:-10%;bottom:-5%;height:45%;background:linear-gradient(#0000,#1a1410 40%,#0c0a08);transform:perspective(800px) rotateX(55deg);transform-origin:bottom"></div>
<div style="position:absolute;{dev_css};{frame};overflow:hidden;box-shadow:0 60px 120px #000,0 0 140px {A}55;background:#000">
 <div style="position:absolute;inset:0;overflow:hidden">{screen}</div>
 <div style="position:absolute;inset:0;background:linear-gradient(125deg,#ffffff26 0%,#ffffff08 28%,transparent 40%)"></div>
</div>
<canvas id="g" width="540" height="675" style="position:absolute;inset:0;width:1080px;height:1350px;opacity:.06;mix-blend-mode:overlay"></canvas>
<div style="position:absolute;inset:0;box-shadow:inset 0 0 200px #000c"></div>
<div style="position:absolute;{head_css};direction:{d};box-sizing:border-box">
 <div style="display:inline-block;background:{A};color:#fff;font:900 26px Inter;letter-spacing:2px;padding:8px 18px;border-radius:4px;direction:ltr">{tag}</div>
 <div style="margin-top:22px;color:#fff;font:900 {82 if layout!='side' else 70}px/1.12 {hf};text-shadow:0 4px 30px #000">{h}</div>
 <div style="margin-top:24px;display:flex;align-items:center;gap:14px;color:#e5e7eb;white-space:nowrap;font:700 {26 if layout!='side' else 19}px {hf}"><span style="width:60px;height:5px;background:{A};border-radius:3px;flex:none"></span><span>{foot}</span></div>
</div>
<script>let s=7;function r(){{s=(s*16807)%2147483647;return s/2147483647}}const g=document.getElementById('g').getContext('2d');const im=g.createImageData(540,675);for(let i=0;i<im.data.length;i+=4){{const v=r()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}}g.putImageData(im,0,0);</script>
</body></html>'''
open(out,'w').write(html)
