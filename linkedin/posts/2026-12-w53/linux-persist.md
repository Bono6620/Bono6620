# Mon 2027-01-11 09:00 · image linuxpersist.png

FIRST COMMENT:
linux_persist.py (free to use):

#!/usr/bin/env python3
# Linux persistence check: cron, systemd, rc, shell profiles
# changed in the last N days. Run as root. Read-only.
import os, sys, time
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 14
cut = time.time() - DAYS * 86400
SPOTS = ["/etc/crontab", "/etc/cron.d", "/etc/cron.daily",
  "/etc/cron.hourly", "/var/spool/cron", "/etc/anacrontab",
  "/etc/systemd/system", "/usr/lib/systemd/system",
  "/etc/rc.local", "/etc/profile.d", "/etc/ld.so.preload",
  "/etc/sudoers.d", "/root/.bashrc", "/root/.ssh"]
SPOTS += [f"/home/{u}/{f}" for u in os.listdir("/home")
          for f in (".bashrc", ".profile", ".ssh", ".config/systemd")]
def walk(p):
    if os.path.isfile(p): yield p
    for r, _, fs in os.walk(p):
        for f in fs: yield os.path.join(r, f)
hits = []
for s in SPOTS:
    if not os.path.exists(s): continue
    for f in walk(s):
        try: m = os.lstat(f).st_mtime
        except OSError: continue
        if m > cut: hits.append((m, f))
for m, f in sorted(hits, reverse=True):
    print(time.strftime("%Y-%m-%d %H:%M", time.localtime(m)), f)
print(f"\n{len(hits)} changed in {DAYS} days. Review each one.")

---

Attackers who get into a Linux box rarely leave it the same way they came in. They leave something behind that runs again.

On Linux that "something" lives in a short list of places. Here's a free Python script that checks them all in one go. It's in the first comment 👇

What it checks:
↳ cron: /etc/crontab, cron.d, anacrontab, user crontabs
↳ systemd: system units and per-user timers
↳ shell startup: .bashrc, .profile, /etc/profile.d
↳ SSH: authorized_keys for root and every user
↳ /etc/ld.so.preload and sudoers.d (rare, but almost never legit)

How it works:
↳ Lists every file in those spots changed in the last N days (default 14)
↳ Newest first, so the latest change is at the top
↳ Read-only, standard library only, no install

How to run it:
sudo python3 linux_persist.py 30

Two honest limits:
1. Modified times can be faked (timestomping). Treat a clean result as "nothing obvious", not "nothing there".
2. A malicious package update changes files the "normal" way. Pair this with dpkg --verify or rpm -Va to catch packaged files that no longer match.

Run it after any incident, after a weird package update, or just once a month on servers nobody looks at.

What else would you add to the list? 👇

🔔 Follow me for free scripts that help you hunt attackers.

#Cybersecurity #ThreatHunting #Linux #Python
