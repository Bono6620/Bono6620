import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('edge.html','DECEMBER RECAP','● SECURITY APPLIANCES',
 'The boxes that<br>protect you were<br><span>the way in.</span>',
 'Under attack in December 2026.<br>All of them on the network edge.',
 [('cisco','ASA/FTD · Secure Email GW','r'),('fortinet','FortiManager · FortiWeb','r'),('barracuda','Email Security Gateway','r'),('palo_alto','PAN-OS SAML','y'),('sonicwall','SMA 1000 (suspected)','y')],
 'for zero-day alerts', 'red', 92)
card('roadmap.html','BLUE TEAM','● FREE · STEP BY STEP',
 'Start in<br>blue team<br><span>for $0.</span>',
 'The free path I would take<br>if I started again today.',
 [('1','networking + Linux basics','k'),('2','a free intro course','k'),('3','hands-on labs (free rooms)','y'),('4','MITRE ATT&CK + CISA KEV','y'),('5','write about what you learn','r')],
 'for career tips', 'green', 112)
