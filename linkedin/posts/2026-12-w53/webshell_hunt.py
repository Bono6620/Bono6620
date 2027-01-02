#!/usr/bin/env python3
"""Read-only webshell hunt: recently modified server-side script files + suspicious calls.
Usage: python3 webshell_hunt.py /var/www [days]"""
import os, sys, time

ROOT = sys.argv[1] if len(sys.argv) > 1 else "/var/www"
DAYS = int(sys.argv[2]) if len(sys.argv) > 2 else 7
EXT = {".php", ".phtml", ".jsp", ".jspx", ".asp", ".aspx", ".ashx", ".asmx", ".cfm"}
HINTS = [b"eval(", b"base64_decode", b"gzinflate", b"assert(", b"system(", b"shell_exec",
         b"passthru", b"Runtime.getRuntime", b"ProcessStartInfo", b"cmd.exe", b"/bin/sh"]
cutoff = time.time() - DAYS * 86400

for d, _, files in os.walk(ROOT):
    for f in files:
        if os.path.splitext(f)[1].lower() not in EXT:
            continue
        p = os.path.join(d, f)
        try:
            st = os.stat(p)
            if st.st_mtime < cutoff:
                continue
            with open(p, "rb") as fh:
                data = fh.read(2_000_000)
        except OSError:
            continue
        hits = [h.decode() for h in HINTS if h in data]
        when = time.strftime("%Y-%m-%d %H:%M", time.localtime(st.st_mtime))
        print(f"{'!!' if hits else '  '} {when}  {p}  {', '.join(hits)}")
