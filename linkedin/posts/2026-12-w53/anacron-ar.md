# 2026-12-25 publish now (breaking) · image anacron.png

FIRST COMMENT:
المصادر:
تقرير Google على oss-security: http://www.openwall.com/lists/oss-security/2026/12/24/12
BleepingComputer: https://www.bleepingcomputer.com/news/security/google-finds-year-old-anacron-backdoor-affecting-debian-ubuntu-kali-linux/
Kali (استيراد النسخة المصلّحة): https://pkg.kali.org/news/733449/anacron-23-531-imported-into-kali-rolling/

---

backdoor فضل مستخبي جوه Linux سنة كاملة، ومحدش خد باله 🐧🚨

باحث من Google لقى backdoor في باكدج Anacron بتاع Debian، وده البرنامج اللي بيشغّل المهام المجدولة على الأجهزة اللي مش شغالة طول الوقت.

إيه اللي حصل؟
→ يوم 18 ديسمبر 2025، شخص باسم "Henri P" فتح bug report، وبعدين بعت commit "بيصلحه" بميزة جديدة لفحص الـ hash بتاع السكريبتات
→ الميزة كانت حقيقية، بس جواها backdoor متقسّم على أكتر من function عشان ما يبانش
→ الـ backdoor بيدوّر على ملف حجمه 4KB في /tmp باسم معيّن، ولو الـ hash بتاعه مطابق، بيشغّل محتواه كـ root
→ يعني أي حد معاه الـ payload ده ووصل للجهاز بصلاحيات عادية، يقدر يبقى root

مين متأثر؟
→ Anacron من نسخة 2.3-46 لحد 2.3-53
→ Debian unstable و testing و experimental
→ Ubuntu 26.10، و Kali Linux
→ Debian 13 (Trixie) المستقر مش متأثر (فيه 2.3-43)

الوضع إيه؟
→ Google بلّغت Debian يوم 23 ديسمبر، والإصلاح نزل تاني يوم في 2.3-53.1
→ الثغرة رقمها CVE-2026-159651
→ لحد دلوقتي مش معروف إذا كان حد استغلها فعلاً

تعمل إيه؟
1. اعرف النسخة عندك: apt policy anacron
2. لو بين 2.3-46 و 2.3-53: اعمل apt update && apt upgrade فوراً
3. لو بتستخدم Kali للشغل: حدّث قبل أي engagement جاي
4. دوّر على ملفات غريبة بالشكل /tmp/anacron-* وراجع أي حاجة اشتغلت كـ root من غير سبب

نفس سيناريو xz بالظبط: حد يكسب الثقة بـ commit شكله مفيد، ويدسّ الـ backdoor جواه.

إنت بتراجع الباكدجات اللي بتنزل على سيرفراتك ولا بتثق في الـ repo وخلاص؟ 👇

🔔 تابعني عشان توصلك أخطر أخبار الـ Linux والثغرات بشرح بسيط.

#cybersecurity #Linux #infosec
