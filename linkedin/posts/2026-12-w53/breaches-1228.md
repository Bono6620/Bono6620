# 2026-12-28 · image breaches-1228.png · daily breach roundup #1

FIRST COMMENT:
المصادر:
Coinbase (The Record): https://therecord.media/coinbase-crypto-theft-cyberattack
Vodafone (BleepingComputer): https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/
Rogers (SecurityWeek): https://www.securityweek.com/canadian-telecom-giant-rogers-discloses-second-data-breach-of-2026/
Blackboard (SecurityWeek): https://www.securityweek.com/blackboard-breach-triggers-global-learning-platform-outage/
Springer Nature (BleepingComputer): https://www.bleepingcomputer.com/news/security/academic-publishing-giant-springer-nature-hit-by-cyberattack/
Mistral AI (BleepingComputer): https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/

---
6 شركات كبيرة أعلنت عن اختراق في آخر 48 ساعة 🚨
ده أول ملخص يومي هنزّله كل يوم: مين اتخترق، دخلوا منين (نقطة الضعف)، إيه اللي اتسرّب، وتعمل إيه.

1️⃣ Coinbase
→ أكتر من 84 مليون دولار كريبتو اتسرقوا يوم الكريسماس من الـ hot wallets لـ 38 محفظة خارجية
🔓 نقطة الضعف: bug في منطق معالجة الإيداعات (deposit processing) سمح بسحب فلوس مش من حق المهاجم
→ الشركة بتقول حسابات العملاء متأثرتش، والـ bug اتصلّح

2️⃣ Blackboard
→ منصة تعليم بتستخدمها حوالي 1000 جامعة ومؤسسة، وحصل توقف عالمي
🔓 نقطة الضعف: مشكلة في إعدادات الـ SSO (Single Sign-On) دخّلت المهاجمين على بيئات عدد محدود من العملاء
→ الرجوع بدأ يوم 27

3️⃣ Mistral AI
→ مهاجمين دخلوا على Vibe sandboxes في أوائل نوفمبر
🔓 نقطة الضعف: وصول غير مصرّح للـ sandboxes ومنها credentials اتسرقت، والشركة لغت الـ credentials دي وطلبت من المتأثرين يغيّروها. الثغرة الأصلية لسه ما اتعلنتش والتحقيق شغال

4️⃣ Vodafone (بريطانيا)
→ أقل من 25 ألف عميل: أرقام حسابات بنكية، جزء من بيانات الكارت، الإيميل وبيانات التواصل
🔓 نقطة الضعف: لسه ما اتعلنتش. اللي معروف إن الهجوم كان على أنظمة الـ digital business وفصلوها
→ الباسوردات والـ PIN ودخول البنك أونلاين متسرّبوش

5️⃣ Rogers (كندا)
→ تاني اختراق ليهم في 2026، عملاء الإنترنت والتليفزيون في 3 مقاطعات
🔓 نقطة الضعف: المهاجمين وصلوا لنظام داخلي فيه بيانات العملاء، وطريقة الدخول ما اتعلنتش
→ اتسرّب: الاسم، الإيميل، العنوان، التليفون ورقم الحساب. مفيش بيانات مالية ولا باسوردات

6️⃣ Springer Nature
→ ناشر علمي ضخم (Nature و BioMed Central)، قفلوا أنظمة كاحتياط من ليلة الكريسماس
🔓 نقطة الضعف: لسه ما اتعلنتش، ولا اتعرف لو فيه ransomware
→ بيقولوا مفيش دليل لحد دلوقتي إن بيانات العملاء اتسرّبت

الدرس المشترك: الاختراقات اللي اتعرف سببها مش ثغرات معقدة. إعدادات SSO غلط، bug في منطق الشغل، و credentials مكشوفة. ولما سبب جديد يتعلن هقولكم عليه.

لو عندك حساب في أي شركة منهم: غيّر الباسورد، فعّل MFA، وما تصدّقش أي رسالة "عاجلة" غير بعد ما تتأكد منها من الموقع الرسمي.

🔔 تابعني عشان توصلك كل يوم الشركات اللي اتخترقت، ودخلوا عليها منين.

#cybersecurity #databreach #infosec
