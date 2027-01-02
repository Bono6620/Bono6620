# 2027-01-01 · zeroday-d0wnp0ur.png · ZERO-DAY/EXPLOITED d0wnp0ur iOS 27 exploit kit (CVE-2026-132519 + CVE-2026-113897) · AR · PUBLISHED 2027-01-01 07:19Z · post 6b37539573f9603935483deb · urn:li:share:7544663681276583936
idempotency_key: zeroday-d0wnp0ur-ios27
Facts (iVerify + Report URI, Dec 31): exploit code for Safari flaw CVE-2026-132519 published Dec 27; ~14h later used on live websites; kit changed 449+ times by Dec 30 evening (40 in one hour); targets iOS 27.0–27.2.1; visiting a site that loads it can be enough, nothing to download/approve; read & uploaded a harmless system file in tests (3/21 on virtual iPhone 27.0.1, also on physical iPhone 17 Pro); tries to steal Safari cookies, not seen succeeding yet; seen on Turkish-language streaming sites and a popular Arabic-language adult site; ~1 in 3 iPhones (est. ~350M, Nov data) ran targeted versions. Fix: iOS/iPadOS 27.3.1 or later (CVE-2026-132519 fixed in 27.3, CVE-2026-113897 in 27.2); iPadOS 26 needs 26.7.4+. Apple notified.

لو عندك iPhone على iOS 27 ومحدّثتوش لـ 27.3.1، حدّثه دلوقتي 🚨 في مجموعة هاكرز بيجرّبوا exploit kit جديد على مواقع حقيقية.

الباحثين في iVerify وReport URI رصدوا kit اسمها d0wnp0ur:
← يوم 27 ديسمبر باحث نشر كود exploit لثغرة في Safari (CVE-2026-132519).
← بعد حوالي 14 ساعة بس، الهاكرز كانوا بيستخدموه على مواقع شغالة ضد الزوار.
← غيّروا الكود أكتر من 449 مرة في 3 أيام، منهم 40 مرة في ساعة واحدة. يعني بيطوّروه على الزوار الحقيقيين.

إزاي بيشتغل:
← بيستهدف iOS من 27.0 لحد 27.2.1.
← مجرد إنك تفتح موقع محمّل عليه الـ kit ممكن يكون كفاية، من غير ما تنزّل أو توافق على حاجة.
← بيكسر Safari وبعدين بيستخدم ثغرة تانية في WebKit (CVE-2026-113897) علشان يقرأ ملفات برا Safari.
← في الاختبارات قرأ ملف نظام ورفعه لسيرفر الهاكرز، وبيحاول يسرق الـ cookies بتاعة Safari (لسه ما اتشافش إنه نجح).
← اتشاف على مواقع ستريمنج تركية وموقع عربي مشهور.

اعمل إيه دلوقتي:
1️⃣ حدّث أي iPhone أو iPad على نسخة 27 لـ 27.3.1 أو أحدث.
2️⃣ الـ iPad اللي لسه على iPadOS 26 محتاج 26.7.4 أو أحدث.
3️⃣ لو مسؤول أمن في شركة: اقفل الوصول للأنظمة من الأجهزة اللي على 27.0 لحد 27.2.1 لحد ما تتحدّث.
4️⃣ لو شاكك إن جهازك اتأثر: حدّث، واعمل log out من الحسابات المهمة علشان الـ sessions القديمة تتلغي.

الدرس: الفرق بين نشر الـ exploit واستخدامه بقى ساعات مش أسابيع. التحديث المتأخر هو الثغرة الحقيقية.

المصادر في أول كومنت 👇
تابعني علشان توصلك الثغرات اللي بتتستغل فعلاً أول بأول 🔔

#CyberSecurity #iOS #ZeroDay #أمن_المعلومات
---
firstComment:
المصادر:
1) Apple (تحديث iOS 27.3 و CVE-2026-132519): https://support.apple.com/en-us/150141
2) Apple (iPadOS 26.7.4): https://support.apple.com/en-us/150142
3) iVerify (التحليل): https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit
4) Report URI (الاكتشاف): https://report-uri.ghost.io/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild
