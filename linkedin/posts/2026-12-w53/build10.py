import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('linuxpersist.html','PYTHON','● LINUX · THREAT HUNTING',
 'Where Linux<br>backdoors<br><span>hide.</span>',
 'A 30-line script that lists every<br>persistence spot changed recently.',
 [('cron','/etc/cron*, anacrontab, spool','y'),('systemd','units + user timers','y'),('shell','.bashrc, profile.d','y'),('ssh','authorized_keys','y'),('preload','/etc/ld.so.preload','r')],
 'for scripts that hunt attackers', 'green', 100)
