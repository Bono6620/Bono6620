# 2026-12-24T17:00:00 Cairo · image cvss.png

FIRST COMMENT:
Sources:
CISA KEV catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
FIRST EPSS: https://www.first.org/epss/
Cisco SEG advisory (CVSS 6.5, rated critical): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW

---

If your patch queue is sorted by CVSS, you're probably fixing the wrong things first.

Cisco recently patched an exploited Secure Email Gateway bug with a CVSS of 6.5. The chain ends in root on the appliance, so Cisco rated it critical anyway. A "medium" in most dashboards.

CVSS measures how bad a bug COULD be. It says nothing about whether anyone is using it.

The order I'd use instead:

1. Is it in CISA KEV?
↳ Confirmed exploitation in the wild. This jumps the queue, whatever the score

2. What's the EPSS score?
↳ FIRST's model estimates the probability of exploitation in the next 30 days. Updated daily, free

3. Is it internet-facing?
↳ VPNs, firewalls, email gateways, web servers. The edge is where most initial access happens

4. How critical is the asset?
↳ A domain controller is not a kiosk PC

5. THEN look at CVSS
↳ Use it as a tie-breaker, not the starting point

A 9.8 on an isolated lab box can wait a sprint. A 6.5 in KEV on your email gateway can't wait the weekend.

Want the script? I shared a 20-line Python KEV watcher on Dec 23. It's on my profile.

How does your team prioritize today: CVSS, KEV, EPSS, or gut feeling? 👇

🔔 Follow me for vulnerability management that matches how attackers think.

#Cybersecurity #VulnerabilityManagement #PatchManagement #CISA
