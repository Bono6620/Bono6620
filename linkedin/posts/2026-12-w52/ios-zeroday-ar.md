# 2026-12-24T12:00:00 Cairo (breaking) · image ioszd.png

FIRST COMMENT:
المصادر:
Apple advisory (iOS 27.3.1): https://support.apple.com/en-us/150281
SecurityWeek: https://www.securityweek.com/apple-resolves-ios-zero-day-linked-to-highly-targeted-attack/

---

لو معاك iPhone، حدّثه النهارده 📱🚨

Apple نزّلت iOS 27.3.1 و iPadOS 27.3.1 عشان تقفل ثغرة zero-day رقمها CVE-2026-145459.

الثغرة إيه؟
→ في جزء اسمه MobileBackup
→ لما الجهاز يعالج قاعدة بيانات SQLite معمولة بطريقة خبيثة، المهاجم يقدر يشغّل كود على الجهاز
→ Apple قالت إنها عارفة بتقرير إن الثغرة ممكن تكون اتستغلت في هجوم "متطور جداً" ضد أشخاص معيّنين، على نسخ قبل iOS 27.3

مين اكتشفها؟
→ Maddie Stone من OpenAI و Bill Marczak من Citizen Lab
→ Citizen Lab معروفة بكشف حملات الـ spyware التجارية، بس لحد دلوقتي مفيش ربط مؤكد بـ spyware معيّن

تعمل إيه؟
1. Settings ← General ← Software Update، ونزّل 27.3.1
2. فعّل التحديث التلقائي عشان التحديثات الجاية توصلك لوحدها
3. لو انت صحفي أو ناشط أو في منصب حساس: فكّر تشغّل Lockdown Mode
4. لو بتدير أجهزة شركة: ادفع التحديث من الـ MDM النهارده

نفس التحديث فيه كمان إصلاح لثغرة في BoringSSL ممكن تخلي حد عنده وصول مميز للشبكة يتجسس على الاتصال، والثغرة دي بتأثر على أغلب أجهزة Apple.

حدّثت ولا لسه؟ 👇

🔔 تابعني عشان تعرف أول بأول بالثغرات اللي بتتستغل فعلاً، وتعمل إيه.

#cybersecurity #iOS #infosec
