# 2026-12-18T20:00:00 Cairo · image iis2bleed.png

FIRST COMMENT:
Sources:
Microsoft advisory: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705
Researchers' write-up: https://iis2bleed.com/
SecurityWeek: https://www.securityweek.com/microsoft-flags-in-the-wild-exploitation-of-iis2bleed-vulnerability/

---

The third IIS-related bug exploited this month. This one doesn't run code. It leaks the keys that let attackers run code.

IIS2Bleed (CVE-2026-145705, CVSS 7.5) is an out-of-bounds read in HTTP.sys, the Windows kernel driver under IIS. On Dec 16 Microsoft updated its advisory: "reliable evidence of exploitation." CISA added it to KEV with a Dec 19 deadline.

How it works:
↳ No login. A remote attacker sends crafted HTTP/2 or HTTP/3 requests with byte ranges
↳ After discarding an invalid range, HTTP.sys still uses the original count, so the response runs past the file buffer into adjacent memory
↳ That memory belongs to a privileged process

What can leak (per the researchers):
↳ ASP.NET machineKeys
↳ Connection strings
↳ Cached files and other users' page content

Why a "7.5" deserves attention: a leaked machineKey protects ViewState, which ASP.NET deserializes. Chain the two and you can get remote code execution. It can also crash the kernel.

What to do:
1. Install the December Patch Tuesday update on every IIS server
2. Can't patch yet? Temporarily disable HTTP/2 and HTTP/3 in HTTP.sys (test first, some apps depend on them)
3. If the server was exposed before patching: rotate machineKeys, connection strings and any secrets in config
4. Restrict IIS servers to trusted networks where you can

NemesIIS, CVE-2026-105519, and now IIS2Bleed. If you run IIS, December is the month to check everything twice.

How many IIS servers do you have facing the internet? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #Microsoft #infosec
