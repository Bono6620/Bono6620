import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('zd2.html','ZERO-DAYS','● PAPERCUT · SERVICENOW',
 'Two zero-days.<br>One has<br><span>no patch yet.</span>',
 'Both exploited in the wild.<br>Both on internet-facing servers.',
 [('papercut','NG/MF, patch Dec 28','r'),('do now','take it off the internet','y'),('servicenow','CVE-2026-138442, 9.3','r'),('bug','sandbox escape, no login','r'),('CISA due','Dec 25','y')],
 'for zero-days explained', 'red', 98)
