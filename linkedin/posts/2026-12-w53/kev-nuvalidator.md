# 2026-12-29 · image kev-nuvalidator.png · ZERO-DAY CISA KEV CVE-2026-161211 Nu Html Checker (vnu) · EN PUBLISHED 19:22Z post 6b3408616f99321ca42bf01e
idempotency_key: kev-2026-12-29-nuvalidator
Hashtags: #Cybersecurity #ZeroDay #CISA #AppSec #DevSecOps
firstComment: Sources:\nValidator security advisory (GHSA-h42g-x9f9-rgvr, fix 26.12.22): https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr\nRelease 26.12.22: https://github.com/validator/validator/releases/tag/26.12.22\nCISA KEV catalog (added Dec 29, due Jan 1): https://www.cisa.gov/known-exploited-vulnerabilities-catalog\nNVD: https://nvd.nist.gov/vuln/detail/CVE-2026-161211

---CONTENT---
The bug that let a hacker into W3C is now on CISA's exploited list. If you run the Nu Html Checker as a service anywhere, patch it today.

CISA added CVE-2026-161211 to its Known Exploited Vulnerabilities catalog today, with a federal deadline of January 1.

What it is:
↳ The Nu Html Checker (vnu) is the open-source HTML validator behind validator.w3.org, and teams run it in CI, QA and docs pipelines
↳ As a web service (vnu.war, the servlet, or the Docker image), it accepted any schema URL a request sent it
↳ A Schematron schema got compiled and run with Java calls allowed, so one unauthenticated request could run commands on the server and read local files

Who's affected:
→ The web service: vnu.war, nu.validator.servlet.Main, and the Docker image
→ Any service that passes untrusted schema URLs to the CLI or the library
→ Running vnu.jar yourself from the command line is not affected on its own

What to do now:
1. Upgrade to 26.12.22. It only uses built-in schemas and drops Schematron and Saxon
2. Can't upgrade yet? Don't expose the checker to untrusted clients, or block any request whose schema or preset parameter isn't from your presets file (POST bodies too)
3. If yours was reachable, treat it as compromised: check access logs for odd schema/preset values and rotate every credential the checker's user could read

Dev and QA tools rarely make the patch list. This one held enough access to breach a standards body.

Follow me for zero-day alerts the day they land 🔔

#Cybersecurity #ZeroDay #CISA #AppSec #DevSecOps
