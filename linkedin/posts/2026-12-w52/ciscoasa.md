# 2026-12-18 breaking (publishNow) · image ciscoasa.png

FIRST COMMENT:
Sources:
Cisco advisory (CVE-2026-131524): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV
Cisco advisory (VPN auth bypass bugs): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x
SecurityWeek: https://www.securityweek.com/code-execution-flaw-in-cisco-firewalls-exploited-in-attacks/

---

CVSS 10. Root on the firewall. And attackers have been using it since November.

Cisco confirmed active exploitation of CVE-2026-131524 in Secure Firewall ASA and FTD. CISA added it to KEV on Dec 16 and gave federal agencies until tomorrow (Dec 19) to patch AND do forensic triage.

How it works:
↳ Improper handling of an internal buffer
↳ Crafted HTTP requests either crash the device or run code as root
↳ No workaround

You're exposed if the device has either of these enabled:
↳ SSL VPN
↳ IKEv2 remote access VPN (with client services)
Secure Firewall Management Center (FMC) is not affected.

The uncomfortable part: the fix shipped back in September. Any ASA or FTD box still on an older release with VPN on is a target right now.

Fixed versions:
↳ ASA: 9.16.4.103, 9.18.4.94, 9.20.4.49, 9.22.3.26, 9.23.1.47, 9.24.1.26
↳ FTD: 7.0.10, 7.2.12, 7.4.8, 7.6.6, 7.7.13, 10.0.2, 10.1.0

And don't stop there. Cisco also disclosed 4 new SSL VPN bugs (found by Armadin and watchTowr) that the September releases do NOT fix, including login hijacking and connecting without authenticating. Those need ASA 9.20.4.54, 9.22.3.50 or 9.24.10.3, or the FTD hotfixes. Cisco says those 4 aren't known to be exploited.

What to do today:
1. Check the version on every ASA/FTD with VPN enabled
2. Upgrade to a release that covers BOTH advisories
3. If it was behind on patches, review logs for crashes and unexpected reboots, and treat it as possibly compromised

When was the last time your edge firewall got patched? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #Cisco #infosec
