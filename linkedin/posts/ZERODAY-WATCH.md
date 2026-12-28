# Zero-day watch: posted zero-days waiting for a fix

User's standing order (Dec 25, verbatim): "ولو في اي حاجه من zero day انحلت تنزل بوست ليها علي طول في وقتها أنها انحلت و انحلت ازاي"
=> When a zero-day we posted about gets a fix (patch released, workaround, version), publish a follow-up post IMMEDIATELY (publishNow):
it's fixed, HOW (version numbers, patch/KB, workaround, what to do now), confirmed from the vendor advisory (link first in first comment).
Then move the row to "Fixed".

## Open (no fix yet)
| Zero-day | Our post | Expected fix | Where to check |
|---|---|---|---|
| PaperCut NG/MF (exploited, AI-assisted chains) | 6b2ec4f1cf03345deac097da (Dec 25) | 26.0.8 / 25.0.15 on Mon Dec 28 23:00 UTC; no fix for v24 and older | https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/ , BleepingComputer, Tenable FAQ |
| Windows SMB 3.1.1 CVE-2026-126983 (unpatched, not exploited; AES-GMAC nonce reuse) | 6b30fc318e6c5367a56a81b0 (Dec 27) | Windows update pending (Win 23H2+, Server 2022/2025); Samba fixed 4.25.3/4.24.10/4.23.14 | https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126983 , BleepingComputer |
| Cacti 1.2.0–1.2.31 auth bypass GHSA-qpc4-4j9q-wc9g (unpatched, not exploited, public PoC; nginx without PHP file check) | 6b329b4f4de5013829e7f7fd (Dec 28) | No fixed release yet; suggested patch in advisory | https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g , https://github.com/Cacti/cacti/releases |

## Fixed at the time we posted (no follow-up needed)
- Trellix HX (patch Dec 7), ServiceNow CVE-2026-138442, Quantum CatDV 10.8.1, Movable Type, Anacron 2.3-53.1, iOS 27.3.1
