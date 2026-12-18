from gen import card
card('barracuda.html','BARRACUDA','● EXPLOITED · CVSS 9.2',
 'The mail<br>filter<br><span>got rooted.</span>',
 'Barracuda ESG CVE-2026-151754<br>command injection via its own logs, no login',
 [('got','root on the appliance','r'),('left','persistent files','r'),('erased','log entries','r'),('nov_patch','does NOT fix this','y'),('fix','BNSF-40690 / 9.4.0.033','k')],
 'for zero-day alerts', 'red', 110)
