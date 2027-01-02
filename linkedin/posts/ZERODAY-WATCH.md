# Zero-day watch: posted zero-days waiting for a fix

User's standing order (Dec 25, verbatim): "ولو في اي حاجه من zero day انحلت تنزل بوست ليها علي طول في وقتها أنها انحلت و انحلت ازاي"
=> When a zero-day we posted about gets a fix (patch released, workaround, version), publish a follow-up post IMMEDIATELY (publishNow):
it's fixed, HOW (version numbers, patch/KB, workaround, what to do now), confirmed from the vendor advisory (link first in first comment).
Then move the row to "Fixed".

## Open (no fix yet)
| Zero-day | Our post | Expected fix | Where to check |
|---|---|---|---|
| Windows SMB 3.1.1 CVE-2026-126983 (unpatched, not exploited; AES-GMAC nonce reuse) | 6b30fc318e6c5367a56a81b0 (Dec 27) | Windows update pending (Win 23H2+, Server 2022/2025); Samba fixed 4.25.3/4.24.10/4.23.14 | https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126983 , BleepingComputer |
| Cacti 1.2.0–1.2.31 auth bypass GHSA-qpc4-4j9q-wc9g (unpatched, not exploited, public PoC; nginx without PHP file check) | 6b329b4f4de5013829e7f7fd (Dec 28) | No fixed release yet; suggested patch in advisory | https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g , https://github.com/Cacti/cacti/releases |
| ByteDance UI-TARS MCP servers CVE-2026-81735 (CVSS 10, exploited per VulnCheck KEV; npm packages mcp-http-server 1.2.4, @agent-infra/mcp-server-commands/filesystem 1.2.29 unpatched; repo archived) | 6b33c9c507beb8a09ce48708 (Dec 29) | npm release with fix (unlikely, repo archived) | https://www.npmjs.com/package/@agent-infra/mcp-server-commands , https://www.vulncheck.com/advisories/ui-tars-desktop-agent-infra-mcp-servers-bind-every-interface-without-authentication-exposing-arbitrary-command-execution |

## Fixed at the time we posted (no follow-up needed)
- Trellix HX (patch Dec 7), ServiceNow CVE-2026-138442, Quantum CatDV 10.8.1, Movable Type, Anacron 2.3-53.1, iOS 27.3.1

## Fixed after we posted (follow-up published)
| Zero-day | Original post | Fix | Follow-up post |
|---|---|---|---|
| PaperCut NG/MF (7 CVEs, chained to RCE) | 6b2ec4f1cf03345deac097da (Dec 25) | 26.0.8 / 25.0.15, released Dec 28 23:00 UTC; v24 and older must move to 26.0.8 | 6b333d85103320df014979d6 (Dec 29 04:56 UTC) |
