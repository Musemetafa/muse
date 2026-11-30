# المسح الأول للكلمات المفتاحية — بلا مفتاح API وبلا حساب (2026-11-30)

**التاريخ:** 2026-11-30. **الطريقة:** ثلاث خطوات، كلها بلا مفتاح وبلا تسجيل:
1. إكمال YouTube التلقائي (YouTube autocomplete) عبر `suggestqueries.google.com` (عميل `firefox`، `ds=yt`، `hl=en`، `gl=us`) لست بذور من النيتش.
2. تنقيب نصي في عناوين وأوصاف المنافسين المحفوظة في ملفاتنا (KeyBERT + TF-IDF + تكرار الكلمات).
3. مقارنة النتيجتين مع بيانات vidIQ المحفوظة في `research/vidiq-keywords-2026-11-28.md`.

**الأدوات:** KeyBERT 0.9.0 مع `all-MiniLM-L6-v2`، في بيئة مؤقتة `~/workspace/venv-keywords` (لم يُمسّ أي ملف إنتاج). BERTopic لم يُشغَّل — المجموعة صغيرة (80 وثيقة قصيرة) ولا تكفي لتكوين مواضيع ذات معنى؛ يُعاد النظر فيه حين تكبر المجموعة.

---

## 1. إكمال YouTube التلقائي — بذرة ببذرة

### quiz
1. quiz — 2. quiz game — 3. quizzes — 4. quiz dino — 5. quiz blitz — 6. quiz for kids — 7. quiz game for kids — 8. quizas si quizas no — 9. quiz show — 10. quiz game song

### trivia
1. trivia — 2. trivia questions — 3. trivia games — 4. trivia for seniors — 5. trivia for kids — 6. trivia music — 7. trivia quiz — 8. trivial pursuit — 9. trivia movie — 10. trivia hard

### general knowledge quiz
1. general knowledge quiz — 2. general knowledge quiz hard — 3. general knowledge quiz for kids — 4. general knowledge quiz chunkz — 5. general knowledge quiz multiple choice — 6. general knowledge quiz cdl — 7. general knowledge quiz 100 questions — 8. general knowledge quiz beta squad — 9. general knowledge quiz not multiple choice — 10. general knowledge quiz asmr

### riddles with answers
1. riddles with answers — 2. riddles with answers hard — 3. riddles with answers for kids — 4. riddles with answers in english — 5. riddles with answers for adults — 6. riddles with answers at the end — 7. riddles with answers funny — 8. riddles with answers for grade 5 — 9. riddles with answers in telugu — 10. riddles with answers in english funny

### synonyms quiz
1. synonyms quiz — 2. synonyms quiz for grade 2 — 3. synonyms quiz for grade 3 — 4. synonyms quiz for grade 4 — 5. synonyms quiz grade 1 — 6. synonyms quiz hard — 7. synonyms quiz grade 6 — 8. questions on synonyms and antonyms — 9. synonyms antonyms quiz — 10. synonyms classes

### 2 truths 1 lie
1. 2 truths 1 lie smosh — 2. 2 truths 1 lie — 3. 2 truths 1 lie game — 4. 2 truths 1 lie aphmau — 5. 2 truths 1 lie ideas — 6. 2 truths 1 lie smosh ian — 7. 2 truths 1 lie roblox — 8. 2 truths 1 lie meme — 9. 2 truths 1 lie science — 10. 2 truths 1 lie jynxzi

**ملاحظات على الإكمال:**
- **معدِّلات تتكرر في كل البذور:** hard، for kids، funny، for adults — البحث يضيف صعوبة وجمهوراً، لا موضوعاً جديداً.
- **"for kids" في كل مكان** (quiz for kids، trivia for kids، general knowledge quiz for kids، riddles for kids): جمهور أطفال يبحث كثيراً — محتوانا "ليس للأطفال"، فهذه المعدِّلات جمهور مختلف لا نستهدفه.
- **"synonyms quiz" بحث مدرسي في الغالب:** grade 1–6 تسيطر على الإكمال — جمهور البحث عن المرادفات تلاميذ ومعلمون، لا جمهور كويز بالغين. هذا يحدّ من قيمة حجم البحث (13,517/شهر) كدليل على جمهورنا.
- **"2 truths 1 lie" بحث يقوده صنّاع:** smosh وaphmau وroblox وjynxzi في الإكمال — العبارة مرتبطة بفيديوهات صنّاع معروفين، لا بصيغة كويز عامة.
- **ضجيج يجب استبعاده:** quiz dino، quizas si quizas no، chunkz، beta squad، cdl، smosh، aphmau، roblox، jynxzi، in telugu — أسماء صنّاع أو لغة أخرى أو غير ذي صلة.

---

## 2. تنقيب المنافسين — الكلمات والمواضيع

**المجموعة:** 80 وثيقة من ملفاتنا: عناوين وأوصاف فيديوهات المنافسين وأسماء صفحاتهم وأوصاف محتواهم من `research/facebook-competitor-design-study-2026-11-29.md` (§3) و`research/tiktok-competitors-2026-11-29.md` و`research/facebook-competitors-2026-11-29.md` و`research/synonyms-reference-asadquize-2026-11-27.md`. عناويننا (21 عنواناً) مجموعة مقارنة منفصلة، لم تُنقَّب مع المنافسين.

### KeyBERT — أعلى العبارات (المجموعة كلها، 1–3 كلمات)
| الدرجة | العبارة |
|---|---|
| 0.519 | letters quiz guess |
| 0.392 | guess country flags |
| 0.387 | teeth quiz |
| 0.378 | knowledge quiz options |
| 0.377 | food quizzes kashmiri |
| 0.333 | organs missing letters |
| 0.285 | 12 languages |
| 0.281 | colour choose timer |
| 0.280 | logo flag challenges |
| 0.254 | chemistry elements missing |
| 0.224 | country emoji |
| 0.207 | tests intuition psychology |
| 0.207 | animals seconds pass |
| 0.207 | 25 famous brand |
| 0.179 | citizenship test |
| 0.171 | score dental equipment |

### KeyBERT — تجميع عبر الوثائق (العبارة: عدد الوثائق)
quiz في 43 وثيقة؛ missing letters في 7؛ english في 4؛ guess 12 / guess 10 / letters quiz / guess logo / score / quiz comment في 3 لكل منها؛ guess country / biology quiz / guess flag / riddle / comment score في 2 لكل منها.

### TF-IDF — أعلى المصطلحات
quiz (7.71)، guess (2.85)، riddles (2.00)، trivia (1.85)، english (1.74)، letters / missing / missing letters / missing letters quiz (1.55 لكل منها)، score (1.42)، questions (1.26)، brain (1.22)، quiz nation (1.20)، mingle (1.15)، quizzes (1.14)، usa (1.07)، quiz questions (1.02)، comment (1.01)، test (1.00)، answer (0.99)، anatomy (0.99)، guess 12 (0.98)، quiz comment (0.88)، challenge (0.87).

### تكرار الكلمات (بعد حذف كلمات التوقف)
quiz 59، guess 19، missing 7، letters 7، trivia 6، score 5، comment 5، quizzes 5، english 5، timer 4، questions 4، logo 3، seconds 3، answer 3، test 3، flag 3.

### المواضيع المستخلصة (بتثليث الطرق الثلاث)
1. **"Guess the X" — الفعل المهيمن:** guess هي الكلمة الثانية بعد quiz (19 مرة) — guess the flag، guess the logo، guess the country، guess the animals، guess the language. المنافسون يقودون العنوان بفعل "خمّن"، لا باسم الصيغة.
2. **"Missing letters" — الصيغة المميزة:** أعلى عبارة في KeyBERT وأعلى مصطلحات TF-IDF — صيغة Trivia Mingle (تخمين الكلمة من حروف ناقصة)، ولا تظهر في عناويننا إطلاقاً.
3. **النيتشات لا "المعرفة العامة":** biology، anatomy، chemistry، teeth، dental equipment، circuit symbols، angles، Bible، nurse، US citizenship، food (potato، chai)، languages، birds، professions، months، organs، flags، logos، animals — المنافسون يسمّون الموضوع في العنوان؛ نحن نسمّي الصيغة العامة.
4. **تحدي النتيجة "score X/X":** "Can you score 7/7؟"، "guess 10/10"، "comment your score" — التحدي في العنوان نفسه، والتعليق هو اللعبة.
5. **المؤقَّت:** "in 60 seconds"، "in 3 seconds"، "5-second timer" — الزمن جزء من العنوان.
6. **"Comment your guess/score":** التعليق مذكور في العنوان/الوصف كجزء من اللعبة، لا كطلب في الخاتمة.
7. **جوار تعلّم الإنجليزية:** english quiz، vocabulary، learn english — صفحات تعليم الإنجليزية ضمن قائمة المنافسين، وجمهورها يتداخل مع جمهور الكويز.

**تحذير صريح:** بعض عبارات KeyBERT العليا آثار وثيقة واحدة لا موضوعاً (مثل "food quizzes kashmiri" و"pankaj lingodash quiz" و"pink causes colour" و"leaves ends") — KeyBERT على نصوص قصيرة يضخّم الخصوصيات. المواضيع السبعة أعلاه هي ما أثبتته الطرق الثلاث معاً، لا طريقة واحدة.

---

## 3. المقارنة مع vidIQ — اتفاقات واكتشافات جديدة

بيانات vidIQ (2026-11-27، الولايات المتحدة) من `research/vidiq-keywords-2026-11-28.md`.

### اتفاقات (الإكمال والتنقيب يؤكدان vidIQ)
- **"quiz game":** الإكمال #2 لبذرة quiz؛ vidIQ قاس 730,708 بحث/شهر (overall 71). اتفاق على الشعبية — مع تحذير vidIQ: الأسواق الأولى VN/UZ/PK، جغرافيا خاطئة لنا. الشعبية ≠ جمهورنا.
- **"trivia questions":** الإكمال #2 لبذرة trivia — قلب النيتش، كما في بياناتنا.
- **"guess the flag":** التنقيب يضعه موضوعاً رئيسياً؛ vidIQ قاس 540,598 بحث/شهر (overall 68). صيغة "Guess the X" لها حجم بحث مثبت، لا مجرد انتشار منافسين.
- **"riddles":** TF-IDF #3 عند المنافسين؛ vidIQ قاس 1,077,546 بحث/شهر (overall 69.0) — أوسع بكثير من "riddles with answers" (31,738).
- **"english quiz":** في التنقيب (english 5 مرات)؛ vidIQ قاس 499,502 بحث/شهر (overall 73.7) لكن الطلب -41.6%.
- **"knowledge quiz":** KeyBERT "knowledge quiz options" (0.378)؛ vidIQ قاس 632,139 بحث/شهر (overall 71.0) — أفضل من "general knowledge quiz" (586,953، overall 63.3).
- **"synonyms quiz" (الجمع):** vidIQ قاس 13,517 بحث/شهر (overall 61.4) مقابل المفرد <750؛ التنقيب يؤكد الصيغة (حالة Asad).

### اكتشافات جديدة (ليست في ملف vidIQ)
- **"general knowledge quiz multiple choice"** في الإكمال — يؤكد زاوية الخيارات المتعددة (ترقيتنا رقم 1: A/B/C/D) كعبارة يبحث عنها الناس فعلاً؛ vidIQ لم يقسها.
- **"general knowledge quiz 100 questions"** — زاوية "100 سؤال" (فيديو طويل) لم تُقَس.
- **"trivia for seniors"** — نيتش ديموغرافي (كبار السن) لم يظهر في بحثنا السابق.
- **"riddles with answers for adults" و"funny"** — معدِّلات جمهور جديدة (بالغون، مضحك).
- **"2 truths 1 lie game / ideas / science"** — زوايا "لعبة" و"أفكار" و"علم" للصيغة، لم تُقَس.
- **"synonyms quiz for grade 2/3/4/6"** — هيمنة الصفوف المدرسية على بحث المرادفات (انظر ملاحظة "for kids" أعلاه).

### ما تغيب عنه عناويننا (فجوات من التنقيب)
مقارنة TF-IDF عناويننا (الأعلى: riddles، answers، general knowledge quiz، challenge، pause، catches، lie، did know facts) مع المنافسين:
- **لا نستخدم "Guess" أبداً في العنوان** — المنافسون يقودون به؛ نحن نقود باسم الصيغة ("General Knowledge Quiz | ...").
- **لا "missing letters" إطلاقاً** — الصيغة الرابعة (الترقية 4) لم تُنتَج بعد.
- **لا نيتش في العنوان** (عدا Geography وSchool Subjects) — "General Knowledge Quiz" عام في كل فيديو.
- **لا تحدي نتيجة "score X/X"** — عندنا "Most People Miss #5" (فخ) لا "Can you score 7/7؟".
- **لا زاوية مؤقَّتة** ("in 60 seconds" / "in 3 seconds") في أي عنوان.
- **"comment your score" في الوصف فقط، لا في العنوان** — عند المنافسين في العنوان نفسه.

---

## 4. القيود والخطوات التالية

**القيود:**
- الإكمال لقطة لحظية (2026-11-30، `ds=yt`، إنجليزية أمريكية) تتغير بالوقت والمنطقة؛ إشارة طلب لا حجم بحث.
- مجموعة التنقيب صغيرة (80 وثيقة قصيرة، أغلبها عناوين وأسماء) من ملفاتنا فقط — لا عناوين فيديوهات منافسين مسحوبة مباشرة (تحتاج المتصفح).
- KeyBERT على نصوص قصيرة يضخّم خصوصيات الوثيقة الواحدة (انظر التحذير في §2).
- BERTopic لم يُشغَّل (المجموعة لا تكفي)؛ KeyBERT + TF-IDF + التكرار كافية للمسح الأول.

**الخطوات التالية المقترحة:**
1. **اختبار عنوان يقود بـ "Guess the..."** (مثل "Guess the Flag Quiz | ...") وعنوان نيتش (مثل "Science Quiz | ...") مقابل عناويننا الحالية — متغير واحد، الحكم من الاحتفاظ والإكمال.
2. **إنتاج صيغة missing-letters** (الترقية 4) كفيديو تجريبي — الصيغة الأعلى تعليقاً في المجال.
3. **توسيع مجموعة التنقيب** بعناوين فيديوهات منافسين حقيقية عبر المتصفح (الثلاث صفحات الكبيرة بلا منشورات متقاطعة: Quiz Lite، Quiz Zone Prime، New Quiz) ثم إعادة التشغيل مع BERTopic.
4. **إعادة الإكمال شهرياً** للبذور الست — الإكمال يتغير، والمواسم تظهر (مثل "guess christmas" في vidIQ).
5. **قياس vidIQ للعبارات الجديدة** قبل استخدامها ككلمات رئيسية: "general knowledge quiz multiple choice" و"trivia for seniors" و"general knowledge quiz 100 questions" (5 أرصدة لكل قياس، الرصيد ~100، إعادة التعبئة 2026-12-22).

**ما لم يُفعَل:** لم يُنشَأ أي مفتاح API أو حساب، لم يُثبَّت شيء خارج بيئة مؤقتة (`~/workspace/venv-keywords`)، لم يُنشَر شيء، لم تُمسّ أي حسابات منصات.
