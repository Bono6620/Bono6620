# 2026-12-29 · image uitars.png · ZERO-DAY ByteDance UI-TARS CVE-2026-81735 PUBLISHED 14:55Z post 6b33c9c507beb8a09ce48708
idempotency_key: zeroday-uitars-2026-12-29

If you installed an MCP server from ByteDance's UI-TARS on any machine, check it today. Attackers are exploiting a CVSS 10.0 flaw, and the npm packages still ship the vulnerable code.

CVE-2026-81735 is missing authentication on a critical function. In HTTP mode, the MCP servers that ship with UI-TARS-desktop listen on every network interface and never ask for credentials. They expose tools like run_command and run_script, so anyone who can reach the port can run commands as the user running the server.

Why it's still open:
→ ByteDance merged a fix on GitHub, but never pushed it to npm
→ The GitHub project was archived on November 9
→ npm recorded about 24,000 downloads of the command and filesystem servers between August 27 and December 26
→ VulnCheck added it to its Known Exploited Vulnerabilities list

Affected npm packages:
↳ mcp-http-server 1.2.4
↳ @agent-infra/mcp-server-commands 1.2.29
↳ @agent-infra/mcp-server-filesystem 1.2.29

There's a second bug too (GHSA-h392-jwjc-v348, 9.6): DNS rebinding lets a malicious web page reach a server that only listens on localhost.

What to do now:
1️⃣ Find these packages on dev laptops, CI runners and servers, and remove them if you can
2️⃣ If you must keep one, start it with --host 127.0.0.1 and set the host explicitly
3️⃣ Block the port at the firewall
4️⃣ Check for unexpected child processes of the server, especially if it was reachable from the network

AI agents are getting shell access on our machines faster than we're adding authentication to them.

Do you have an inventory of the MCP servers running in your company? 👇
Follow me for zero-days explained in plain language.

#Cybersecurity #ZeroDay #AISecurity #SupplyChainSecurity #npm

## firstComment
Sources:
VulnCheck KEV advisory: https://www.vulncheck.com/advisories/ui-tars-desktop-agent-infra-mcp-servers-bind-every-interface-without-authentication-exposing-arbitrary-command-execution
Pluto Security research: https://pluto.security/blog/cvss-10-in-bytedance/
The Hacker News: https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html
