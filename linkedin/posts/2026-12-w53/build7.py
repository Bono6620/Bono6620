import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('anacron.html','BACKDOOR','● DEBIAN · UBUNTU · KALI',
 'Hidden in<br>Linux for<br><span>a whole year.</span>',
 'A backdoor in Anacron let its author<br>turn local access into root.',
 [('cve','CVE-2026-159651','r'),('versions','anacron 2.3-46 → 2.3-53','r'),('planted','Dec 18, 2025','y'),('found by','Google, Dec 23, 2026','y'),('fixed','2.3-53.1','g')],
 'for Linux security', 'red', 98)
