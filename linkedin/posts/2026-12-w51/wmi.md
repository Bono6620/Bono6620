# 2026-12-17T17:00:00 Cairo · image wmi.png

FIRST COMMENT:
Copy-paste version (read-only, run as admin) 👇

# 1) Filters: WHEN it fires
Get-CimInstance -Namespace root\subscription -ClassName __EventFilter |
  Select-Object Name, Query

# 2) Consumers: WHAT runs
Get-CimInstance -Namespace root\subscription -ClassName CommandLineEventConsumer |
  Select-Object Name, CommandLineTemplate, ExecutablePath
Get-CimInstance -Namespace root\subscription -ClassName ActiveScriptEventConsumer |
  Select-Object Name, ScriptingEngine, ScriptText

# 3) Bindings: which filter triggers which consumer
Get-CimInstance -Namespace root\subscription -ClassName __FilterToConsumerBinding |
  Select-Object Filter, Consumer

---

Last week someone in my comments asked about the persistence technique most startup checks miss. Here it is: WMI event subscriptions.

(Thanks Ossama Hashim for the nudge.)

How it works:
↳ A filter says WHEN (e.g. "every time the system boots" or "every 5 minutes")
↳ A consumer says WHAT runs (a command line or a script)
↳ A binding ties them together

All three live in the root\subscription WMI namespace. No file in a Startup folder, no Run key, no scheduled task. It survives reboots and runs as SYSTEM.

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

#cybersecurity #PowerShell #blueteam
