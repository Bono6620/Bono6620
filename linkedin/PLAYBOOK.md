# LinkedIn playbook: Mohamed Abo Elnour (cybersecurity)

Account: LinkedIn personal, Zernio account id `6b12bb7ce87bc5e61f545021`, timezone `Africa/Cairo`.

## Topics (only these)
Ethical hacking, defensive security / blue team, zero-days (newly disclosed + actively exploited),
Python and PowerShell security scripting, news from AV/EDR vendors, and security news for
Microsoft/Windows, Linux, ChromeOS/Chrome, Android, iOS/Apple.

## Cadence
- ONE post a day (user decision, Dec 24, after reach dropped from 50-175 to 5-34 impressions per post while posting 3-4 a day): Sun–Thu at 09:00 Cairo only. No 17:00 slot, no Fri/Sat. Alternate news/zero-day days with script/explainer days; about 2 of 5 in Arabic.
- ZERO-DAYS (user's standing order, Dec 25, verbatim: "اي فرنبلتي zero day اول لما تعرفها تنزلها علي طول حتي بدون موافقتي"): any zero-day / actively exploited vulnerability, as soon as it is found and verified, is PUBLISHED IMMEDIATELY (publishNow, or scheduled 1-2 minutes ahead), any day of the week including Fri/Sat, WITHOUT asking the user. User repeated (verbatim): "اي فرنبلتي zero day مش نحطهم في أوقات فاضيه لا علي طول تنزل" — NEVER put a zero-day into a free/09:00 slot or hold it for later; each one gets its own post right away. This overrides the one-post-a-day rule; do not move it to a 09:00 slot. Do not move the day's scheduled evergreen post either, unless both would land within ~3 hours of each other (then push the evergreen one to the next free Sun–Thu 09:00 slot). Still verify facts from the vendor/primary source, skip anything already posted in the last 14 days, and make the image + first-comment sources as usual. Tell the user briefly after publishing.
- OTHER BREAKING NEWS (major breach, takedown, emergency patch with no exploitation): still goes out fast but takes a 09:00 slot instead of being added on top: today's if it hasn't gone out yet, otherwise the next one, shifting the displaced post to the next free Sun–Thu 09:00 slot.
- A fresh news item already sitting in the schedule days away gets moved earlier (posts_update) so it doesn't go stale.
- Before writing, run posts_list status=published (LinkedIn) and skip any topic/CVE already posted in the last 14 days. No duplicates.
- Mix per week: 2 news/zero-day posts, 1 script post (Python or PowerShell), 1 explainer/opinion
  (how an attack works, defense lesson, myth bust), 1 carousel (PDF document post, 6-9 slides,
  1080x1350 each, e.g. "7 signs a Windows box is compromised", "zero-days of the week").
  Carousels are saved and shared most, so they get the best reach.
- Weekly recap every Thursday is fine as the carousel ("This week's zero-days in 8 slides").
- Never two posts on the same day (except zero-days, see above). Never fill a slot that already has a scheduled post.

- ZERO-DAY FIXED FOLLOW-UP (user's order, Dec 25): "ولو في اي حاجه من zero day انحلت تنزل بوست ليها علي طول في وقتها أنها انحلت و انحلت ازاي". When a zero-day we posted unpatched gets a fix, publish a follow-up IMMEDIATELY (publishNow): that it's fixed and exactly how (versions, KB/patch, workaround, steps). Vendor advisory link first in the first comment. Track open ones in posts/ZERODAY-WATCH.md.

## Sources for zero-days (user asked: trusted, with primary references)
- PRIMARY, check first: CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json), Microsoft MSRC update guide, Apple security releases (support.apple.com/en-us/100100), Chrome Releases blog ("exploit ... exists in the wild"), the vendor's own advisory, national CERTs (CISA, UK NCSC, Dutch NCSC, Canadian Cyber Centre).
- NEWS, well-sourced: SecurityWeek, BleepingComputer, The Hacker News, Help Net Security, The Record.
- Never post on one unconfirmed news report. Confirm with a primary source and put that link FIRST in the first comment.

## Writing rules
- Language test (from week of Dec 13): first post Dec 6 got only 22 impressions / 15 reach in 7h.
  Make 2 of the 5 weekly posts in Egyptian-Arabic-friendly Arabic (tech terms stay in English),
  3 in English, then compare impressions per language and keep the winner.
- English (default). Hook in line 1 (<140 chars), payoff in line 2, short paragraphs, blank line between.
- 900-1,300 characters. One idea per post.
- Every fact must come from a real, current source (vendor advisory, CISA KEV, The Hacker News,
  BleepingComputer, SecurityWeek, securityonline.info, vendor blogs). Verify before writing.
  Never invent CVEs, numbers, victims or first-person experiences.
- Scripts: defensive / read-only, correct syntax, explain what to look for. No offensive tooling,
  no working exploits, no malware.
- Close with ONE specific question, then the line:
  "🔔 Follow me for <topic-specific promise>."
- Max 3 hashtags at the bottom (e.g. #cybersecurity #zeroday #infosec #blueteam #powershell #python).
- No links in the body. Source link / full script goes in `platformSpecificData.firstComment`.
- No em dashes, no stock AI words (delve, landscape, game-changer, unleash, robust, crucial).

## Images
Every post gets one 1080x1350 PNG card. Templates: `linkedin/drafts/post1.html` (news, red alert style)
and `post2.html` (script/terminal, blue style). Copy one, change the text, render with
`node linkedin/render.js in.html out.png`, look at the PNG, fix overflow.
Footer always: "Mohamed Abo Elnour" + "Follow for ...".
Upload: zernio media_get_media_presigned_url -> curl -X PUT --data-binary @file -> use publicUrl.

Carousel: render each slide to PNG, combine into one PDF (python img2pdf or Pillow), upload as
application/pdf, media_items [{type:document,url,title}], platformSpecificData.documentTitle.

## Scheduling (Zernio)
call_tool `posts_create_post` with content, media_items [{type:image,url,altText}],
platforms [{platform:linkedin, accountId, platformSpecificData:{firstComment}}],
scheduled_for "YYYY-MM-DDT09:00:00", timezone "Africa/Cairo", idempotency_key "li-<slug>-<date>".

## Comments
- Reply to every genuine comment within a few hours: short (1-3 sentences), specific to what they said,
  expert and friendly, often end with a small follow-up question to keep the thread going.
- Like the comment too (comments_like_inbox_comment).
- Skip spam, scams, "DM me" bots, crypto, recruiter spam. Never argue; correct politely with a source.
- A real, on-topic comment still gets a reply even if it ends with a link to the commenter's own blog/newsletter (e.g. Cyril Simonnet, CRO at Sekoia.io). Reply to the substance and never mention or promote the link. Only skip pure spam with no real content.
- Never share personal details, never promise services, never move to DMs.
- Don't reply twice to the same comment.

## Profile
Do not change anything on the user's LinkedIn profile. (Follow is already the primary button, set by the user.)

## Never
Buy engagement, engagement pods, fake accounts, auto-commenting on other people's posts, mass DMs.
These break LinkedIn rules and get accounts restricted.

## DAILY BREACH ROUNDUP (user request, Dec 28)
- One post EVERY day (all 7 days), published around 17:38 Cairo: companies confirmed breached/hit by a cyberattack in the last 24h (first one covered 48h).
- For EACH company: what happened, what data leaked, and "🔓 نقطة الضعف" = HOW attackers got in (the weakness: SSO misconfig, logic bug, stolen creds, unpatched CVE, phishing...). The user insists on this line. If the company hasn't disclosed it, say "لسه متعلنش" with what IS known; never guess.
- Only incidents confirmed by the company or a regulator, reported by SecurityWeek, BleepingComputer, The Record, THN, Help Net. Every source link in the firstComment.
- Skip companies already covered in an earlier roundup unless the root cause was newly disclosed (then add "UPDATE: now we know how they got in").
- Mostly Arabic (the user asked in Arabic); end with the follow CTA; max 3 hashtags; card() image (tag BREACHES, rows = company → impact).
- If no confirmed breaches that day, skip the post (don't pad).
- This is separate from the 09:00 evergreen slot and from zero-days (zero-days still go out immediately, alone).

- UPDATE (user, Dec 29): breach posts are published IMMEDIATELY when new confirmed breaches appear (the hourly watch checks for them), not held for 17:38. The 17:38 run is a catch-up for anything still uncovered.

## IMAGE STYLE (APPROVED by user Dec 29: "اه كده تمام عجبني") — use for EVERY post from now on
- Generator: linkedin/posts/scenes/scene3.py (pure HTML, no external image tools; user said "انا عاوزك انتا و مش hugging face").
  cd linkedin/posts/scenes && python3 scene3.py <out>.html <kind> "<TAG>" "<headline>" "<footer>" rtl|ltr <bottom|side|top>
  then node ../../render.js <out>.html <out>.png  (copy the png next to the post .md)
- kind = windows | breach | phone | ransom | firewall | linux | ps_admins | ps_defender | ps_rdp | py_webshell | mfa | settings | kev | roadmap | webconfig (examples in scenes/sched/). Pick the closest; if none fits, add a new realistic screen to S{} in scene3.py (real-looking UI: terminal, console, dialog, lock screen...), never a flat icon.
- Rotate layouts (bottom/side/top) so consecutive posts never look the same.
- Language of the image = language of the post. Arabic: rtl, headline in Cairo, footer "تابعني ← <span dir=ltr>linkedin.com/in/mohamed-abo-elnour</span>". English: ltr, footer "Follow → linkedin.com/in/mohamed-abo-elnour".
- TAG = TYPE · VENDOR (e.g. "ZERO-DAY · WINDOWS", "BREACH · CITRIX", "FIXED · PAPERCUT"). Headline max 2 short lines. Masked data only (•••), no real vendor logos.
- Always view a thumbnail before uploading; fix wraps/overlaps.
- Breach roundups: use kind=breach with the TAG "BREACHES · <DATE>".

## HASHTAGS (user asked Dec 29 to tune them for reach)
- 3–5 per post at the end: 1 broad (#Cybersecurity) + 1 type (#ZeroDay / #DataBreach / #Ransomware / #VulnerabilityManagement / #PowerShell) + 1–2 product/platform (#Windows #Microsoft #Linux #iOS #Android #Citrix #CloudSecurity ...).
- Also write the searchable keywords (product name, CVE, "zero-day", "data breach") in the post text itself.
