# 2026-12-19T16:00:00 Cairo · image onlyoffice.png

FIRST COMMENT:
Sources:
ThreatsEye analysis: https://threatseye.io/blog/cisa-adds-actively-exploited-vcenter-and-onlyoffice-flaws-to-kev-catalog
CISA KEV catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---

Same config file. On Windows it's safe. On Linux it hands attackers a shell.

CVE-2026-142119 (CVSS 9.8) in ONLYOFFICE Workspace was exploited as a zero-day, and CISA added it to KEV on Dec 16.

The root cause is a runtime mismatch:
↳ The shipped Web.config sets enableViewStateMac="false" and defines no machineKey
↳ On Windows, .NET Framework 4.5.2+ ignores that and signs ViewState anyway
↳ On Linux, Mono (the default runtime, also in the official Docker image) honors it
↳ So an unauthenticated attacker sends a crafted __VIEWSTATE to /Auth.aspx, it gets deserialized with BinaryFormatter, and commands run as the ONLYOFFICE service account

What the attacker did in the observed intrusion (found by Barricade Cyber Solutions during incident response):
↳ Probed an older ONLYOFFICE CVE first, then used the new one
↳ Dropped a web shell
↳ Copied config files into the web root
↳ Looked for container escape paths
↳ Ran a reverse SSH client calling out over port 443

What to do:
1. Upgrade Community Server to 12.9.0 or later
2. Can't upgrade today? Set enableViewStateMac="true" in WebStudio/Web.config, add a unique random machineKey, restart
3. Hunt: bursts of POSTs to /Auth.aspx, unknown .aspx/.ashx/.config files under /var/www/onlyoffice/, outbound connections to unknown IPs
4. Take the admin surface off the internet if you can

The lesson goes beyond ONLYOFFICE: "secure by default" can depend on which runtime reads the config. Porting a .NET app to Linux? Check every setting Windows was quietly overriding.

Do you run any .NET apps on Mono or in Linux containers? 👇

🔔 Follow me for zero-day alerts explained in plain English.

#cybersecurity #Linux #infosec
