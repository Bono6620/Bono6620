# Post 1: Mitel zero-day (image: post1.png)

Attackers are exploiting Mitel MiCollab right now, and there is no patch to install.

On Dec 2, Mitel confirmed active exploitation in MiCollab and MiVB SVI (advisory MISA-2026-0015). No CVE yet. No IOCs. No fix date.

Why this one is worse than it looks:

↳ The latest MiCollab release (10.3.0.18) is still listed as affected. If you patched in November, you are not covered.

↳ Last week CISA added five other MiCollab flaws to its KEV list. In one confirmed intrusion, the attacker had root in 30 minutes.

↳ Mitel's own mitigation breaks some features. You pick between downtime and exposure.

If you run it, here is what I would do today:

1. Take MiCollab and MiVB SVI off the open internet, or put them behind a VPN.
2. Apply Mitel's hardening scripts (KB000129466).
3. Hunt for new files under /pictures/ and unexpected outbound HTTPS.
4. See anything odd? Rotate the LDAP connector account.

A zero-day with no patch tests your network design, not your patching speed.

Would you accept the downtime, or stay exposed until the patch lands?

🔔 Follow me for zero-day alerts and blue-team breakdowns.

#cybersecurity #zeroday #infosec

---
First comment: Source: Mitel advisory MISA-2026-0015 + https://securityonline.info/mitel-micollab-mivb-svi-zero-day-exploited/

# Post 2: PowerShell persistence hunt (image: post2.png)

Malware that can't survive a reboot is a short problem. That's why persistence is one of the first things attackers set up.

Two of the most abused spots on Windows:

↳ Scheduled tasks (MITRE T1053.005)
↳ Registry Run keys (MITRE T1547.001)

The script in the image checks both. It only reads, so it's safe to run on a production machine.

What to look for in the output:

• A task created this week that nobody on your team remembers making
• Actions pointing to AppData, Temp or ProgramData
• powershell.exe with -enc or -w hidden in the arguments
• Names that copy real ones, like "GoogleUpdateTaskMachineCore1"
• Run values that launch scripts instead of signed programs

One hit isn't proof. It's a reason to grab the file hash and check it.

It doesn't cover services, WMI subscriptions or startup folders. That's part 2.

What's the strangest persistence trick you've seen in the wild?

🔔 Follow me for practical blue-team scripts every week. Copy-paste version in the first comment 👇

#cybersecurity #powershell #blueteam

---
First comment: the full script as text (same as the image).
