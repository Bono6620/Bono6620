# NemesIIS (image: nemesiis.png) — next free 09:00 or 17:00 slot
Source: https://www.securityweek.com/microsoft-nemesiis-vulnerability-exploited-within-hours-of-disclosure/
MSRC: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748

One HTTP request. No login. Code execution on your IIS server.

That's NemesIIS (CVE-2026-142748, CVSS 9.8), and attackers started using it within hours of Microsoft's December Patch Tuesday.

What's affected:
↳ ASP.NET apps on the classic .NET Framework that allow runtime compilation
↳ The researcher confirmed it on a fresh Windows + IIS install with the default site, no custom app needed
↳ ASP.NET Core and .NET 5+ are NOT affected

Why it's worse than it looks:
↳ It's a logic bug, not memory corruption, so exploits are reliable
↳ watchTowr and GreyNoise both saw in-the-wild exploitation
↳ Per OpenAI, the same code is shared by Exchange (unauthenticated RCE) and SharePoint (needs an account with edit rights)

What to do today:
1. Apply the December 2026 updates to every IIS server, starting with internet-facing ones
2. Restart the servers after patching, as Microsoft advises
3. Can't patch yet? Microsoft published interim Azure WAF rules
4. Don't forget third-party apps built on ASP.NET: they're in scope too

Found by Adam Kues (Searchlight Cyber) using Codex and OpenAI's models. AI-assisted bug hunting is real now, on both sides.

How many IIS servers do you think your org still has? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #Microsoft #infosec
