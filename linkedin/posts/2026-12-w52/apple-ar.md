# 2026-12-16T13:00:00 Cairo (moved up) · image apple.png · Arabic A/B

FIRST COMMENT:
المصادر:
Apple security releases: https://support.apple.com/en-us/100100
SecurityWeek: https://www.securityweek.com/vulnerability-exploited-in-chrome-among-347-fixed-by-apple/

---

Apple قفلت 347 ثغرة مرة واحدة، وواحدة منهم اتستغلت فعلاً 🍎

Apple نزّلت الأسبوع ده 10 تحديثات أمنية بتغطي 347 ثغرة في iOS و iPadOS و macOS و Safari و visionOS و Xcode.

الثغرة اللي اتستغلت:
→ CVE-2026-125350 في مكتبة libxslt (بتعالج ملفات XML)
→ Google قفلتها في Chrome يوم 9 نوفمبر وقالت إنها بتتستغل فعلاً
→ مفيش دليل لحد دلوقتي إنها اتستغلت ضد أجهزة Apple، بس نفس المكتبة موجودة عندهم

أخطر حاجات على الـ Mac:
→ ثغرتين ممكن يوصلوا لتنفيذ أكواد عن بُعد: واحدة في OpenSSH والتانية في نظام الطباعة CUPS
→ 20 ثغرة ممكن تدّي تطبيق خبيث صلاحيات root
→ 9 ثغرات بتعدّي حماية Gatekeeper

وللمطورين:
→ 3 ثغرات في Xcode، منهم واحدة بتنفّذ كود لو عملت clone لـ repo خبيث

تعمل إيه؟
1. حدّث الـ iPhone والـ iPad والـ Mac النهارده
2. حدّث Safari و Chrome كمان
3. لو بتدير أجهزة شركة، ادفع التحديث بالـ MDM وما تسيبش الموضوع للمستخدم

آخر مرة حدّثت موبايلك كانت إمتى؟ 👇

🔔 تابعني لو مهتم بالأمن السيبراني، كل يوم خبر مهم بشكل بسيط.

#cybersecurity #Apple #infosec
