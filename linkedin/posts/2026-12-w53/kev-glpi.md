# 2026-12-29 · image kev-glpi.png · ZERO-DAY CISA KEV GLPI GenericObject CVE-2026-52728 + GLPI CVE-2020-15175 · AR PUBLISHED 19:22Z post 6b340889fe1024931081cabb
idempotency_key: kev-2026-12-29-glpi
Hashtags: #Cybersecurity #ZeroDay #CISA #ITSM #PatchManagement
firstComment: المصادر:\nGenericObject advisory (GHSA-6r3j-74pf-v7q5، التصليح 2.14.15): https://github.com/pluginsGLPI/genericobject/security/advisories/GHSA-6r3j-74pf-v7q5\nGLPI advisory (GHSA-rm52-jx9h-rwcp، التصليح 9.5.2): https://github.com/glpi-project/glpi/security/advisories/GHSA-rm52-jx9h-rwcp\nCISA KEV catalog (اتضافوا 29 ديسمبر، آخر ميعاد 1 يناير): https://www.cisa.gov/known-exploited-vulnerabilities-catalog

---CONTENT---
لو شركتك بتستخدم GLPI للـ helpdesk وجرد الأجهزة، راجع النسخة النهارده. CISA أكدت إن في ثغرتين فيه بيتستغلوا في هجمات حقيقية.

CISA ضافت الاتنين لقايمة الثغرات المستغلة (KEV) النهارده، وآخر ميعاد للجهات الفيدرالية 1 يناير.

1️⃣ CVE-2026-52728 في plugin اسمه GenericObject
← أي يوزر عنده صلاحية تعديل الـ object types يقدر يحقن كود PHP يتنفّذ على السيرفر
← CISA بتقول إنها اتشافت مربوطة بثغرة صلاحيات تانية، والنتيجة تنفيذ كود من غير login
← النسخة المصابة 2.14.14 (المتوافقة مع GLPI 10)، والتصليح في 2.14.15

2️⃣ CVE-2020-15175 في GLPI نفسه، ثغرة من 2020
← أي حد من غير login يقدر يمسح ملف الـ .htaccess اللي بيحمي فولدر files
← بعدها يقرا الـ logs والـ sessions، ويسرق session بتاع الأدمن
← التصليح من 2020 في GLPI 9.5.2، يعني أي سيرفر لسه عليها فاته 6 سنين تحديثات

تعمل إيه دلوقتي؟
→ حدّث GLPI لآخر نسخة، وGenericObject لـ 2.14.15 أو أحدث
→ لو مش بتستخدم GenericObject، اقفله أو شيله
→ GLPI مكانه ورا VPN، مش مفتوح على النت
→ راجع ملفات الـ locale بتاعة الـ plugin، وشوف لو في أدمن جديد أو sessions غريبة، وغيّر باسووردات الأدمن

GLPI شايل بيانات كل أجهزة الشركة وباسووردات كتير، يعني اللي يدخله بيعرف يوصل لحاجات كتير تانية.

تابعني عشان توصلك تنبيهات الـ zero-day أول بأول 🔔

#Cybersecurity #ZeroDay #CISA #ITSM #PatchManagement
