import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('schtasks.html','POWERSHELL','● MITRE T1053.005',
 'The task<br>that runs<br><span>every boot.</span>',
 'Hunt scheduled tasks that launch<br>script engines and LOLBins.',
 [('cmd','Get-ScheduledTask','k'),('flag','powershell · mshta · rundll32','y'),('flag','-enc · FromBase64 · http','y'),('look','\\Microsoft\\ path too','r'),('mode','read-only, safe to run','k')],
 'for blue-team scripts', 'green', 104)
card('machinekey.html','EXPLAINER','● ASP.NET · VIEWSTATE',
 'Leak one key.<br><span>Get a shell.</span>',
 'Why a machineKey leak is<br>worse than a password leak.',
 [('viewstate','state sent to the browser','k'),('protected','signed with machineKey','k'),('leaked','attacker signs his own','r'),('result','deserialization → RCE','r'),('fix','patch + ROTATE the key','y')],
 'for zero-day alerts', 'blue', 112)
