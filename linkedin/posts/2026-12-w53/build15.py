import sys; sys.path.insert(0,'../2026-12-w52')
from gen import card
card('vim.html','HIGH','● VIM · PATCH OUT',
 'Open a file.<br>Commands run.<br><span>Update Vim.</span>',
 'A modeline turns terminal replies<br>into keystrokes.',
 [('cve','CVE-2026-160591 · High','y'),('needs','victim opens the file','y'),('hits','terminal Vim < 9.2.1608','r'),('bypasses','modelinestrict (on by default)','r'),('fix','9.2.1608 (9.2.1611 for all 6)','g')],
 'for zero-days explained', 'amber', 100)
