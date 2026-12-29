# 2026-12-27T17:00:00 Cairo · image machinekey.png

FIRST COMMENT:
للقراءة أكتر:
Microsoft (ViewState code injection): https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/
ThreatsEye (ONLYOFFICE ViewState zero-day): https://threatseye.io/blog/cisa-adds-actively-exploited-vcenter-and-onlyoffice-flaws-to-kev-catalog

---

ليه تسريب مفتاح واحد ممكن يكون أخطر من تسريب باسورد؟ 🔑

الشهر ده شفنا ده مرتين:
→ IIS2Bleed بتسرّب الـ machineKey من سيرفرات IIS
→ ONLYOFFICE على Linux كانت شغالة من غير ما توقّع الـ ViewState أصلاً

طيب يعني إيه ViewState و machineKey؟

→ تطبيقات ASP.NET WebForms بتحفظ "حالة" الصفحة وتبعتها للمتصفح في حقل اسمه __VIEWSTATE
→ لما المتصفح يرجّعها، السيرفر بيعمل لها deserialization (يحوّلها تاني لـ objects)
→ عشان محدش يلعب فيها، السيرفر بيوقّعها بالـ machineKey

المشكلة:
→ لو المهاجم عرف الـ machineKey، يقدر يعمل ViewState خبيث ويوقّعه بنفسه
→ السيرفر هيصدّقه ويعمله deserialization
→ والنتيجة: تنفيذ أوامر على السيرفر (RCE) من غير أي باسورد

ليه أخطر من الباسورد؟
→ الباسورد بتغيّرها، والـ MFA بيوقف جزء كبير من الهجمات
→ الـ machineKey ما بيعدّيش على MFA، ونادراً حد بيغيّره
→ والباتش لوحده مش بيبطّل مفتاح اتسرّب قبل كده

تعمل إيه؟
1. ما تستخدمش machineKey منسوخ من مثال على الإنترنت أو من documentation
2. لو السيرفر كان مكشوف لثغرة بتسرّب مفاتيح: غيّر الـ machineKey بعد الباتش
3. خلّي كل سيرفر أو farm ليه مفتاح عشوائي خاص بيه
4. راقب الأخطاء المرتبطة بالـ ViewState في الـ event logs

القاعدة: لو مفتاح اتسرّب، الباتش بيقفل الباب، لكن المفتاح لسه في إيد المهاجم.

كنت تعرف إن الـ ViewState ممكن يتحول لـ RCE؟ 👇

🔔 تابعني عشان توصلك أخطر الثغرات بشرح بسيط.

#Cybersecurity #VulnerabilityManagement #Microsoft #DotNet
