import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('papercut-fixed.html','FIXED','● PAPERCUT NG/MF · 7 CVEs',
 'The PaperCut<br>patch is<br><span>out.</span>',
 'Chain of up to 4 flaws to RCE<br>on internet-facing servers.',
 [('26.x','→ 26.0.8','g'),('25.x','→ 25.0.15','g'),('24.x & older','no fix · move to 26.0.8','r'),('worst','CVE-2026-160619 · 9.2','r'),('then','check IoCs · stay offline','g')],
 'for zero-days explained', 'green', 100)
