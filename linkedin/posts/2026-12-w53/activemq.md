# 2026-12-28 · image activemq.png

FIRST COMMENT:
Sources:
Apache ActiveMQ advisory (CVE-2026-149118): https://lists.apache.org/thread/6lfpmrkq32xy9k93md6k12jyjo7fnltq
ActiveMQ releases: https://activemq.apache.org/news/
CVE record: https://www.cve.org/CVERecord?id=CVE-2026-149118
The Hacker News: https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html

---
Your ActiveMQ password doesn't matter for this one. The bug runs before the login check.

Apache disclosed CVE-2026-149118, a critical flaw in ActiveMQ Classic.

What it does:
→ An attacker sends one crafted WebSocket upgrade request
→ The broker loads configuration the attacker controls
→ Code runs with the broker's privileges
→ No account needed. Authentication and authorization happen after the vulnerable code

Affected: 5.14.0 through 5.19.12, and 6.0.0 through 6.4.0
Fixed: 5.19.13 and 6.4.1 (already released)

The catch: a WS or WSS connector must be enabled and reachable. Apache says WebSockets are off by default, but older shipped configs (5.19.6, 6.2.5) had the connector on, listening on port 61614 on all interfaces. If you carried an old activemq.xml through upgrades, you may still have it on.

What to do now:
1. Upgrade to 5.19.13 or 6.4.1
2. Check your effective activemq.xml for a ws:// or wss:// transportConnector
3. If you don't use WebSockets, remove the connector
4. If you do, keep port 61614 (or whatever you set) off the internet and limited to known clients
5. Review the broker host for unexpected processes or config changes

Status: no public reports of exploitation yet, and it's not in CISA KEV. But an older ActiveMQ flaw was added to KEV in April amid active attacks, so don't wait on this one.

Follow me for zero-days and critical patches, explained without the noise.

#cybersecurity #ApacheActiveMQ #infosec
