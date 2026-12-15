import json
P = {}
P['vite'] = dict(when='2026-12-16T17:00:00', img='vite.png', first="Sources:\nSecurityWeek: https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/\nVite advisory: https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7", text="""Attackers are stealing AI API keys from developers' laptops and servers. The way in: a Vite dev server left open to the network.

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

#cybersecurity #DevSecOps #infosec""")
P['paloalto'] = dict(when='2026-12-17T09:00:00', img='paloalto.png', first="Sources:\nPalo Alto advisory: https://security.paloaltonetworks.com/CVE-2026-0342\nSecurityWeek: https://www.securityweek.com/palo-alto-firewalls-targeted-via-newly-patched-saml-vulnerability/", text="""If your Palo Alto firewall uses SAML login, check it today. Attackers are already trying this one.

CVE-2026-0342 (CVSS 8.3): PAN-OS doesn't properly validate the signature on a SAML response. An unauthenticated attacker sends a crafted one and can:
↳ Make the firewall reboot into maintenance mode (repeat it, and your perimeter is down)
↳ Make the firewall send requests to internal services on their behalf

Who's affected:
↳ PA-Series and VM-Series firewalls
↳ Panorama (virtual and M-Series)
↳ Only if a SAML Authentication Profile is configured and active

Status:
↳ Palo Alto confirmed exploit attempts on unpatched devices without mitigations
↳ CISA added it to KEV on Dec 10. Federal deadline: Dec 24
↳ First PAN-OS fixes shipped Dec 9, more hotfixes planned for Dec 16

What to do:
1. Patch to the fixed PAN-OS release for your branch
2. Can't patch yet? Move GlobalProtect, admin login and Captive Portal to a non-SAML auth profile
3. Restrict the management interface and Captive Portal to trusted IPs only
4. Hunt: auth logs, unexpected reboots, and firewall-to-internal connections

Your firewall is the one device that has to be the most boring thing on the network.

Does your org still expose the firewall management interface to the internet? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #PaloAlto #infosec""")
P['wmi'] = dict(when='2026-12-17T17:00:00', img='wmi.png', first="""Copy-paste version (read-only, run as admin) 👇

# 1) Filters: WHEN it fires
Get-CimInstance -Namespace root\\subscription -ClassName __EventFilter |
  Select-Object Name, Query

# 2) Consumers: WHAT runs
Get-CimInstance -Namespace root\\subscription -ClassName CommandLineEventConsumer |
  Select-Object Name, CommandLineTemplate, ExecutablePath
Get-CimInstance -Namespace root\\subscription -ClassName ActiveScriptEventConsumer |
  Select-Object Name, ScriptingEngine, ScriptText

# 3) Bindings: which filter triggers which consumer
Get-CimInstance -Namespace root\\subscription -ClassName __FilterToConsumerBinding |
  Select-Object Filter, Consumer""", text="""Last week someone in my comments asked about the persistence technique most startup checks miss. Here it is: WMI event subscriptions.

(Thanks Ossama Hashim for the nudge.)

How it works:
↳ A filter says WHEN (e.g. "every time the system boots" or "every 5 minutes")
↳ A consumer says WHAT runs (a command line or a script)
↳ A binding ties them together

All three live in the root\\subscription WMI namespace. No file in a Startup folder, no Run key, no scheduled task. It survives reboots and runs as SYSTEM.

That's why it's MITRE T1546.003, and why attackers love it.

The check is three read-only PowerShell queries:
1. List __EventFilter: look at the Query, anything with odd timers or process triggers
2. List CommandLineEventConsumer and ActiveScriptEventConsumer: look at what actually executes
3. List __FilterToConsumerBinding: see what's wired to what

Full copy-paste version in the first comment 👇

Red flags:
↳ Consumers running powershell.exe with -enc / -w hidden
↳ Script consumers with VBScript or JScript blobs
↳ Names that look like vendor software but don't match anything you installed

A clean Windows box usually has only a built-in one or two (like "SCM Event Log Filter"). Anything else you can't explain? Start digging.

Want more checks like this? Tell me which persistence trick to cover next 👇

🔔 Follow me for blue-team scripts you can run today.

#cybersecurity #PowerShell #blueteam""")
json.dump(P, open('/tmp/claude-0/s/113249363808/scratchpad/posts.json','w'), ensure_ascii=False)
for k,v in P.items():
    open(f'{k}.md','w').write(f"# {v['when']} Cairo · image {v['img']}\n\nFIRST COMMENT:\n{v['first']}\n\n---\n\n{v['text']}\n")
    print(k, len(v['text']))
