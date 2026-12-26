# 2026-12-17T09:00:00 Cairo · image paloalto.png

FIRST COMMENT:
Sources:
Palo Alto advisory: https://security.paloaltonetworks.com/CVE-2026-0342
SecurityWeek: https://www.securityweek.com/palo-alto-firewalls-targeted-via-newly-patched-saml-vulnerability/

---

If your Palo Alto firewall uses SAML login, check it today. Attackers are already trying this one.

CVE-2026-0342 (CVSS 8.3): PAN-OS doesn't properly validate the signature on a SAML response. An unauthenticated attacker sends a crafted one and can:
↳ Make the firewall reboot into maintenance mode (repeat it, and your perimeter is down)
↳ Make the firewall send requests to internal services on their behalf

Who's affected:
↳ PA-Series and VM-Series firewalls
↳ Panorama (virtual and M-Series)
↳ Only if a SAML Authentication Profile is configured and active

Status:
↳ Palo Alto confirmed exploit attempts on unpatched devices without mitigations
↳ CISA added it to KEV on Dec 10. Federal deadline: Dec 24
↳ First PAN-OS fixes shipped Dec 9, more hotfixes planned for Dec 16

What to do:
1. Patch to the fixed PAN-OS release for your branch
2. Can't patch yet? Move GlobalProtect, admin login and Captive Portal to a non-SAML auth profile
3. Restrict the management interface and Captive Portal to trusted IPs only
4. Hunt: auth logs, unexpected reboots, and firewall-to-internal connections

Your firewall is the one device that has to be the most boring thing on the network.

Does your org still expose the firewall management interface to the internet? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #PaloAlto #infosec
