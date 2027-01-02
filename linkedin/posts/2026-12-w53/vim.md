# 2026-12-28 · image vim.png

FIRST COMMENT:
المصادر:
Vim security advisory (CVE-2026-160591): https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh
Patch 9.2.1608: https://github.com/vim/vim/releases/tag/v9.2.1608
oss-security announcement (الـ 6 ثغرات): https://openwall.com/lists/oss-security/2026/12/27/2
The Hacker News: https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html

---
فتحت ملف README.md في Vim؟ ممكن يكون شغّل أوامر على جهازك من غير ما تدوس ولا زرار.

Vim نزّل امبارح تحذير عن ثغرة CVE-2026-160591، تقييمها High، في Vim اللي بيشتغل جوه الـ terminal على Linux وmacOS.

الفكرة ببساطة:
← الـ modeline سطر جوه الملف بيقول لـ Vim يعرض الملف إزاي، وVim بيقراه تلقائي لأي يوزر غير root
← الإعداد modelinestrict (شغال افتراضي) المفروض يمنع الحاجات الخطيرة، بس كان سايب الـ key codes من غير فحص
← الملف بيعيد تعريف الرد اللي الـ terminal بيبعته لوحده لما Vim يفتح (زي مكان الـ cursor)
← فالرد ده يتقري كأنه ضغطات كيبورد بتشغّل أمر من اختيار صاحب الملف، بصلاحياتك أنت

المطلوب علشان الهجمة تنجح:
→ Vim في terminal على نظام Unix-like (الـ GUI مش متأثر)
→ الـ modeline شغال (الافتراضي لأي يوزر عادي)
→ إنك تفتح الملف، بس كده

وحتى لو قفلت الـ modeline مش كفاية: نفس الثغرة موجودة في الـ sandbox، فملف tags خبيث ممكن يشغّل أوامر برضه.

تعمل إيه دلوقتي:
1. حدّث Vim لـ 9.2.1608 أو أحدث (9.2.1611 فيها الـ 6 إصلاحات كلها)
2. على التوزيعات، دوّر في advisory التوزيعة على الـ CVE، لأن الإصلاح ممكن ينزل تحت رقم إصدار أقدم
3. لحد ما تحدّث: متفتحش ملفات أو مشاريع مش موثوقة (وملفات الـ tags بتاعتها) في terminal Vim
4. اعرف إعداداتك بالأمر: :verbose set modeline? modelines? modelinestrict?

لحد دلوقتي مفيش هجمات معروفة، لكن دي تاني مرة السنة دي حماية الـ modeline في Vim تتكسر.

تابعني علشان توصلك الثغرات المهمة أول بأول ومشروحة ببساطة.

#cybersecurity #Linux #infosec
