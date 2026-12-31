# 2026-12-31 · breaches-1231-5.png · breach #16 ZeroTier + Vail Resorts · AR · PUBLISHED 19:22Z · post 6b36ab78726130344e047c3f · urn:li:share:7544483169379643392
idempotency_key: breaches-1231-5-zerotier-vail
Facts: ZeroTier (THN Dec 31 + docs.zerotier.com/incident-support-faq): unauthorized access Dec 18-22, detected Dec 21, suspected zero-day in Legacy Central (now patched, nature not disclosed); internal network, databases, limited billing data, potentially code repos; hosted controller keys possibly accessed (no evidence); rotated creds/keys, new servers; customers: recreate networks created after Dec 24 notice, reset MFA, audit devices/admins. Self-hosted controllers not affected. Vail Resorts (BleepingComputer Dec 31): Inception extortion gang leaked data; HIBP: 8.9M unique emails, names, contact details, DOB, Epic Pass purchases, partial card details, some income ranges, employee job titles/pay; CIO email: unauthorized party accessed limited portion of network as part of broader campaign targeting dozens of firms; Inception campaign since late Nov targets SSO credentials.

شركة شبكات اتخترقت بثغرة zero-day، ومنتجعات تزلج اتسرّبت بيانات 8.9 مليون ضيف ليها 🚨
ملخص الاختراقات اليومي #16

1️⃣ ZeroTier
الشركة اللي بتعمل شبكات افتراضية بتربط أجهزة في أماكن مختلفة كأنها على نفس الشبكة.
← أعلنت إن في دخول غير مصرّح بيه على أنظمتها من 18 لـ 22 ديسمبر، واكتشفته يوم 21.
← الهاكرز وصلوا للشبكة الداخلية وقواعد البيانات وجزء محدود من بيانات الفواتير، ويمكن كمان مستودعات الكود.
← الأخطر: ممكن يكونوا وصلوا لمفاتيح الـ controllers اللي ZeroTier بتستضيفها، ودي ممكن تسمح بإضافة أجهزة غريبة لشبكة العميل. الشركة بتقول مفيش دليل إن ده حصل.
← غيّرت كل الـ credentials والمفاتيح وقفلت الثغرة.
🔓 نقطة الضعف: ثغرة zero-day مشتبه فيها في منصة Legacy Central، ونوعها لسه متعلنش.
✅ لو بتستخدمها: اعمل شبكة جديدة وانقل كل الأجهزة عليها، اعمل reset للـ MFA، وراجع الأجهزة والأدمنز اللي مش عارفهم. اللي عامل controller على سيرفره هو مش متأثر.

2️⃣ Vail Resorts
من أكبر شركات منتجعات التزلج في العالم، 42 منتجع.
← جروب الابتزاز Inception نشر البيانات المسروقة.
← خدمة Have I Been Pwned لقت فيها 8.9 مليون إيميل، مع أسماء وتواريخ ميلاد وبيانات تواصل ومشتريات Epic Pass وأجزاء من أرقام الكروت.
← الشركة قالت لموظفيها إن طرف غير مصرّح بيه دخل على جزء محدود من الشبكة، ضمن حملة أكبر بتستهدف عشرات الشركات.
🔓 نقطة الضعف: لسه متعلنش. المعروف إن حملة Inception من أواخر نوفمبر بتستهدف بيانات دخول الـ SSO لشركات كبيرة.

الدرس: الـ SSO والـ controllers مفاتيح المملكة. لو اتسرقت، الهاكر بيدخل من الباب مش من الشباك.

المصادر في أول كومنت 👇
تابعني علشان توصلك أخبار الاختراقات والثغرات أول بأول 🔔

#Cybersecurity #DataBreach #ZeroDay #SSO #أمن_المعلومات

---
firstComment:
المصادر:
1) ZeroTier (الشركة): https://docs.zerotier.com/incident-support-faq
2) ZeroTier (The Hacker News): https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html
3) Vail Resorts (BleepingComputer): https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/
