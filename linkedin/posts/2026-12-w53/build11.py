import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('smb.html','UNPATCHED','● WINDOWS SMB 3.1.1 · NO PATCH YET',
 'Forged SMB<br>signatures.<br><span>No patch yet.</span>',
 'Microsoft shared mitigations for an<br>unpatched Windows SMB flaw.',
 [('cve','CVE-2026-126983 · CVSS 7.4','r'),('bug','AES-GMAC nonce reuse','r'),('needs','MitM on SMB traffic','y'),('hits','Win 23H2+, Server 2022/2025','r'),('now','encrypt SMB or drop GMAC','g')],
 'for zero-days explained', 'red', 100)
