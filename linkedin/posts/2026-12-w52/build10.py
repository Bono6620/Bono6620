from gen import card
card('onlyoffice.html','ONLYOFFICE','● ZERO-DAY · CISA KEV',
 'One setting<br>Windows ignores.<br><span>Linux obeys.</span>',
 'ONLYOFFICE Workspace CVE-2026-142119<br>ViewState RCE on Mono, no login',
 [('cvss','9.8','r'),('hit','/Auth.aspx → web shell','r'),('then','reverse SSH + escape recon','r'),('affected','Community Server < 12.9.0','y'),('fix','upgrade to 12.9.0+','k')],
 'for zero-day alerts', 'red', 100)
