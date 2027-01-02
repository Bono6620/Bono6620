import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('adminer.html','CRITICAL','● ADMINER · PATCH OUT',
 'Login page.<br>Code runs.<br><span>Update Adminer.</span>',
 'Pre-auth RCE through the<br>PDO PostgreSQL driver.',
 [('id','GHSA-ppcf-545x-q33p · 9.8','r'),('auth','runs before password check','r'),('hits','Adminer up to 6.3.3','r'),('poc','in the advisory','y'),('fix','6.3.4 · re-create Docker','g')],
 'for zero-days explained', 'red', 100)
