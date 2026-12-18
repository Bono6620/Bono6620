import re, sys
from collections import Counter

LOG = sys.argv[1] if len(sys.argv) > 1 else "/var/log/auth.log"
THRESHOLD = 10
pattern = re.compile(r"Failed password for (?:invalid user )?\S+ from (\S+)")

hits = Counter()
with open(LOG, errors="ignore") as f:
    for line in f:
        m = pattern.search(line)
        if m:
            hits[m.group(1)] += 1

for ip, count in hits.most_common():
    if count >= THRESHOLD:
        print(f"[!] {ip:<16} {count} failed logins")
