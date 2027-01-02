from gen import card
card('ciscoasa.html','CISCO','● EXPLOITED · CVSS 10',
 'Your VPN<br>is the<br><span>way in.</span>',
 'ASA / FTD CVE-2026-131524<br>remote code execution as root',
 [('needs','SSL VPN or IKEv2 RA VPN','y'),('vector','crafted HTTP requests','r'),('exploited','since November','r'),('workaround','none','y'),('fix','fixed releases since Sept','k')],
 'for zero-day alerts', 'red', 110)
