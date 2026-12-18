# 2026-12-20T17:00:00 Cairo · document weekly-recap.pdf ("5 bugs attackers used this week")

FIRST COMMENT:
Sources:
NemesIIS: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
Fortinet: https://fortiguard.fortinet.com/psirt/FG-IR-26-290
Palo Alto: https://security.paloaltonetworks.com/CVE-2026-0342
Vite: https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7
Linux / CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

5 bugs attackers used this week. Swipe through before Monday's patch meeting.

1. NemesIIS (Microsoft IIS / ASP.NET): one request, no login, code execution. Exploited within hours.
2. FortiManager / FortiAnalyzer: unauthenticated RCE on the box that manages your firewalls.
3. Palo Alto PAN-OS SAML: crafted SAML response can reboot the firewall into maintenance mode. In CISA KEV.
4. Vite dev server: exposed dev servers are being raided for AI and cloud API keys.
5. Linux kernel: local user to root, exploit attempts seen against Ubuntu 24.04. In CISA KEV.

Notice the pattern: 3 of 5 are edge or management devices. Attackers go where one bug gets them the whole network.

Slide 7 is the triage order I'd use when the list is longer than the team.

Which of these five is actually in your environment? 👇

🔔 Follow me for a zero-day recap every week. Save this one for Monday.

#cybersecurity #zeroday #vulnerabilitymanagement
