# 2026-12-28 · image rocket.png

FIRST COMMENT:
Sources:
Rocket Software advisory (CVE-2026-155261, fix 10.3.1.5): https://community.rocketsoftware.com/rocket-host-access-24/cve-2026-155261-rocket-te-web-rte-web-and-rocket-web-deployment-manager-wdm-security-vulnerabilities-update-36712
CISA KEV catalog (added Dec 28, due Dec 31): https://www.cisa.gov/known-exploited-vulnerabilities-catalog
NVD: https://nvd.nist.gov/vuln/detail/CVE-2026-155261

---
A web terminal emulator that lets anyone open TCP connections into your internal network, without logging in. Attackers are already using it.

CISA added CVE-2026-155261 in Rocket TE Web (RTE Web) to its Known Exploited Vulnerabilities catalog today. Rocket says it is aware of reported exploitation.

What the bug does:
→ RTE Web gives users mainframe (3270/5250) sessions in the browser over WebSocket
→ The WebSocket endpoint doesn't require authentication
→ An attacker can use the server as a proxy and connect to any host and port the server can reach
→ That includes mainframes and internal networks that were never meant to be reachable from outside

Who's exposed:
→ All RTE Web 10.x releases
→ Rocket Web Deployment Manager (WDM) used to manage RTE Desktop is also affected

What to do now:
1. Upgrade RTE Web to 10.3.1.5 (out since Dec 22)
2. If you use WDM, upgrade it to 10.3.1.5 too. RTE Desktop itself doesn't need an update
3. Change any mainframe credentials stored in RTE Web or WDM sessions, even if you already patched. Rocket recommends this
4. Review access and network logs from the RTE Web server: look for outbound connections to hosts and ports it doesn't normally talk to
5. Don't leave RTE Web exposed to the internet. Put it behind VPN or SSO

US federal agencies have until Dec 31. Everyone else should treat it the same way.

Follow me for zero-days and critical patches, explained without the noise.

#cybersecurity #zeroday #infosec
