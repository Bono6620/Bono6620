# 2026-12-23T09:00:00 Cairo · image deutz.png

FIRST COMMENT:
Sources:
Microsoft: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
Field Effect: https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz
SecurityWeek: https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/

---

Your users did everything right. They clicked "update". That was the attack.

Microsoft says attackers hijacked the domain that serves updates for SerDia, Deutz AG's official engine-diagnostic software. The main deutz.com site was not affected.

The timeline:
↳ Dec 2: first infections
↳ Dec 3: widespread distribution
↳ Dec 4: Field Effect flags it publicly
↳ 1,000+ devices across hundreds of organizations

What the updater dropped:
↳ VBScript stealers, a launcher, a PowerShell helper and DLLs
↳ Persistence through the all-users Startup folder
↳ Targets: browser cookies and logins, Credential Manager, DPAPI, registry hives, VPN and remote-access tools, SSH keys, AWS and git creds, Kubernetes/Docker/NPM configs, vault tokens, PowerShell history

The part that should worry every defender: Microsoft saw the collection script revised and re-delivered 7 times in under 2 hours. They link the campaign to an agentic offensive framework (AOF), likely derived from Artex. The updater became a remote control the attacker could re-tune at will.

Microsoft's advice:
1. Block or disable the updater until there's verified recovery guidance, including internal mirrors and deployment shares
2. Isolate affected devices, remove the persistence, rebuild
3. Rotate credentials, keys, sessions and tokens for every account that used those machines
4. Review devices that received the payload even with no execution logged. The scripts run at a later sign-in

Do you know which niche vendor updaters run on your engineering laptops? 👇

🔔 Follow me for supply chain attacks broken down for defenders.

#cybersecurity #supplychainsecurity #infosec
