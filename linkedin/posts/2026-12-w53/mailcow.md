# 2026-12-29 · image mailcow.png

FIRST COMMENT:
المصادر:
mailcow release notes 2026-12b (التحديث + الحلول المؤقتة): https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
الكود اللي اتغيّر: https://github.com/mailcow/mailcow-dockerized/pull/7866
The Hacker News: https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html

---
لو عندك سيرفر mailcow فيه SOGo شغال، حدّثه دلوقتي. في هجمات شغالة بتستغل ثغرة ممكن توصّل لكل الإيميلات اللي على السيرفر.

ايه الحكاية؟
→ الثغرة في SOGo، الـ webmail والكالندر اللي mailcow بيشغّله default
→ أي حد يقدر يقرا ملفات من جوه الـ container بتاع SOGo من غير ما يعمل login
→ الملفات دي فيها الـ master credential بتاع Dovecot، واللي بيه تقدر تدخل على أي mailbox

الـ project نفسه قال إنه وصله بلاغات عن هجمات، ولسه مفيش CVE.

نقطة مهمة: لو نزّلت 2026-12 أو 2026-12a الشهر ده، انت لسه مكشوف. الإصلاح موجود بس في 2026-12b. ورقم إصدار SOGo هو هو (5.12.14) في الحالتين، فالـ version check مش هيبيّن الفرق. الفرق في الـ image: sogo:5.12.14-2 و dovecot:2.3.21.1-7.

تعمل ايه دلوقتي:
1. حدّث لـ 2026-12b بـ ./update.sh من فولدر mailcow-dockerized
2. لو كنت حاطط DOVECOT_MASTER_PASS بإيدك في mailcow.conf، غيّره بعد التحديث وشغّل docker compose up -d
3. مش قادر تحدّث دلوقتي؟ حط SKIP_SOGO=y (هيقفل الـ webmail و CalDAV و CardDAV و ActiveSync)، أو ضيف قواعد الـ nginx اللي في الـ release notes
4. راجع الـ logs بتاعة SOGo و nginx على requests فيها ../ أو %2f أو %5c، وراجع أي logins غريبة على الـ mailboxes

ولو بتشغّل SOGo من غير mailcow: Alinto لسه منزلتش release فيه الإصلاح، آخر إصدار لسه 5.12.14.

تابعني عشان توصلك الـ zero-days والتحديثات المهمة أول بأول، ومشروحة ببساطة.

#cybersecurity #zeroday #emailsecurity
