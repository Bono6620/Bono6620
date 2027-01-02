from gen import card
card('vcenter.html','VMWARE','● EXPLOITED · CISA KEV',
 '69 seconds<br>to dump<br><span>your SSO.</span>',
 'vCenter CVE-2026-123903 · CVSS 9.8<br>auth bypass in VMware Directory Service',
 [('exploited','5 days after disclosure','r'),('method','public PoC, AI-assisted','y'),('backdoor','admin user "svcmon"','r'),('stolen','SSO keys + 1,500 entries','r'),('fix','9.1.2 · 9.0.2.0300 · 8.0 U3m','k')],
 'for zero-day alerts', 'red', 110)
