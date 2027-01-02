from gen import card
card('pingam.html','PING IDENTITY','● EXPLOITED · CISA KEV',
 'Sign up<br>as someone<br><span>you\'re not.</span>',
 'PingAM CVE-2026-133146 · CVSS 9.5<br>reserved-name sign-up → elevated access',
 [('hits','self-hosted, unhardened','r'),('when','self-registration in top realm','y'),('versions','7.0 – 8.1.1','y'),('kev_due','Dec 20 + forensic triage','r'),('now','turn off top-realm self-reg','k')],
 'for zero-day alerts', 'red', 104)
