import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('sonicwall.html','SONICWALL','● EMERGENCY FIX · CVSS 9.8',
 'The VPN box<br>answers<br><span>anyone.</span>',
 'SMA 1000 CVE-2026-152654<br>auth bypass in the management REST API',
 [('reads','appliance config, no login','r'),('ssh_open','possible OS takeover','r'),('affected','12.4.x ≤ 12.4.3-03670','y'),('status','suspected attempts','y'),('fix','12.4.3-04052 + lock 8443','k')],
 'for zero-day alerts', 'red', 110)
