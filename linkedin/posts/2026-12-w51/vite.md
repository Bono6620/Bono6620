# 2026-12-16T17:00:00 Cairo · image vite.png

FIRST COMMENT:
Sources:
SecurityWeek: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/
Vite advisory: https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7

---

Attackers are stealing AI API keys from developers' laptops and servers. The way in: a Vite dev server left open to the network.

CVE-2026-140097 (CVSS 9.1) lets an unauthenticated attacker run code inside the Vite dev server process with a few HTTP requests.

The timeline is the scary part:
↳ Nov 9: Vite ships fixes, advisory includes PoC details
↳ Nov 30: CVE published. Exploitation started within 24 hours (VulnCheck)
↳ Some honeypots saw attacks ~2 weeks BEFORE the CVE existed
↳ Dec 11: CISA adds it to KEV, 3-day deadline

What they're after:
↳ OpenAI, Anthropic and Gemini keys, Claude and Codex credential files
↳ AWS, GCP, Kubernetes and GitHub tokens
↳ Unit 42 also saw a Rust loader dropping a Havoc Demon implant

Am I affected?
Only if the dev server is reachable from the network: --host, Docker port mappings, reverse proxies or port forwarding all count.

What to do:
1. Upgrade to 6.4.6, 7.3.8, 8.1.7, 8.2.5 or 8.3.7 (vite-plus 1.5.1)
2. Never expose a dev server to the internet
3. If one was exposed: rotate every long-lived key on that machine. Assume they're gone.

"It's just a dev server" is how a lot of breaches start.

Have you ever found a dev server exposed in your environment? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #DevSecOps #infosec
