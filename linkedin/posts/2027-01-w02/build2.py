import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('rdp.html','POWERSHELL','● WINDOWS · RDP',
 'Who logged<br>into your<br><span>server?</span>',
 'Every RDP login and every failed<br>attempt, from one script.',
 [('success','4624, logon type 10','g'),('failed','4625, grouped by source IP','r'),('shows','user, IP, time','y'),('needs','admin, no install','g')],
 'for scripts that hunt attackers', 'red', 100)
