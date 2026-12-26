# 2026-12-25 publish now (zero-day) · image catdv.png

FIRST COMMENT:
Sources:
CISA KEV catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
SecurityWeek: https://www.securityweek.com/cisa-orders-urgent-fixes-for-two-quantum-catdv-zero-days/

---

Attackers found a way to simply create their own admin account. No password needed.

Two zero-days in Quantum CatDV, a media asset management server used by video and broadcast teams, are being exploited in the wild. CISA added both to its Known Exploited Vulnerabilities list.

↳ CVE-2026-156441 (CVSS 9.1): missing authentication on a critical function, abused to create administrator accounts
↳ CVE-2026-156442 (CVSS 7.7): SQL injection
↳ Quantum says exploitation can lead to command execution, access to sensitive data and changes to the server
↳ Affected: versions before 10.8.1
↳ CISA's deadline for US federal agencies: December 26

If you run CatDV:
1. Upgrade to 10.8.1 or later now
2. List every admin account and remove any you didn't create
3. Keep the server off the public internet, or behind a VPN
4. Check logs for new users and unexpected configuration changes

The pattern keeps repeating this month: niche servers that sit quietly on the edge, nobody watching them, until someone creates an admin account.

Do you know every app in your company that can create its own admin users? 👇

🔔 Follow me for zero-days explained in plain English, the day they drop.

#cybersecurity #ZeroDay #infosec
