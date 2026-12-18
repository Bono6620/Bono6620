import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('sshwatch.html','PYTHON · LINUX','● 15 LINES · READ-ONLY',
 'They failed<br>3 times.<br><span>Then got in.</span>',
 'A tiny script that reads auth.log and flags<br>SSH logins that came after brute force.',
 [('reads','/var/log/auth.log','k'),('counts','failed logins per IP','k'),('flags','success after failures','r'),('deps','none, stdlib only','k'),('mode','read-only, safe to run','k')],
 'for blue-team scripts', 'green', 104)
card('phone.html','MOBILE','● ANDROID · iOS',
 '5 settings.<br><span>10 minutes.</span>',
 'Phone settings that block most<br>of the attacks I write about.',
 [('1','update the OS','k'),('2','Stolen Device Protection','k'),('3','no unknown-source apps','y'),('4','audit Accessibility access','r'),('5','Lockdown / Advanced Prot.','y')],
 'for security tips', 'amber', 120)
