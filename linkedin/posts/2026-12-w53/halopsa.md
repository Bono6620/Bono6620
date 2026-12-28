# 2026-12-28 · image halopsa.png

FIRST COMMENT:
Sources:
Halo status page (patch + "take self-hosted offline"): https://status.haloservicesolutions.com/pages/63ef45da7ee94905308a1a4a
Huntress analysis, IOCs and mitigation: https://www.huntress.com/blog/halo2shell-halopsa
BleepingComputer: https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/

---
If you're an MSP running HaloPSA on your own server, take it offline and patch it. Attackers are already exploiting it.

"Halo2Shell" is a public exploit chain for HaloPSA, the ticketing and billing platform many MSPs and IT teams use. No CVE has been assigned yet.

What the exploit does (per Huntress):
→ Bypasses authentication, no login needed
→ Creates admin API keys and resets admin passwords
→ Escalates to SYSTEM on the server

Why it's so dangerous for MSPs:
→ HaloPSA stores customer data, passwords and API keys for integrations like Microsoft 365 and RMM tools
→ One compromised MSP server can be a path into every client environment downstream

Timeline:
→ Dec 27, 20:35 UTC: the exploit is published
→ About an hour later Halo confirms it as a zero-day and adds WAF rules. A second vulnerable endpoint is found
→ That night Halo takes all cloud customers offline across six regions
→ Dec 28, 06:25 UTC: every hosted instance is patched and back online. Halo found no evidence of a breach in its WAF logs
→ Dec 28 afternoon: Halo confirms attacks on unpatched self-hosted servers. Huntress saw 220+ exploit requests from 3 IPs

What to do now:
1. Cloud customers: Halo already patched you
2. Self-hosted: take the instance offline and apply the patch Halo published through its standard channels
3. Check for new admin API keys, password resets you didn't do, and unexpected admin accounts
4. Check web logs against the Huntress IOCs, especially /api/tickets and /api/kbarticle/vote
5. If anything looks off, rotate every credential HaloPSA stores (M365, RMM, integrations), not just its own passwords

Second MSP-platform zero-day from the same researcher this month, after N-able's 4EverAble2Shell. Attackers love tools that hold the keys to many networks at once.

Follow me for zero-days and critical patches, explained without the noise.

#cybersecurity #MSP #zeroday
