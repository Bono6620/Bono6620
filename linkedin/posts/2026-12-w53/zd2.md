# 2026-12-25 publish now (zero-days) · image zd2.png

FIRST COMMENT:
Sources:
PaperCut (BleepingComputer): https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/
ServiceNow advisory KB3241765: https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765
CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
SecurityWeek: https://www.securityweek.com/cisa-calls-for-urgent-patching-of-servicenow-flaw-exploited-as-zero-day/

---

Two zero-days are being exploited right now. For one of them, the patch doesn't exist yet.

1️⃣ PaperCut NG / MF (print management)
↳ PaperCut says it is aware of targeted exploitation of internet-facing servers
↳ Attackers are using AI-generated, multi-step exploit chains. Reports came from security intel groups and Anthropic
↳ Versions 26.0.7 and 25.0.14 are affected. Fixes (26.0.8 and 25.0.15) ship December 28 at 23:00 UTC
↳ Version 24 and older won't get a fix: upgrade the branch
↳ Until then, PaperCut's advice is to block all internet access to the server, even if it disrupts the holidays
↳ Look for: rogue admin accounts, odd config changes, unfamiliar plugin files, tampered logs, suspicious outbound connections

2️⃣ ServiceNow AI Platform, CVE-2026-138442 (CVSS 9.3)
↳ Sandbox escape through unsafe reflection: remote, no login, code execution on the instance
↳ ServiceNow saw limited exploitation before the fix and notified affected customers
↳ Hosted instances are patched. Self-hosted: update Zurich, Australia, Brazil or Yokohama releases now
↳ CISA added it to KEV with a December 25 deadline plus forensic triage

One line from PaperCut stands out: automated bots now reverse engineer and weaponize fixes within 24 to 48 hours. The gap between "patch released" and "patch exploited" is basically gone.

Is your print server reachable from the internet? Most people never check 👇

🔔 Follow me for zero-days explained in plain English, the day they drop.

#cybersecurity #ZeroDay #infosec
