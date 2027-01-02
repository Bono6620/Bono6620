import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('rocket.html','EXPLOITED','● ROCKET TE WEB · CISA KEV',
 'Your terminal emulator<br>is now a <span>proxy.</span>',
 'No login needed to tunnel TCP<br>into networks you never exposed.',
 [('id','CVE-2026-155261','r'),('auth','none required','r'),('hits','all RTE Web 10.x','r'),('status','exploited · CISA KEV','r'),('fix','RTE Web / WDM 10.3.1.5','g')],
 'for zero-days explained', 'red', 100)
