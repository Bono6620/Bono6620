# 2026-12-28T09:00:00 Cairo · image sshwatch.png

FIRST COMMENT:
Copy-paste version (Python 3.8+, read-only) 👇

# ssh_watch.py (read-only). Run: sudo python3 ssh_watch.py /var/log/auth.log
import re, sys
from collections import Counter
F = re.compile(r"Failed \S+ for (?:invalid user )?\S+ from (\S+)")
A = re.compile(r"Accepted \S+ for (\S+) from (\S+)")
fails, hits = Counter(), []
for line in open(sys.argv[1], errors="replace"):
    if m := F.search(line):
        fails[m[1]] += 1
    elif (m := A.search(line)) and fails[m[2]]:
        hits.append(f"{m[2]} -> {m[1]} after {fails[m[2]]} fails")
for ip, n in fails.most_common(10):
    print(f"{ip:<40}{n} fails")
print("\n!! success after failures:", *hits or ["none"], sep="\n")

# RHEL/Fedora: /var/log/secure. Full version with users-per-IP and journalctl support is in my notes, ask in the comments.

---

The failed logins aren't the scary part. The one success after them is.

Every SSH server on the internet gets brute-forced. Thousands of "Failed password" lines a day is normal noise.

What actually matters:
↳ An IP fails 3, 30 or 300 times
↳ Then the same IP logs in successfully

That's either a user who finally remembered their password, or an attacker who just guessed it. You want to know which, today.

The script in the first comment (15 lines, Python standard library only):
↳ Reads auth.log
↳ Counts failed logins per IP and prints the top 10
↳ Flags every successful login from an IP that failed before

How to use the output:
↳ Top failing IPs: mostly noise, but a good reason to check fail2ban or firewall rules
↳ "Success after failures": check each one. Who is the user? Do you know that IP? Was it a password or a key?
↳ If it was a password login you can't explain: kill the session, rotate the password, and look at what that account did

The real fix is boring:
1. PasswordAuthentication no (keys only)
2. PermitRootLogin no
3. SSH not exposed to the whole internet if you can avoid it

Nothing in the script changes the system. It only reads the log.

Do you still allow password logins on any SSH server? Be honest 👇

🔔 Follow me for blue-team scripts you can run today.

#cybersecurity #Linux #Python
