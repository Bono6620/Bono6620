# 2026-12-28 · image cacti.png

FIRST COMMENT:
المصادر:
Cacti security advisory (GHSA-qpc4-4j9q-wc9g): https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g
Cacti releases (تابع الإصدار المصلّح): https://github.com/Cacti/cacti/releases
The Hacker News: https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html

---
لو عندك Cacti شغال ورا nginx، في احتمال أي حد من غير يوزر ولا باسورد يعمل لنفسه حساب admin دلوقتي.

الثغرة اتنشرت امبارح على صفحة Cacti الرسمية، تقييمها 9.8 (Critical)، والـ PoC متاح للعامة، ولسه مفيش باتش.

بتشتغل إزاي ببساطة:
← Cacti بيعدّي صفحات معينة من غير تسجيل دخول، زي logout.php
← بيعرف اسم الصفحة من آخر جزء في الـ URL
← طلب زي user_admin.php/logout.php بيشغّل صفحة إدارة اليوزرز، وCacti فاكره logout
← النتيجة: حساب admin دائم من غير أي login

مين متأثر:
→ Cacti من 1.2.0 لحد 1.2.31 (آخر إصدار)
→ ورا nginx + PHP-FPM من غير ما nginx يتأكد إن ملف الـ PHP موجود فعلًا
→ زي الإعداد الافتراضي في Rocky Linux 9، وموجود في ملفات PHP بتاعة Fedora وCentOS Stream وAlma

اعمل إيه دلوقتي:
1. اقفل واجهة Cacti على الشبكة الداخلية أو الـ VPN بس
2. ضيف السطر ده في كل location خاص بالـ PHP في nginx:
if (!-f $document_root$fastcgi_script_name) { return 404; }
3. أو خلّي cgi.fix_pathinfo=0 في PHP-FPM (جربه الأول على باقي التطبيقات)
4. متنساش الـ default server في nginx، ممكن يكون بيخدم Cacti من غير ما تاخد بالك
5. راجع قايمة اليوزرز وصلاحياتهم، وامسح أي حساب مش معروف
6. غيّر الـ SNMP community strings، لأن نفس الحيلة بتكشفها من غير حتى ما تعمل حساب

لحد دلوقتي مفيش هجمات مؤكدة، لكن الـ PoC منشور، فالوقت مش في صالحك.

أول ما Cacti ينزل الإصدار المصلّح هنزل بوست بالتفاصيل.

تابعني علشان توصلك الثغرات المهمة أول بأول ومشروحة ببساطة.

#cybersecurity #Cacti #infosec
