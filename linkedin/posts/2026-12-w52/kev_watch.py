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
