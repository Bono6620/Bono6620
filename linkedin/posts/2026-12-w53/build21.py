import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('breaches-1229.html','BREACHES','● DAILY BREACH ROUNDUP · DEC 29',
 '6 breaches.<br>How they<br><span>got in.</span>',
 'Confirmed by the companies,<br>reported by trusted outlets.',
 [('citrix','old Apache Axis 1.4 bug','r'),('japan','My Number · ~300K people','r'),('scylladb','zero-day → CI/CD → prod','r'),('ansible','Galaxy · GitHub tokens','y'),('lantern','VPN signing keys leaked','y'),('nexi','42K card transactions','y')],
 'for breaches explained daily', 'red', 100)
