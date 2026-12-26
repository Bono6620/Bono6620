from gen import card
# Sun Dec 20 09:00 — Apple (Arabic post, English card)
card('apple.html','APPLE · PATCH NOW','● 347 CVEs FIXED',
 '347 bugs.<br><span>One already<br>exploited.</span>',
 'iOS · macOS · Safari · visionOS · Xcode<br>Apple security updates, Dec 2026',
 [('exploited','CVE-2026-125350 (libxslt)','r'),('seen_in','Chrome attacks, not Apple','y'),('mac_rce','OpenSSH + CUPS','r'),('root','20 bugs via malicious app','y'),('fix','update every device today','k')],
 'for zero-day alerts', 'blue', 100)
# Mon Dec 21 09:00 — Fortinet
card('fortinet.html','FORTINET · EXPLOITED','● NO LOGIN NEEDED',
 'FortiManager<br><span>RCE, already<br>exploited.</span>',
 'CVE-2026-147577 · CVSS 9.6<br>FortiManager / FortiAnalyzer (+ Cloud)',
 [('bug','improper authentication','r'),('vector','crafted HTTP(S) request','r'),('fix','8.0.3 / 7.6.9','k'),('no_patch','admin IPs only / HTTP off','y'),('hunt','check Fortinet IOCs','k')],
 'for zero-day alerts', 'red', 100)
# Sun Dec 20 17:00 — weekly carousel
S=[]; T=8
def sl(*a, **k):
    n=len(S)+1; f=f'slide{n}.html'; card(f,*a, num=f'{n}/{T}', **k); S.append(f)
F='for weekly zero-day recaps'
sl('WEEKLY RECAP','● DEC 2026 · WEEK 51','5 bugs<br>attackers <span>used<br>this week.</span>','What broke, who\'s affected,<br>and what to do. Swipe →',[],F,'red',112)
sl('#1 · MICROSOFT','● HOURS TO EXPLOIT','NemesIIS<br><span>IIS / ASP.NET</span>','CVE-2026-142748 · CVSS 9.8',[('bug','unauth RCE, 1 request','r'),('scope','.NET Framework apps','y'),('safe','ASP.NET Core / .NET 5+','k'),('do','Dec updates + restart','k')],F,'red',110)
sl('#2 · FORTINET','● EXPLOITED','FortiManager<br><span>&amp; FortiAnalyzer</span>','CVE-2026-147577 · CVSS 9.6',[('bug','unauth RCE via HTTP(S)','r'),('fix','8.0.3 / 7.6.9','k'),('no_patch','admin IPs only','y'),('hunt','Fortinet IOCs','k')],F,'red',104)
sl('#3 · PALO ALTO','● CISA KEV','PAN-OS<br><span>SAML</span>','CVE-2026-0342 · CVSS 8.3',[('bug','SAML signature bypass','r'),('impact','reboot loop + SSRF','r'),('kev_due','Dec 24, 2026','y'),('do','patch / non-SAML auth','k')],F,'amber',120)
sl('#4 · VITE','● KEV · 3-DAY DEADLINE','Vite<br><span>dev server</span>','CVE-2026-140097 · CVSS 9.1',[('target','AI + cloud API keys','r'),('only_if','dev server on network','y'),('fix','8.3.7 / 8.2.5 / 7.3.8','k'),('do','rotate exposed keys','k')],F,'amber',120)
sl('#5 · LINUX','● CISA KEV','Linux<br><span>kernel</span>','CVE-2026-52910 · CVSS 7.8',[('bug','BPF reuseport UAF','r'),('impact','local user → root','r'),('seen','vs Ubuntu 24.04','y'),('do','update kernel + reboot','k')],F,'amber',120)
sl('TRIAGE','● MONDAY MORNING','How to<br><span>prioritise.</span>','Not every CVE is your fire.',[('1','edge devices first','k'),('2','in CISA KEV? jump the queue','k'),('3','no patch? restrict + hunt','y'),('4','keys exposed? rotate them','y')],F,'green',120)
sl('FOLLOW','● EVERY WEEK','Get this<br><span>every week.</span>','Zero-days, patches and blue-team<br>scripts, explained in plain English.',[('save','this post for Monday','k'),('share','with your SOC / IT team','k'),('follow','Mohamed Abo Elnour 🔔','y')],F,'green',120)
open('slides.txt','w').write('\n'.join(S))
