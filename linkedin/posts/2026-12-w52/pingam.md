# 2026-12-19T09:00:00 Cairo · image pingam.png

FIRST COMMENT:
Sources:
SecurityWeek: https://www.securityweek.com/critical-ping-identity-vulnerability-exploited-in-attacks/
NVD: https://nvd.nist.gov/vuln/detail/cve-2026-133146
CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

What if anyone could sign up with a name your SSO server treats as special?

That's CVE-2026-133146 (CVSS 9.5) in Ping Identity PingAM (formerly ForgeRock AM), the server many companies use for login, SSO and federation. CISA added it to KEV on Thursday: exploited in the wild.

The flaw:
↳ Affects default, unhardened, self-hosted PingAM
↳ Only when self-service registration is exposed in the top-level realm
↳ An attacker registers a username that matches a reserved identity
↳ Result: temporary elevated access

Affected: PingAM 7.0.0 to 8.1.1 (several branches). Ping's advisory sits behind a support login, so no fixed release has been publicly confirmed yet. CISA gave federal agencies until Dec 20, with forensic triage.

This is the third exploited Ping Identity bug this month, after two in PingIDM.

What to do:
1. Check if self-service registration is enabled in your top-level realm. If you don't need it there, turn it off
2. Log in to Ping's support portal and follow the advisory for your version
3. Review accounts created through self-registration recently, especially any with names close to admin or system identities
4. Harden the install. "Default" settings on an identity server are a risk by themselves

Your identity provider is the key to every other system. Treat its config like production firewall rules.

Anyone here running ForgeRock / PingAM self-hosted? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #IAM #infosec
