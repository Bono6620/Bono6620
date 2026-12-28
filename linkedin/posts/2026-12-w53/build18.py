import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('halopsa.html','EXPLOITED','● HALOPSA · HALO2SHELL',
 'One MSP server.<br>Every client<br><span>downstream.</span>',
 'Pre-auth chain to SYSTEM on<br>self-hosted HaloPSA. PoC public.',
 [('name','Halo2Shell · no CVE yet','r'),('auth','none required','r'),('result','admin API keys → SYSTEM','r'),('status','exploited · self-hosted','r'),('fix','patch out · cloud patched','g')],
 'for zero-days explained', 'red', 100)
