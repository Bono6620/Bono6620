from gen import card
card('turntag.html','ICS / OT','● DRAGOS · 10TH ICS MALWARE',
 'No exploit.<br>No password.<br><span>Just writes.</span>',
 'Turntag vs 300+ Rockwell PLCs<br>water · oil &amp; gas · manufacturing',
 [('targets','2,000+ exposed PLCs','r'),('water','100+ US utilities hit','y'),('method','normal PLC writes','r'),('changed','alarms · bypass · shutdown','r'),('fix','off internet, limit writers','k')],
 'for ICS/OT security', 'amber', 100)
card('ciscoseg.html','CISCO · EXPLOITED','● 3RD SINCE SEPTEMBER',
 'One email<br>header.<br><span>Root.</span>',
 'Cisco Secure Email Gateway<br>CVE-2026-131530 · CISA KEV',
 [('bug','anti-spam code injection','r'),('auth','none, remote','r'),('fix','anti-spam engine 3.13.3-118','k'),('workaround','none','y'),('if_hit','rebuild + rotate keys/creds','k')],
 'for zero-day alerts', 'red', 110)
