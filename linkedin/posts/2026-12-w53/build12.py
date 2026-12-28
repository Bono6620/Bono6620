import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('activemq.html','CRITICAL','● APACHE ACTIVEMQ · PATCH OUT',
 'No login.<br>Code runs.<br><span>Patch ActiveMQ.</span>',
 'Unauthenticated RCE through the<br>WebSocket connector.',
 [('cve','CVE-2026-149118 · critical','r'),('needs','WS/WSS connector reachable','y'),('auth','runs before login checks','r'),('hits','5.14.0–5.19.12, 6.0.0–6.4.0','r'),('fix','5.19.13 or 6.4.1','g')],
 'for zero-days explained', 'red', 100)
