from gen import card
# Sun: TeamCity
card('teamcity.html','CI/CD · EXPLOITED','● 1 DAY AFTER DISCLOSURE',
 'Disclosed Wed.<br><span>Exploited<br>Thursday.</span>',
 'JetBrains TeamCity On-Prem<br>CVE-2026-136858',
 [('cvss','9.1 CRITICAL','r'),('bug','auth bypass → fake build agent','y'),('impact','secrets + poisoned builds','r'),('fix','2026.1.7 / 2026.2.3 / 2026.3','k'),('no_update','security patch plugin','k')],
 'for zero-day alerts', 'red', 100)
# Tue: Acronis / backups
card('backups.html','BLUE TEAM · BACKUPS','● 2ND ZERO-DAY',
 'Attackers go<br><span>for your backups<br>first.</span>',
 'Acronis Backup plugin (cPanel/WHM)<br>CVE-2026-87887',
 [('status','EXPLOITED IN THE WILD','r'),('kev','added Dec 3 · due Dec 17','y'),('fixed','1.9.3.1031 (cPanel)','k'),('1.9.4.x','NO FIX YET → downgrade','r'),('check','plans + Backup Options','k')],
 'for blue-team breakdowns', 'amber', 96)
# Thu: carousel
S=[]
def sl(*a, **k):
    n=len(S)+1; f=f'slide{n}.html'; card(f,*a, num=f'{n}/8', **k); S.append(f)
sl('WEEKLY RECAP','● DEC 2026 · WEEK 49','5 bugs<br>attackers <span>used<br>this week.</span>','What broke, who\'s affected,<br>and what to do. Swipe →',[],'for weekly zero-day recaps','red',112)
sl('#1 · MITEL','● NO PATCH','MiCollab &amp;<br><span>MiVB SVI</span>','Advisory MISA-2026-0015 · Dec 2',[('status','ACTIVELY EXPLOITED','r'),('patch','NONE YET','r'),('affected','MiCollab ≤ 10.3.0.18','y'),('do','harden · off internet · hunt','k')],'for weekly zero-day recaps','red',110)
sl('#2 · JETBRAINS','● 1-DAY EXPLOIT','TeamCity<br><span>On-Premises</span>','CVE-2026-136858 · CVSS 9.1',[('bug','auth bypass','r'),('risk','build secrets + artifacts','r'),('fix','2026.1.7 / 2026.2.3 / 2026.3','k'),('also','restrict /app/agents','k')],'for weekly zero-day recaps','red',110)
sl('#3 · ACRONIS','● ZERO-DAY','Backup plugin<br><span>cPanel &amp; WHM</span>','CVE-2026-87887 · CVSS 7.5 · KEV Dec 3',[('bug','improper authorization','r'),('fixed','1.9.3.1031','k'),('1.9.4.x','no fix yet → downgrade','y'),('plesk','1.8.12.659 (manual)','k')],'for weekly zero-day recaps','amber',104)
sl('#4 · TYPO3','● CISA KEV','TYPO3<br><span>CMS</span>','CVE-2026-125160 · KEV Nov 30',[('status','exploited as zero-day','r'),('kev_due','Dec 14, 2026','y'),('do','patch to latest release','k')],'for weekly zero-day recaps','amber',120)
sl('#5 · REJETTO','● CISA KEV','Rejetto<br><span>HFS</span>','CVE-2026-61500 · KEV Nov 30',[('status','exploited','r'),('seen','used vs Check Point','y'),('do','remove if unused','k')],'for weekly zero-day recaps','amber',120)
sl('TRIAGE','● MONDAY MORNING','How to<br><span>prioritise.</span>','Not every CVE is your fire.',[('1','internet-facing first','k'),('2','in CISA KEV? jump the queue','k'),('3','no patch? isolate + hunt','y'),('4','touches secrets? rotate them','y')],'for weekly zero-day recaps','green',120)
sl('FOLLOW','● EVERY WEEK','Get this<br><span>every week.</span>','Zero-days, patches and blue-team<br>scripts, explained in plain English.',[('save','this post for Monday','k'),('share','with your SOC / IT team','k'),('follow','Mohamed Abo Elnour 🔔','y')],'for weekly zero-day recaps','green',120)
open('slides.txt','w').write('\n'.join(S))
