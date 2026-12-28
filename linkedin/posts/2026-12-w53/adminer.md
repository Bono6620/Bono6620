# 2026-12-28 · image adminer.png

FIRST COMMENT:
Sources:
Adminer security advisory (GHSA-ppcf-545x-q33p): https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p
Adminer download (6.3.4): https://www.adminer.org/
Official Docker image tags: https://hub.docker.com/_/adminer/tags
The Hacker News: https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html

---
A strong Adminer password won't save you here. The attack runs before the password is checked.

Adminer 6.3.4 fixes a critical pre-auth remote code execution flaw (GHSA-ppcf-545x-q33p, 9.8). A working proof of concept is in the advisory.

How it works:
→ Adminer connects to the database server the visitor names before it checks the login
→ A NUL byte in the database name cuts the PDO PostgreSQL connection string
→ The username the visitor typed gets read as connection options
→ One option makes OpenSSL load a file, sent in the same request, as a library
→ Code runs as the web server account. In Docker, that account owns Adminer's files, so an attacker can modify it and collect every database login typed into it

Who's exposed:
→ Every Adminer release up to 6.3.3, including 5.x
→ The pdo_pgsql driver is installed. Using Adminer only for MySQL doesn't help if the driver is there
→ Both official 6.x Docker builds ship that driver

What to do now:
1. Replace the PHP file with 6.3.4, and hunt for old copies under other filenames
2. Docker: the official latest tag moved to 6.3.4 on Dec 27. Pull AND recreate the container, then check the version inside it
3. Until patched, put the login page behind VPN or HTTP auth. The advisory says the login-ip plugin doesn't stop it
4. Search web logs for a db parameter with %00 and a username containing sslkey
5. If the login page was exposed, compare deployed files with known-good copies and rotate database credentials

No attacks reported in the wild yet. Adminer is often left exposed on servers "temporarily", so check yours today.

Follow me for zero-days and critical patches, explained without the noise.

#cybersecurity #Adminer #infosec
