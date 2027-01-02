# Arabic A/B post: Linux kernel CVE-2026-52910 in CISA KEV (image: linux.png) — next free 09:00 slot
Source: https://www.securityweek.com/linux-kernel-flaw-targeted-in-llm-assisted-attacks-added-to-cisa-kev/
NVD: https://nvd.nist.gov/vuln/detail/cve-2026-52910

لو عندك سيرفرات Linux، الثغرة دي محتاجة تتقفل النهارده 🐧

CISA ضافت CVE-2026-52910 لقايمة الثغرات اللي بتتستغل فعلاً (KEV)، وطلبت من الجهات الفيدرالية تقفلها خلال 3 أيام بس، وكمان تعمل فحص جنائي (forensic triage) عشان تتأكد إنها ما اتخترقتش.

الثغرة إيه؟
→ race condition في جزء BPF reuseport في الـ kernel
→ بتسبب use-after-free وتلف في الذاكرة
→ أي مستخدم عادي على الجهاز ممكن يستغلها ويوصل لصلاحيات root
→ درجة الخطورة: 7.8

مين بيستغلها؟
CrowdStrike رصدت محاولات استغلال في أكتوبر ضد أجهزة Ubuntu 24.04، كجزء من حملة بتستخدم الذكاء الاصطناعي (LLM) ضد أنظمة Apereo CAS. المحاولات دي غالباً فشلت، بس ده مش سبب تستنى.

تعمل إيه؟
1. حدّث الـ kernel لنسخة فيها الإصلاح (الإصلاحات نزلت في الـ stable trees)
2. اعمل reboot، الـ kernel الجديد مش بيشتغل غير بعده
3. ابدأ بالسيرفرات اللي عليها مستخدمين كتير أو خدمات مكشوفة على الإنترنت
4. استخدم قايمة CISA KEV عشان ترتّب أولويات الـ patching عندك

إنت بتحدّث الـ kernel على سيرفراتك كل قد إيه؟ 👇

🔔 تابعني لو مهتم بالأمن السيبراني، كل يوم خبر مهم بشكل بسيط.

#cybersecurity #Linux #infosec
