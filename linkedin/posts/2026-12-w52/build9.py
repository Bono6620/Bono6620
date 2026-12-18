from gen import card
card('iis2bleed.html','MICROSOFT','● EXPLOITED · CISA KEV',
 'Your IIS<br>leaks its<br><span>own keys.</span>',
 'IIS2Bleed · HTTP.sys CVE-2026-145705<br>out-of-bounds read, no login',
 [('leaks','machineKeys · conn strings','r'),('chain','machineKey → ViewState RCE','r'),('needs','HTTP/2 or HTTP/3 + ranges','y'),('fix','December Patch Tuesday','k'),('if_hit','rotate every secret','k')],
 'for zero-day alerts', 'blue', 110)
card('fortiweb.html','FORTINET','● EXPLOITED · CVSS 9.8',
 'The WAF<br>became the<br><span>way in.</span>',
 'FortiWeb CVE-2026-142383<br>path traversal → admin actions, no login',
 [('first_hit','2h after honeypot went up','r'),('stole','config, creds, TLS keys','r'),('then','sign-ins to internal apps','r'),('trap','patch keeps rogue admins','y'),('fix','patch + audit admin users','k')],
 'for zero-day alerts', 'red', 110)
