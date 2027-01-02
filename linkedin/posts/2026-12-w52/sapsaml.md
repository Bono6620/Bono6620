# 2026-12-18 breaking (publishNow) · image sapsaml.png

FIRST COMMENT:
Sources:
Onapsis: https://onapsis.com/blog/cve-2026-120017-sap-netweaver-saml-auth-bypass/
SecurityWeek: https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/

---

Imagine logging in to SAP as SAP* without a password. That's what attackers are now trying, automatically.

CVE-2026-120017 is a max-severity flaw in SAP NetWeaver AS ABAP, patched on SAP's November patch day. Onapsis now reports in-the-wild exploitation attempts, about a month after the fix.

The bug, in plain English:
↳ NetWeaver trusts SAML responses from your corporate Identity Provider for single sign-on
↳ It never checks the signature on those responses
↳ So an attacker can forge one and impersonate any existing user, including privileged ones

What the attacker needs:
↳ No credentials, no account at your IdP
↳ Just network access to a SAML endpoint and the name of an existing user

What Onapsis saw:
↳ Automated requests: download SAML metadata, open the Fiori launchpad, send forged SAML responses, in quick succession
↳ Unsigned responses naming standard privileged accounts like SAP* and DDIC
↳ Custom user agents, so tooling built for this bug. No public PoC yet
↳ Onapsis doesn't report successful logons

Why it matters: Fiori and SAP web front ends are often exposed to employees, partners and suppliers over the internet.

What to do:
1. Apply SAP's November NetWeaver patches now
2. Not using SAML SSO? Make sure SAML endpoints aren't exposed to the internet
3. Lock down standard users (SAP*, DDIC)
4. Hunt in logs: metadata downloads followed by SAML requests, SAML logins without an IdP round trip, bursts of SAML POSTs, admin logons from unexpected networks
5. On unpatched exposed systems: look for unknown users and role changes

Who owns SAP patching in your org: security, or the SAP basis team? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #SAP #infosec
