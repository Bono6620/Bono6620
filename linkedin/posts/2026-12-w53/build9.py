import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('catdv.html','ZERO-DAY','● QUANTUM CATDV · CISA KEV',
 'Attackers made<br>themselves<br><span>admin.</span>',
 'Two zero-days in Quantum CatDV<br>media servers, exploited in the wild.',
 [('cve 1','CVE-2026-156441 · 9.1','r'),('bug','missing auth, admin creation','r'),('cve 2','CVE-2026-156442 · 7.7','r'),('bug','SQL injection','r'),('fix','10.8.1 · CISA due Dec 26','g')],
 'for zero-days explained', 'red', 100)
card('movabletype.html','EXPLOITED','● MOVABLE TYPE CMS · CISA KEV',
 'Your CMS<br>runs their<br><span>commands.</span>',
 'Movable Type flaws exploited<br>in the wild. Patch by Dec 26.',
 [('cve 1','CVE-2026-125615','r'),('bug','OS command injection','r'),('cve 2','CVE-2026-144980','r'),('bug','info disclosure','y'),('also','CVE-2026-139968, not in KEV yet','y')],
 'for zero-days explained', 'red', 100)
