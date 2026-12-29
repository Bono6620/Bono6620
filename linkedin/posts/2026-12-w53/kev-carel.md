# 2026-12-29 · image kev-carel.png · ZERO-DAY CISA KEV CAREL boss CVE-2026-149358 · EN PUBLISHED 19:23Z post 6b340894fe1024931081cae9
idempotency_key: kev-2026-12-29-carel
Hashtags: #Cybersecurity #ZeroDay #OTSecurity #ICS #CISA
firstComment: Sources:\nCAREL security advisory 26073 (fixed versions, compromise check, workaround): https://cmslr.carel.com/documents/d/global/202673_security_advisory\nCISA KEV catalog (added Dec 29, due Jan 1): https://www.cisa.gov/known-exploited-vulnerabilities-catalog\nNVD: https://nvd.nist.gov/vuln/detail/CVE-2026-149358

---CONTENT---
Attackers are logging into CAREL refrigeration and HVAC supervisors with a built-in admin account. The password is predictable.

CISA added CVE-2026-149358 in CAREL boss supervisors to its Known Exploited Vulnerabilities catalog today. CAREL rates it Critical (CVSS 9.3) and says exploitation was observed in November.

What an attacker gets:
↳ Full admin on the supervisor, with no prior login
↳ Read all supervision data
↳ Change set points, schedules and alarms on refrigeration and HVAC plants

Affected:
→ boss, boss one, boss micro: before Service Pack 1.15.0
→ boss mini: before Service Pack 1.15.0 hotfix 20260501
→ Software release 2.x is not affected

What to do now:
1. Save the device logs, then update right away to Service Pack 1.15.0 (or the hotfix for boss mini). It's on the CAREL KSA portal and has been since April/May
2. Look for privileged logins from unknown addresses, odd configuration changes, or unexpected apps
3. Signs of compromise? Contact CAREL PSIRT, then factory reset, reconfigure, and change every password
4. Can't update yet? Take it off the internet: VPN only, and firewall TCP 8443 on boss 1.x

The patch has been out for months. The real exposure is a controller nobody in IT knows is on the internet.

Follow me for zero-day alerts the day they land 🔔

#Cybersecurity #ZeroDay #OTSecurity #ICS #CISA
