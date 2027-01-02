import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('defender.html','POWERSHELL','● DEFENDER · THREAT HUNTING',
 'The folder<br>your AV<br><span>never scans.</span>',
 'Attackers add Defender exclusions<br>so their tools are never checked.',
 [('reads','paths, extensions, processes','y'),('flags','Temp, AppData, C:\\, *, .exe','r'),('history','event 5007 config changes','y'),('needs','admin, no install','g')],
 'for scripts that hunt attackers', 'red', 100)
card('zeroday-ar.html','EXPLAINER','● ZERO-DAY · N-DAY · KEV',
 'Zero-day<br>isn\'t the<br><span>scary one.</span>',
 'The 3 words every security news<br>headline uses, in plain language.',
 [('zero-day','exploited before a fix exists','r'),('n-day','fix exists, not installed yet','y'),('KEV','CISA list: exploited for real','g')],
 'for security explained simply', 'red', 100)
