import sys; sys.path.insert(0,'.')
from gen import card
card('exchange.html','ZERO-DAY','● EXPLOITED · NO PATCH',
 'Exchange <span style="white-space:nowrap">zero-day</span> under attack',
 'One crafted email. Opened in OWA. JavaScript runs in the browser.',
 [('cve','CVE-2026-145693','r'),('cvss','9.3','r'),('auth','none required','r'),('patch','not yet (SE)','y'),('fix','EM service / EOMT','k')],
 'for daily 0-day alerts','red',hsize=100)
card('iphone.html','iOS ALERT','● ACTIVE EXPLOITATION',
 'Old iPhone? <span>Update now.</span>',
 'Telegram & WhatsApp warn: just opening a website can be enough.',
 [('kits','Coruna, DarkSword','r'),('actor','Midnight Blizzard','r'),('whatsapp','iOS 15.5+ only','y'),('fixed in','iOS 26.3.1 / 18.7.6','k')],
 'for daily security alerts','amber',hsize=104)
card('sshwatch.html','PYTHON','● BLUE TEAM SCRIPT',
 'Catch <span>SSH brute force</span> in 14 lines',
 'Parse auth.log, count failed logins per IP, flag the noisy ones.',
 [('input','/var/log/auth.log','k'),('match','Failed password','y'),('group','by source IP','k'),('alert','>= 10 attempts','r')],
 'for daily scripts','green',hsize=100,num='SCRIPT · #03')
