import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('mailcow.html','EXPLOITED','● MAILCOW · SOGO',
 'One webmail bug.<br>Every mailbox<br><span>on the server.</span>',
 'Pre-auth file read in SOGo, abused<br>in the wild. Fix: mailcow 2026-12b.',
 [('auth','none required','r'),('impact','master creds → all mailboxes','r'),('status','exploited · no CVE yet','r'),('fix','update to 2026-12b','g'),('then','rotate DOVECOT_MASTER_PASS','g')],
 'for zero-days explained', 'red', 100)
