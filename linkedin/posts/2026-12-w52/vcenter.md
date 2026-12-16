# 2026-12-16T20:00:00 Cairo (breaking, 3h after Vite) · image vcenter.png

FIRST COMMENT:
Sources:
Hive Pro: https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903
SecurityWeek: https://www.securityweek.com/critical-vmware-vcenter-flaw-exploited-in-ai-assisted-attack/
CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

69 seconds. That's how long an attacker needed to dump an entire vCenter SSO directory.

CVE-2026-123903 (CVSS 9.8) is an authentication bypass in the VMware Directory Service. Broadcom patched it on Nov 24, a public PoC appeared right away, and exploitation started 5 days later. CISA added it to KEV yesterday.

What Hive Pro observed, against an unpatched internet-facing vCenter:
↳ The attacker cloned the public PoC and stripped its safety checks and rollback, with AI assistance
↳ A failed LDAP bind left an admin identity on the session. Everything after that ran as admin
↳ Created a new admin user "Service Monitor" (svcmon) for persistence that survives patching
↳ Pulled 1,500+ SSO entries: users, groups, ACLs, certificates, identity provider settings, license keys
↳ Extracted the Kerberos master key and the STS SAML signing private key, enough to forge SAML tokens for any vCenter user (no forgery was seen)

What to do now:
1. Patch to vCenter 9.1.2, 9.0.2.0300 or 8.0 U3m
2. Take vCenter off the internet. Management planes don't belong there
3. Hunt for unknown members of the Administrators group, starting with svcmon. Patching does NOT remove a backdoor account
4. If anything looks off: treat the SSO signing keys as stolen. Rotate secrets and reset credentials

It's the second critical Directory Service auth bypass VMware patched in November. The first was exploited as a zero-day.

Is your vCenter reachable from the internet right now? Worth checking before tomorrow morning 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #VMware #infosec
