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
