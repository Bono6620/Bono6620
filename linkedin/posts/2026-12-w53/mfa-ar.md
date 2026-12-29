# 2026-12-30T17:00:00 Cairo · image mfa.png

FIRST COMMENT:
للتعمق:
MITRE ATT&CK — Multi-Factor Authentication Request Generation (T1621): https://attack.mitre.org/techniques/T1621/
Microsoft — number matching in MFA notifications: https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-number-match

---

الساعة 2 بالليل، موبايلك عمّال يرن: "Approve sign-in?" 📱
مرة، 5 مرات، 20 مرة.

ده اسمه MFA fatigue أو push bombing.
المهاجم معاه الباسورد بتاعك أصلاً (من تسريب أو phishing). الحاجة الوحيدة الناقصة إنك تدوس Approve.
فبيفضل يبعت طلبات لحد ما تزهق، أو تدوس غلط وانت نايم.
وأحياناً يكلمك بعدها على واتساب: "أنا من الـ IT، اقبل الطلب عشان نصلّح مشكلة".

MITRE مسمّياه T1621، ومجموعات كبيرة استخدمته فعلاً في اختراقات معروفة.

تعمل إيه كمستخدم؟
↳ أي طلب Approve انت مش اللي طالبه = ارفضه، حتى لو جه 50 مرة
↳ لو جالك طلب مش منك، ده معناه إن الباسورد بتاعك مكشوف. غيّره فوراً
↳ بلّغ الـ IT. وماحدش من الـ IT هيطلب منك تقبل طلب على التليفون

تعمل إيه كشركة؟
↳ فعّل number matching: المستخدم يكتب رقم ظاهر على الشاشة بدل ما يدوس Approve وبس
↳ حدّ لعدد طلبات الـ MFA في الدقيقة، ونبّه الـ SOC لما يحصل تكرار
↳ للحسابات الحساسة: مفاتيح FIDO2 أو passkeys. دي مقاومة للـ phishing، ومفيش فيها زرار Approve أصلاً
↳ وراقب الباسوردات المسربة، لأن الهجوم ده بيبدأ بباسورد صح

الـ MFA مهم جداً، بس "اضغط موافق" لوحده مش كفاية النهارده.

حصل معاك قبل كده إن جالك طلب MFA مش منك؟ 👇

🔔 تابعني عشان تفهم الهجمات وتعرف تحمي نفسك منها.

#Cybersecurity #MFA #Phishing #IdentitySecurity
