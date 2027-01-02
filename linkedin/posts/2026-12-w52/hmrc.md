# 2026-12-21 publish now (breaking) · image hmrc.png

FIRST COMMENT:
Sources:
ICO reprimand to HMRC: https://ico.org.uk/action-weve-taken/enforcement/2026/12/hm-revenue-customs/
HMRC response: https://www.gov.uk/government/publications/hmrcs-response-to-the-information-commission-report/hmrcs-response-to-the-information-commission-report-on-a-2023-data-incident
SecurityWeek: https://www.securityweek.com/british-tax-agency-data-breach-impacts-8-5-million/

---

A 2017 bug. Known since March 2023. Not patched. 8.5 million records stolen.

This week the UK's data regulator (ICO) reprimanded HMRC, Britain's tax agency, over a 2023 breach. The details are a textbook case:

↳ The way in: CVE-2017-10271 in Oracle WebLogic, patched by Oracle in October 2017
↳ HMRC knew about the flaw in March 2023, but held off patching because the system was due to move out of that data center by December 2023
↳ September 1, 2023: an attacker exploited it and pulled personal data, several times
↳ They stayed until October 25, 2023. Nobody noticed
↳ They also tried to move further with another Oracle bug (CVE-2020-2555, CVSS 9.8) and failed
↳ HMRC only found the theft after the UK's NCSC warned them in January 2024

What was taken: names, addresses and records of when people contacted HMRC. HMRC says no tax accounts were accessed and it found no fraud linked to the incident.

The ICO also noted the vulnerable system wasn't scanned or pen tested before the attack.

The lessons aren't new, which is exactly the point:
1. "We're migrating soon" is not a patch plan. Isolate it, patch it, or put a compensating control in front of it
2. Old systems waiting to be retired are the ones nobody watches
3. Scan everything, especially what you plan to switch off
4. If an outside agency has to tell you that you were breached, your detection has a gap

Does your company have a system that's "about to be retired" and still on the network? 👇

🔔 Follow me for breaches explained in plain English, with the lesson.

#cybersecurity #DataBreach #infosec
