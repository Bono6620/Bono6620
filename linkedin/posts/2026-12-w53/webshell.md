# 2026-12-31T09:00:00 Cairo · image webshell.png

FIRST COMMENT:
Short version (read-only). Full script with arguments: webshell_hunt.py, same logic 👇

import os, time
ROOT, DAYS = "/var/www", 7
EXT = (".php",".phtml",".jsp",".jspx",".asp",".aspx",".ashx",".asmx",".cfm")
HINTS = [b"eval(", b"base64_decode", b"gzinflate", b"assert(", b"system(", b"shell_exec",
         b"passthru", b"Runtime.getRuntime", b"ProcessStartInfo", b"cmd.exe", b"/bin/sh"]
cut = time.time() - DAYS*86400
for d, _, fs in os.walk(ROOT):
    for f in fs:
        p = os.path.join(d, f)
        try:
            if not f.lower().endswith(EXT) or os.stat(p).st_mtime < cut: continue
            data = open(p, "rb").read(2_000_000)
        except OSError: continue
        hits = [h.decode() for h in HINTS if h in data]
        print("!!" if hits else "  ", p, ", ".join(hits))

---

In December, a lot of the bugs I covered ended the same way: the attacker drops a webshell and comes back whenever they like.

A webshell is just a small script file on your web server. A .php, .jsp or .aspx. It sits next to your real pages and runs commands for whoever calls it.

Patching the bug doesn't remove it. That's why "we patched" isn't the same as "we're clean."

The Python script in the first comment walks your web root and lists server-side script files changed in the last 7 days. It marks with !! the ones that contain calls webshells love:
↳ eval / assert / base64_decode / gzinflate
↳ system / shell_exec / passthru
↳ Runtime.getRuntime (Java), ProcessStartInfo / cmd.exe (.NET)

How to read the output:
↳ A new .php inside an uploads or images folder is a red flag on its own, with or without !!
↳ Plenty of legit code uses eval or base64. A hit is a reason to open the file, not proof
↳ Changed files you can't tie to a deploy deserve a look
↳ Attackers can fake file timestamps. If you suspect a breach, run it with a bigger window, like 90 days

It's read-only. It opens files, it doesn't change or delete anything.

It's a 2-minute check worth running on every internet-facing web server.

Have you ever found a webshell in the wild? Where was it hiding? 👇

🔔 Follow me for blue-team scripts you can run today.

#Cybersecurity #ThreatHunting #Python #WebSecurity #Linux
