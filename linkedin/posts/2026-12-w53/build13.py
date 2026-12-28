import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('cacti.html','UNPATCHED','● CACTI · NO PATCH YET',
 'No login.<br>New admin.<br><span>No patch yet.</span>',
 'Cacti auth bypass on nginx setups<br>without a PHP file check.',
 [('id','GHSA-qpc4-4j9q-wc9g · 9.8','r'),('needs','nginx + PHP-FPM, no file check','y'),('hits','Cacti 1.2.0 to 1.2.31','r'),('poc','public','r'),('now','add nginx file check','g')],
 'for zero-days explained', 'red', 100)
