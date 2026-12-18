# 2026-12-21T09:00:00 Cairo · image fortinet.png

FIRST COMMENT:
Sources:
Fortinet advisory FG-IR-26-290: https://fortiguard.fortinet.com/psirt/FG-IR-26-290
SecurityWeek: https://www.securityweek.com/fortinet-warns-of-exploited-fortimanager-vulnerability/

---

The box that manages all your Fortinet firewalls is being attacked. No login needed.

CVE-2026-147577 (CVSS 9.6) is an improper authentication bug in FortiManager and FortiAnalyzer. An unauthenticated attacker sends crafted HTTP or HTTPS requests and gets remote code execution.

Fortinet's own words: "found being exploited in the wild on FortiManager."

Why this one hurts:
↳ FortiManager pushes config to every firewall it manages
↳ Owning it means seeing, and possibly changing, your whole perimeter
↳ Some fixes have been available since Nov 30. If you skipped them, you are the target

Affected:
↳ FortiManager, FortiAnalyzer, and their Cloud versions before 8.0.3 / 7.6.9

What to do:
1. Upgrade to 8.0.3 or 7.6.9
2. Can't patch yet? Allow connections only from admin IPs, or disable the HTTP/HTTPS interface
3. Check the IOCs Fortinet published in the advisory
4. While you're there: Fortinet also fixed CVE-2026-149137 (9.8, path traversal) in the same products, plus critical bugs in FortiWeb and FortiAuthenticator

A management plane on the internet is a gift to attackers.

Is your FortiManager reachable from outside? Be honest 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #Fortinet #infosec
