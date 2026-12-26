# 2026-12-23T17:00:00 Cairo · image kevpy.png

FIRST COMMENT:
# kev_watch.py · Python 3.9+, no dependencies
import json, sys, urllib.request
from datetime import date, timedelta

FEED = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
MY_VENDORS = {"microsoft", "cisco", "fortinet", "palo alto networks", "ivanti", "apple"}
DAYS = 7

with urllib.request.urlopen(FEED, timeout=30) as r:
    kev = json.load(r)

since = date.today() - timedelta(days=DAYS)
hits = [v for v in kev["vulnerabilities"]
        if date.fromisoformat(v["dateAdded"]) >= since
        and v["vendorProject"].lower() in MY_VENDORS]

for v in sorted(hits, key=lambda v: v["dueDate"]):
    flag = "RANSOMWARE" if v["knownRansomwareCampaignUse"] == "Known" else ""
    print(f'{v["cveID"]:<18} {v["vendorProject"]:<20} due {v["dueDate"]}  {v["product"]} {flag}')

print(f"\n{len(hits)} new KEV entries for your vendors in the last {DAYS} days")
sys.exit(1 if hits else 0)

---

CISA publishes a free list of vulnerabilities that are being exploited right now. Most teams find out about new entries from a news headline, days late.

Here's a 20-line Python script that checks it for you. It's in the first comment 👇

What it does:
↳ Pulls the official CISA KEV JSON feed (no API key, standard library only)
↳ Keeps entries added in the last 7 days
↳ Filters to the vendors YOU actually run
↳ Sorts by the federal remediation due date
↳ Flags entries CISA marks as used in ransomware campaigns
↳ Exits with code 1 when there's something new, so a CI job or scheduled task can alert on it

When I ran it on Dec 15, it returned 5 hits across Microsoft, Cisco, Fortinet and Palo Alto, including a .NET Framework flaw flagged for ransomware use.

How to use it:
1. Edit MY_VENDORS to match your asset inventory (names as CISA writes them)
2. Run it daily from Task Scheduler, cron or a pipeline
3. Pipe the output to Teams/Slack/email when the exit code is 1

KEV is not complete. It only lists what CISA has confirmed. But "confirmed exploited" is the strongest patch-priority signal you'll get for free.

What would you add: EPSS scores, or a match against your own asset list? 👇

🔔 Follow me for Python and PowerShell scripts you can use today.

#python #cybersecurity #vulnerabilitymanagement
