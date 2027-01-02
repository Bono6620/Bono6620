import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('admins.html','POWERSHELL','● READ-ONLY · 3 CHECKS',
 'Who just<br>became<br><span>admin?</span>',
 'Local Administrators, local accounts,<br>and events 4720 / 4732.',
 [('check_1','Administrators members','k'),('check_2','enabled local accounts','k'),('check_3','4720 account created','y'),('check_4','4732 added to group','r')],
 'for blue-team scripts', 'blue', 112)
card('mfa.html','MFA FATIGUE','● T1621 · PUSH BOMBING',
 '20 prompts<br>at 2 AM.<br><span>Don\'t tap.</span>',
 'They already have your password.<br>They just need one "Approve".',
 [('user','deny + change password','r'),('user','report it to IT','y'),('company','number matching','k'),('company','rate-limit + alert SOC','k'),('admins','FIDO2 / passkeys','k')],
 'to stay protected', 'amber', 108)
card('webshell.html','PYTHON','● READ-ONLY · WEB ROOT',
 'Patched<br>is not<br><span>clean.</span>',
 'Find recently changed .php/.jsp/.aspx<br>with webshell-style calls.',
 [('scan','.php .jsp .aspx .ashx','k'),('window','changed in last 7 days','k'),('flag','eval · base64 · system','r'),('flag','Runtime · cmd.exe','r')],
 'for blue-team scripts', 'green', 112)
card('lessons.html','2026 · YEAR END','● 5 LESSONS',
 'December<br>taught me<br><span>5 things.</span>',
 'What I\'m taking into 2027<br>after a month of incidents.',
 [('1','the edge is the front door','r'),('2','days, not weeks','r'),('3','patched is not clean','y'),('4','CVSS is not risk','y'),('5','basics still win','k')],
 'for 2027 alerts', 'red', 108)
