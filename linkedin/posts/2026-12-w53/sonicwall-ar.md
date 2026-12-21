# 2026-12-21T13:00:00 Cairo (breaking, moved from Sun night) · image sonicwall.png

FIRST COMMENT:
المصادر:
SonicWall PSIRT: https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024
SecurityWeek: https://www.securityweek.com/sonicwall-fixes-sma-1000-flaw-after-suspected-attacks/

---

لو عندك SonicWall SMA 1000 للـ VPN، حدّثه النهارده قبل بكرة 🚨

SonicWall نزّلت تحديث طوارئ لثغرة CVE-2026-152654 بتقييم CVSS 9.8.

الثغرة إيه؟
→ authentication bypass في الـ REST API بتاع واجهة الإدارة
→ أي حد يوصل لواجهة الإدارة يقدر يقرا إعدادات الجهاز من غير login
→ ويقدر كمان يغيّر إعدادات أمنية
→ ولو SSH مفتوح على الجهاز، ممكن ياخد التحكم في نظام التشغيل نفسه

مين متأثر؟
→ SMA 1000 موديلات 6210 و 7210 و 8200v
→ firmware من 12.4.x لحد 12.4.3-03670
→ الـ 12.5.x و SMA 100 والـ SSL-VPN على الفايروولات مش متأثرين

الوضع إيه؟
SonicWall بتقول إنها عرفت بمحاولات استغلال مشتبه فيها، لكن مفيش تأكيد لحد دلوقتي إن أجهزة عملاء اتخترقت.

تعمل إيه؟
1. حدّث لـ 12.4.3-04052 (platform-hotfix)
2. اقفل واجهة الإدارة (TCP 8443) على IPs موثوقة بس
3. ما تسيبش SSH مفتوح على الجهاز للإنترنت
4. راجع الإعدادات: أي تغيير ما تعرفوش، أو حساب admin جديد

الدرس اللي بيتكرر كل شهر: واجهة الإدارة لأي جهاز أمني مكانها الشبكة الداخلية، مش الإنترنت.

واجهة الإدارة عندكم مفتوحة لبرّه ولا مقفولة؟ 👇

🔔 تابعني عشان توصلك أخطر الثغرات بشرح بسيط.

#cybersecurity #VPN #infosec
