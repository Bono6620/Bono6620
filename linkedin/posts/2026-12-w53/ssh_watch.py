#!/usr/bin/env python3
"""ssh_watch.py - read-only: who is brute-forcing SSH, and did anyone get in after failing?
Usage: sudo python3 ssh_watch.py [/var/log/auth.log]   (RHEL/Fedora: /var/log/secure)
Or:    journalctl -u ssh -u sshd --no-pager | python3 ssh_watch.py -
"""
import re, sys
from collections import Counter, defaultdict

FAIL = re.compile(r"Failed (?:password|publickey) for (?:invalid user )?(\S+) from (\S+)")
OK   = re.compile(r"Accepted \S+ for (\S+) from (\S+)")

path = sys.argv[1] if len(sys.argv) > 1 else "/var/log/auth.log"
src = sys.stdin if path == "-" else open(path, errors="replace")

fails, users, hits = Counter(), defaultdict(set), []
for line in src:
    if m := FAIL.search(line):
        user, ip = m.groups()
        fails[ip] += 1
        users[ip].add(user)
    elif m := OK.search(line):
        user, ip = m.groups()
        if fails[ip]:                      # success AFTER failures from the same IP
            hits.append((ip, user, fails[ip], line.strip()[:120]))

print("Top failing IPs:")
for ip, n in fails.most_common(10):
    print(f"  {ip:<40} {n:>6} fails  users tried: {len(users[ip])}")

print("\n!! Logins that succeeded after failures from the same IP:")
for ip, user, n, line in hits:
    print(f"  {ip} -> {user} (after {n} fails)\n     {line}")
if not hits:
    print("  none")
