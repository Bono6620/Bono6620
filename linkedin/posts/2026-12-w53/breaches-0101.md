# 2027-01-01 · breaches-0101.png · breach #18 Foxit + Zapier + Datadog · AR · PUBLISHED 2027-01-01 09:48Z · post 6b377679d4787cd5c71200c0 · urn:li:share:7544701142912544768
idempotency_key: breaches-0101-foxit-zapier-datadog
Facts: Foxit (advisory via THN Jan 1): cross-tenant authorization vulnerability in Foxit Admin Console, attackers accessed customer integration settings and credentials; emergency hotfix released but it doesn't revoke existing credentials; customers told to check sign-ins from 149.88.98[.]71, revoke client secret of Foxit SSO/directory sync app registration, pause directory sync, review permissions, preserve logs; first unauthorized activity Nov 24, detected Dec 29; Huntress: one IP signed in with client secrets to Foxit apps in 100 tenants, 591 sign-ins in 16 minutes on Dec 31, then requested tokens for ARM, Key Vault, Storage, Exchange Online. Zapier (security bulletin Dec 31): unauthorized third party used a Zapier team member's account to access Looker analytics tool, queried customer records and Zap configuration data between Mar 30 and Jul 27 2026; how account was compromised not disclosed; credentials entered directly in Zap steps (webhooks, Code by Zapier, URLs) treated as exposed; names, emails, hashed passwords, subset of support tickets queried; enforced SSO+MFA, released credential cleanup tool. Datadog (Reuters via THN): partner network accounts affected after an employee's credentials leaked; remediated.

3 شركات سوفتوير بتستخدمها شركات كتير اتخترقت، ومفاتيح دخول عملائها في خطر 🚨
ملخص الاختراقات اليومي #18

1️⃣ Foxit (برامج PDF)
← الهاكرز دخلوا Foxit Admin Console ووصلوا لإعدادات الربط وبيانات الدخول بتاعة العملاء.
← حسب Huntress: عنوان IP واحد دخل على تطبيقات Foxit في 100 شركة مختلفة، 591 تسجيل دخول في 16 دقيقة بس يوم 31 ديسمبر، وبعدها طلب صلاحيات على Key Vault وStorage وExchange Online.
← Foxit نزّلت hotfix، لكنه مش بيلغي الـ secrets القديمة.
🔓 نقطة الضعف: ثغرة cross-tenant authorization في Foxit Admin Console.
👈 لو بتستخدم Foxit SSO مع Microsoft Entra: الغي الـ client secret بتاع التطبيق، وقّف الـ directory sync، وراجع الـ sign-in logs واحفظها.

2️⃣ Zapier (منصة أتمتة)
← حد استخدم حساب موظف في Zapier ودخل على أداة التحليلات Looker، وعمل queries على بيانات العملاء وإعدادات الـ Zaps من مارس لحد يوليو 2026.
← أي API key أو token أو password متحط مباشرة جوه خطوة في الـ Zap يعتبر مكشوف.
← اتعمل queries كمان على أسماء وإيميلات وباسوردات متشفّرة (hashed) وجزء من تذاكر الدعم.
🔓 نقطة الضعف: حساب موظف اتستخدم، لكن إزاي الحساب اتسرق لسه متعلنش.
👈 لو عندك Zaps: استخدم أداة الـ credential cleanup بتاعتهم، وغيّر أي مفتاح كان مكتوب جوه الخطوات.

3️⃣ Datadog
← حسابات في برنامج الشركاء بتاعها اتأثرت، والشركة قالت إن المشكلة اتحلّت وباقي الأنظمة والعملاء مش متأثرين.
🔓 نقطة الضعف: بيانات دخول موظف اتسرّبت.

الدرس: المفتاح اللي بتديه لأي أداة خارجية هو جزء من سطح الهجوم بتاعك. خزّنه في المكان الآمن، واديله أقل صلاحيات ممكنة.

المصادر في أول كومنت 👇
تابعني علشان توصلك أخبار الاختراقات والثغرات أول بأول 🔔

#Cybersecurity #DataBreach #SupplyChainSecurity #أمن_المعلومات

---
firstComment:
المصادر:
1) Foxit (الإشعارات الأمنية): https://www.foxit.com/support/security-advisories/
2) Foxit (The Hacker News): https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html
3) Zapier (البيان الأمني): https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool
4) Zapier وDatadog (The Hacker News): https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html
5) Datadog (Reuters): https://www.reuters.com/technology/hackers-breached-datadog-system-accessed-partner-data-information-reports-2026-12-31/
