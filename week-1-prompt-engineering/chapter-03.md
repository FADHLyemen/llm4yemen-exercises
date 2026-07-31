# الفصل الثالث · Chapter 3

{% raw %}

**العناصر الستّة للأمر الفعّال**  
*The Six Elements of an Effective Prompt*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner): identify the six elements in a prompt written for you. Read the prompt below and label each element:

"You are a math teacher for high-school students. I'm a Yemeni 11th-grade science student. Explain Limits to me in 300 words, in three paragraphs: definition, examples, application on a graph. Use Eastern Arabic numerals, and avoid complex mathematical symbols."

Output: a list of 6 elements with each labeled. Success criterion: you label all six accurately.

Exercise 2 (Beginner(: rewrite a simple prompt (5 words) by adding each element gradually, as in the chapter example. Pick a topic from your life (email, message, summary). Output: 6 progressive versions of the same prompt. Success criterion: each version differs from the previous one by adding exactly one element. Exercise 3 )Intermediate): build an engineered prompt for a real professional task. Pick a task you'll actually do this week: summarize a lecture, write a CV, translate a document. Build the prompt with the six elements. Send it to the model and rate the output. Output: a written prompt + the model's output + a rating out of 10. Success criterion: the output is at least 80% usable. Exercise 4 (Intermediate): compare an "amateur" prompt with an "engineered" one. Take a task. Write a two-line amateur version and a six-element engineered version. Send both to the same model. Analyze the quality gap.

Output: two prompt versions + two answers + a comparison table on 5 criteria (accuracy, usefulness, length, format, readiness(. Success criterion: you can explain the difference in numbers, not impressions. Exercise 5 (Challenge): create a reusable "template." Pick a task you'll repeat )e.g., summarizing articles, replying to client emails). Build a prompt template containing the six elements, where only a few variables change between uses. Test it on three different cases. Output: a text template + 3 applications + your notes. Success criterion: the template works on all three cases without major editing. Hint: use square-bracket variables ]like this[ inside the template, so you know what to swap each time.

Solution Key Exercise 1: - Role: "math teacher for high-school students" Context: "11th-grade science student in Yemen" -

**Task:** 

"Explain Limits in 300 words" - Format: "three paragraphs: definition, examples, graph application" - Examples: implicit in "graph application" - Constraints: "Eastern Arabic numerals, no complex symbols" Exercise 2: a sample progression from "Explain contracts" to "You are a lawyer specializing in Gulf employment contracts. I'm a Yemeni employee about to sign in Dubai. Explain the five most important clauses in 400 words. Write as a checklist with notes under each. Example of a clause that worries me: 'early contract termination.' Don't give me legal advice; tell me what to ask the lawyer." Exercise 3: before rating, read the output aloud. If it's clear and ready to use immediately, you're at 8/10 or higher. If it needs heavy editing, 5–7. If it's not useful, 1–4 — rewrite the prompt. Exercise 4: expected difference: 60–80% in readiness, 2–3× in length, a noticeable accuracy gap. The amateur prompt requires 30 minutes of editing afterward; the engineered prompt requires 5 minutes. Exercise 5: a sample template:

You are ]role[. I am ]my situation[.

**Task:**  ]verb + topic + quantity[. Format: ]output shape[. Example of what I want: ]brief example[. Don't: ]constraint 1[, ]constraint 2[, ]constraint Input: ]variable content here[

Self-Assessment ☐ Can I write an engineered prompt with all six elements without looking at the book? ☐ Do I understand the difference between "context" and "role"? ☐ Do I know when to use examples and when they're not needed? ☐ Do I write constraints frankly from the angle of "what I don't want"? ☐ Do I have a personal template I use for repeated prompts?

Chapter Capstone Pick a real task in your life or studies. Build a complete engineered prompt with all six elements. Save it to prompts/ my-first-engineered-prompt.md. This is the first entry in the personal prompt library you'll complete in Chapter 10.

Review Questions 1. Why do we separate "context" from "role" even though the difference is subtle? 2. When is the examples element (Few-shot( crucial, and when is it not necessary? 3. Why do we write constraints )"don't do") rather than just stating the positive task?

Chapter 4: Foundational Techniques — Zero-shot, Few-shot, Chain-of-Thought ۡ ﴾ َفَ َال يَتَدَب ُأَّرونَ ۡٱلقُأ ۡر َء ۚانَ َولَ ۡو َكانَ ِّم ۡن ِّعن ِّد غ َۡي ِّر ٱ َّ ِّ لَ َو َجدُأواْ ِّفي ِّه ﴿ٱخ ِّت ٰلَ ٗفا َك ِّث ٗيرا "Then do they not reflect upon the Quran? If it had been from anyone other than Allah, they would have found in it much contradiction."

Three Techniques That Underpin Everything Else The previous chapter laid out the framework. This chapter is about technique. Three core techniques compose your daily kit: Zero-shot, Few-shot, and Chain-of-Thought. Every prompt you write in your professional life will use one of them, or a mix.

We'll take each technique in turn, understand how it works, see when it succeeds and when it fails, and practice with it.

Zero-shot: Prompting Without Examples The name literally means "zero examples." You give the model the task only, without showing it exactly what you want. It is the simplest technique, and the one most people use unconsciously. Zero-shot example:

"Classify this sentence as positive, negative, or neutral: 'Service was slow but the food was delicious.'"

The model has seen no example. But it understands the task because it was trained on millions of classification examples. It will say "neutral" or "mixed" — both reasonable.

When does Zero-shot succeed? - Common tasks:

summarizing, translating, general classification, factual Q&A. When outputs are predictable and standardized. - When the task is short (one to three lines(. When does Zero-shot fail? - Very specialized tasks (legal text classification, mood-emoji classification). - When a specific style (e.g., a local dialect) is required. - When unusual output schemas are needed (e.g., a custom JSON shape). Tip: always start with Zero-shot. If it works, great. If not, move to Few-shot.

Few-shot: The Power of Examples In Few-shot, you give the model a small number of examples )usually 2 to 5) before stating the actual task. The model learns the pattern from the examples and applies it. Few-shot example for classifying Yemeni news:

You are a news classifier. Classify each headline i Headline: "Diesel prices in Taiz rise by 12%" Classification: Economy

Headline: "Ahli Sanaa beats Sha'b Ibb 2-1" Classification: Sports

Headline: "Foreign ministers meet in Riyadh" Classification: Politics

Headline: "New vaccination campaign in Aden to comb Classification: ___ The model will complete: "Health." Notice: - Examples teach the model what counts as "Economy" vs. "Politics" in your context. - The format is fixed (Headline: ..., Classification: ...). - Three examples are enough for most tasks. When is Few-shot most powerful? - In precise classification tasks. - When you need a fixed style or output schema. - When the "internal language" of your domain is unknown to the model (e.g., classifying customer messages with internal codes(.

How many examples? - Simple task: 2–3 examples. - Medium task:

4–6 examples.

- Complex task (e.g., 10-class classification): 10–15 examples; you may need fine-tuning. Common Few-shot mistakes: - All examples from one class (no balance). - Examples that are too long (consume Tokens). Examples with errors (the model will learn the error!).

Chain-of-Thought )CoT): "Think Out Loud" A technique discovered in 2022 that changed the world. The idea: when you ask the model to reason step by step before answering,

its accuracy on reasoning tasks improves dramatically. The reason: the model generates each next word based on prior words. If it jumps directly to the answer, it fails on complex tasks. If it writes intermediate steps first, each step is an "anchor" for the next. Example without CoT:

"If Ahmad bought 3 kilos of onions at 1500 Yemeni rial per kilo, then sold them at a 20% profit in Sanaa, what was his total profit?"

The model may answer fast: "900 rial," and may or may not be correct. Same example with CoT:

Same question + "Think step by step, then give the final answer."

The model writes: 1. Price per kilo: 1500 rial 2. Number of kilos: 3 3. Cost of purchase: 1500 × 3 = 4500 rial 4. Profit at 20% of cost: 4500 × 0.20 = 900 rial 5. Final answer: 900 rial You can now verify each step. And even if the final answer is the same, the bigger benefit is that you can catch a flawed step in the model's reasoning.

Common phrasings to trigger CoT: - "Think step by step." "Explain your reasoning, then give the answer." - "Let's think step by step." (very effective in English) - "Before answering, state your assumptions and analytical steps." When does CoT help? - Math problems. - Logical reasoning. Complex multi-step analysis. - Decisions depending on multiple factors. When is CoT harmful? - Simple tasks (classification, short translation(: adds length without benefit. - Creative tasks )poetry, design): may stifle flow. - In APIs: consumes more Tokens, costs more.

The Three Techniques in Real Work Realistic scenario: you're a translator receiving medical documents. For each subtask, the right technique: Subtask 1 — recognizing the language of a term: Zero-shot suffices ("Is this term English or French?"(.

Subtask 2 — standardizing translation according to the client's glossary: Few-shot is essential (give 5–10 terms with approved translations; the model adheres). Subtask 3 — decision: does the translation need clarification for the local reader?: CoT helps )"Think: is the term known to the Arab reader? If not, suggest a brief clarification"). Use them together and you save hours.

Track A Hands-On — Content Writing You want to write social media posts for an Arab client who owns a clothing store. Methodology: 1. Start with Zero-shot: "Write me 3 Instagram captions about Eid discounts." 2. Result is generic. Move to Few-shot: This is my caption style:

"Ramadan is near, and your closet deserves its gues "Every discount... an invitation to renew. Up to 40

"Eid without a new dress? Eid only comes once a yea Write me 5 captions in this style for a 30% Eid alYou'll get captions that match your style precisely.

Track B Hands-On — Coding You're writing a function that cleans Arabic text of extra spaces and diacritics. Methodology: 1. CoT first: "Think about edge cases first, then write the code." The model will organize its thinking: what about spacing between two lines? Tabs? Compound diacritics? Then it writes code that covers them all. 1. Few-shot to test the code: give 5 inputs and 5 expected outputs, then ask it to write a function clean_arabic(text) that passes all the tests.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مبتدئ)َ :حدّد العناصر الستة في َمر َمكتوب لك .اقر األَمر التالي، و َحدّد ك ّل عنصر:

ي في "أَنت معلّم رياضيّات لطالب الثانوية .أَنا طالب ّ صف ثاني ثانوي علم ّ اليمن .اشرح لي مفهوم النهايات ( )Limitsفي  300كلمة ،بثالث فقرات: ت َعريف ،أَمثلة ،تطبيق على شكل بياني .است َخدم األرقام العربية الشرقية، وال ت َستخدم رموزا ً رياضية معقّدة".

ستّة الناتج :قائمة بـ  6عناصر مع ت َحديد ك ّل منها .معيار النجاح :ت َ َحدّد العناصر ال ّ بدقّة.

تمرين ( ٢مبتدئ)ِّ َ :عد صياغة َمر بسيط ( 5كلمات) بإضافة ك ّل عنصر ت َدريجياً، كما في مثال الفصل .اخت َر َموضوعا ً من حياتك (إيميل ،رسالة ،ت َلخيص). الناتج 6 :نسخ متَدَ ّرجة لنفس األَمر .معيار النجاح :ك ّل نسخة ت َختلف عن سابقتها بإضافة عنصر واحد. ست َفعلها فعالً هذا تمرين ( ٣متو ّ ابن َمرا ً مهندَسا ً ل َم َه ّمة مهنيّة .اخت َر َم َه ّمة َ سط)ِّ : ابن األَمر بالعناصر الستة. األسبوع :ت َلخيص محاضرة ،كتابة  ،CVترجمة وثيقةِّ . َرسله للنموذج ،وق ِّيّم الناتج. الناتجَ :مر مكتوب  +ناتج النموذج  +ت َقييم من  10على جودة الناتج .معيار النجاح :الناتج يَصلح لالستخدام بـ  ٪80على األَق ّل. سط) :قارن " َمر ها ٍو" مع " َمر مهندَس"ُ .أخذ َم َه ّمة ،اكتب نسخة تمرين ( ٤متو ّ ستّةَ .رسل كليهما لنفس النموذج. طرين ،ونسخة مهندَسة بالعناصر ال ّ هاوية في َ س َ َحلّل الفرق في الجودة. الناتج :نسختان من األَمر  +إجابتان  +جدول مقارنة بـ  5معايير (الدقّة ،الفائدة، الطول ،التنسيق ،الجاهزية لالستخدام) .معيار النجاح :تستطيع شرح الفرق بأَرقام ال بانطباعات. ستَك َّررها كثيرا ً تمرين ( ٥تح ّدٍّ) :نشئ "قالباً" قابالً عادة االستخدام .اخت َر َم َه ّمة َ ابن قالبا ً لألمر يَحوي العناصر (مثالً :ت َلخيص مقال ،و ردّ على إيميل عميل)ِّ .

ستّة ،حيث ت َتغيّر متغيّرات قليلة فقط بين االستخدامات .اخت َبره على ثالث حاالت ال ّ مختلفة. ي  3 +ت َطبيقات  +مالحظاتك .معيار النجاح :القالب يَعمل على الناتج :قالب نَ ّ ص ّ الحاالت الثالث دون ت َعديل جوهري. تلميح :استخدم متغيّرات بين َقواس َمربّعة [مثل هذا] داخل القالب ،لت َعرف ما الذي مرة. تُأغَيّره في ك ّل ّ

مفتاح الح ّل صف التمرين  - :١الدور" :معلّم رياضيّات لطالب الثانوية"  -السياق" :طالب ّ ي في اليمن"  -المه ّمة" :اشرح مفهوم النهايات في  300كلمة" - ثاني ثانوي علم ّ التنسيق" :ثالث فقرات :ت َعريفَ ،مثلة ،تطبيق بياني"  -األَمثلة :ضمنيّة في "تطبيق بياني"  -القيودَ " :رقام عربية شرقية ،ال رموز معقّدة" صص في للتدرج :من "اشرح لي العقود" إلى " َنت التمرين  :٢نَموذج محام متخ ّ ّ ٍ ّ سيوقّع عقد عمل في دبي .اشرح لي البنود عقود العمل في الخليجَ .نا موظف يَمني َ الخمسة األكثر َهمية في  400كلمة .اكتبها كـ َ checklistمع مالحظات ت َحت ك ّل عطني نصائح قانونية بل بند .مثال على البند الذي يُأقلقني' :إنهاء العقد قبل المدّة' .ال ت ُأ ِّ َخبرني ماذا َسأل المحامي".

التمرين  :٣قبل التَّقييم ،اقر الناتج بصوت عا ٍل .إن كان واضحا ً وقابالً لالستخدام مباشرةَ ،نت في  8/10و َعلى .إن كان يَحتاج إلى ت َحرير كثيف .7-5 ،إن كان غير مفيد 4-1 ،و َ ِّعد صياغة األَمر. التمرين  :٤الفرق المتوقّع :في الجاهزية لالستخدام بنسبة  ،٪80-60في الطول بفرق  ،×3-2في الدقّة بفرق ملحوظ .األَمر الهاوي يَحتاج ت َحريرا ً لمدّة  30دقيقة بعده ،األَمر المهندَس يَحتاج  5دقائق. التمرين  :٥قالب نَموذجي: َنت [دور]. أ َنا [وصف موقفي]. أ ّة[ :فعل  +موضوع  +كم]. ُهم الم التنسيق[ :شكل الناتج]. ُريد[ :مثال موجز]. مثال على ما أ ال َ تفعل[ :قيد [ ،]١قيد [ ،]٢قيد .]٣ ُدخل: الم ّر هنا] [محتوى المتغي

تقييم ذاتي ستّة دون النَّظر إلى الكتاب؟ ☐ هل َستطيع كتابة َمر مهندَس بك ّل العناصر ال ّ ☐ هل َفهم الفرق بين "السياق" و "الدور"؟ ☐ هل ُأدرك متى َستخدم األَمثلة ومتى ال َحتاجها؟ ☐ هل َكتب القيود من زاوية "ما ال ُأريد" بصراحة؟ َكررة؟ ي َستخدمه في األَوامر المت ّ ☐ هل عندي قالب شخص ّ

مشروع الفصل ابن لها َمرا ً مهندَسا ً كامالً بالعناصر اخت َر َم َه ّمة حقيقية في حياتك و دراستكِّ . ملف -prompts/my-first-engineered ال ّ ستّةَ .حفّظه في ّ ست َكتمل في .prompt.mdهذا َ ّول مدخل في مكتبة األَوامر الشخصية التي َ الفصل العاشر.

أَسئلة المراجعة َفصل بين "السياق" و "الدور" مع ّن الفرق دقيق بينهما؟ .1لماذا ن ِّ .2متى يَكون عنصر األَمثلة ( )Few-shotمه ّما ً ومتى ال يَكون ضروريّاً؟ .3لماذا نَكتب القيود ("ال ت َفعل") بدالً من االكتفاء بكتابة المه ّمة ا يجابية؟

الفصل الرابع :تقنيات أساسيّة — ،Zero-shot Few-shot، Chain-of-Thought ﴿ َفَ َال يَتَدَب ُأَّرونَ ۡٱلقُأ ۡر َء ۚانَ َولَ ۡو َكانَ ِّم ۡن ِّعن ِّد غ َۡي ِّر ٱ َّ ِّ لَ َو َجدُأواْ ِّفي ِّه ۡ ٱخ ِّت ٰلَ ٗفا َك ِّث ٗيرا﴾

ثالث تقنيات تَبني عليها ك ّل شيء آخر في الفصل السابق َر َيْنا ا طار العام لألمر المهندَس .في هذا الفصل ندخل إلى عدّتك اليومية ,Few-shot ,Zero-shot :و التقنيات .ثالث تقنيات ساسية تُأك ّ َِّون ُأ سيَستخدم واحدة منها، .Chain-of-Thoughtكل َمر ت َكتبه في حياتك العملية َ و َمزيجا ً منها. سنَأخذ ك َّل تقنية على ِّحدَة ،نَفهم كيف ت َعمل ،نَرى متى ت َنفع ومتى ت َفشل ،ونَت َ َم ّرن َ عليها.

:Zero-shotاألمر بدون أَمثلة اسم التقنية حرفيا ً يعني "صفر َمثلة"َ .نت تُأعطي النموذج ال ُأمه ّمة فقط ،دون ن تُأريه ماذا تُأريد بالضبط .هي َبسط تقنية ،وهي ما يَستخدمه َكثر الناس بشكل غير واعٍ. مثال :Zero-shot

"صنّف هذه الجملة على أنّها إيجابيّة ،سلبيّة ،أو محايدة' :الخدمة كانت بطيئة ّ لكن الطعام لذيذ"'.

النموذج لم يَ َر مثاالً .لكنّه يَفهم المه ّمة ألنّه د ِّ ُّأرب على ماليين َمثلة التَّصنيف. ي. َ سيَقول" :محايدة" و "مختلطة" ،وهذا منطق ّ متى يَنجح Zero-shot؟  -المها ّم الشائعة :ت َلخيص ،ترجمة ،ت َصنيف عام ،إجابة ي - .حين ت َكون ال ُأمخرجات َمت َوقّعة وقياسيّة - .حين ت َكون المه ّمة بسيطة سؤال معرف ّ (سطر إلى ثالثة). صصة جدّا ً (تصنيف نصوص قانونية، متى يَفشل Zero-shot؟  -المها ّم المتخ ّ ت َصنيف إيموجي مزاج) - .حين ت َتطلّب ُأسلوبا ً معيّنا ً ال يَعرفه النموذج (مثل لهجة صص). محلّية) - .حين ت َتطلّب صيغة ناتج غير شائعة (مثالً  JSONبهيكل مخ َّ

نصيحة :ابد دائما ً بـ  .Zero-shotإن نَجح ،ممتاز .إن لم يَنجح ،انتقل إلى -Few .shot

قوة األَمثلة ّ :Few-shot في  ،Few-shotتُأعطي النموذج عددا ً قليالً من األَمثلة (عادة ً  2إلى  )5قبل ن ت َطلب ال ُأمه ّمة الفعلية .النموذج يَت َعلّم النمط من األَمثلة ويُأ َ طبّقه. مثال  Few-shotل َمه ّمة تَصنيف األَخبار اليمنية:

ّ َنت ُ ّف كل خبر إلى :سياسة ،اقتصاد ،رياض َن َخبار .ص ِّف أ َن مص أ َسعار الديزل في َ ّ بنسبة "٪١٢ تعز الخبر" :ارتفاع أ التصنيف :اقتصاد َهلي صنعاء َ يفوز على شعب إب "1-2 الخبر" :أ التصنيف :رياضة

الخبر" :اجتماع وزراء الخارجية في الرياض" التصنيف :سياسة الخبر" :حملة َ تطعيم جديدة في عدن لمكافحة الكوليرا" التصنيف___ : سيَكمل" :ص ّحة" .الحظ - :األَمثلة تُأعَلّم النموذج ما هو "اقتصاد" مقابل النموذج َ "سياسة" في سياقك - .التنسيق ثابت (الخبر ،... :التصنيف - .)... :األَمثلة الثالثة كافية لمعظم المها ّم. قوة Few-shot؟  -في مها ّم التصنيف الدقيقة - .حين تُأريد نَمطا ً ثابتا ً متى تَزداد ّ صيَغ - .حين ت َكون "اللغة الداخلية" ل َمجالك غير َمعروفة للنموذج لألسلوب و ال ِّ ّ ( َمثالً :ت َصنيف رسائل العمالء بأكواد داخلية). كم عدد األَمثلة المطلوبة؟ َ -م َه ّمة بسيطةَ 3-2 :مثلةَ - .م َه ّمة متوسّطةَ 6-4 :مثلة. َم َه ّمة معقّدة (مثالً ت َصنيف بـ  10فئات)َ 15-10 :مثلة ،وقد ت َحتاج -Fine.tuning أَخطاء شائعة في َ - :Few-shotمثلة كلّها من فئة واحدة (ال ت َوازن)َ - .مثلة سيَتعلّم الخطأ!). طويلة جدّا ً (ت َستهلك َ - .)Tokensمثلة بأخطاء (النموذج َ

(" :Chain-of-Thought )CoTفَ ِ ّكر بصوت عا ٍّل" تقنية اكتُأشفت عام  2022و َ غيّرت العالم .الفكرة :حين ت َطلب من النموذج ن يُأف ّكر خطوة بخطوة قبل ا جابة ،ت َتحسّن دقّته في المها ّم االستداللية ت َ َحسّنا ً مذهالً. السبب :النموذج بطبيعته يُأولّد الكلمة التالية بنا ًء على الكلمات السابقة .إن قَفز مباشرة ً إلى ا جابة ،يَفشل في المها ّم المعقّدة .إن َكت َب خطواته َ ّوالً ،ت َكون ك ّل خطوة "نَقطة ارتكاز" للخطوة التالية. مثال بدون :CoT

ي للكيلو ،ثم باعه "إذا اشترى أَحمد  3كيلو من البصل بـ  1500لاير يمن ّ بربح  ٪20في صنعاء ،كم ربحه اإلجمالي؟"

النموذج قد يُأجيب بسرعة 900" :لاير" ،وقد يَكون صحيحا ً وقد ال يَكون. نفس المثال مع :CoT

عط اإلجابة النهائية"'. "نفس السؤال ' +فَ ّكر خطوة بخطوة ،ثم أ َ ِ

سيَكتب .1 :سعر الكيلو 1500 :لاير  .2عدد الكيلوات .3 3 :تكلفة الشراء: النموذج َ 4500 = 3 × 1500لاير  .4الربح  ٪20من تكلفة الشراء= 0.20 × 4500 : 900لاير  .5ا جابة النهائية 900 :لاير اآلن َنت ت َستطيع التَّحقّق من ك ّل خطوة .وحتى إن كان الجواب نفسه ،الفائدة الكبرى نّك َصبَحت قادرا ً على اكتشاف خطأ في تَفكير النموذج. عط ِصيَغ شائعة لتَفعيل " - :CoTف ّكر خطوة بخطوة" - ".اشرح ت َفكيرك ثم َ ِّ ا جابة( ".Let's think step by step" - ".فعّالة جدّا ً با نجليزية) " -قبل ن تُأجيب ،اذكر افتراضاتك ومراحل ت َحليلك". متى تَنفع CoT؟  -مسائل رياضية - .استدالل منطقي - .ت َحليل معقّد بعدّة ُأخطوات. اتّخاذ قرارات ت َعتمد على عوامل مت َعدّدة.ضارة؟  -مها ّم بسيطة (ت َصنيف ،ترجمة قصيرة) :تُأطيل بال فائدة. متى تَكون CoT ّ مها ّم إبداعية (شعر ،ت َصميم) :قد ت َخنُأق التَّدفّق - .في  :APIsت َستهلك Tokensكثر ،وكلفتها َعلى.

واقعي التقنيات الثالث في عمل ّ يَ :نت مترجم يَستلم وثائق طبية للترجمةِّ .لك ّل مه ّمة فرعيّة، ت َخيّل سيناريو واقع ّ التقنية المناسبة: التعرف على لغة المصطلح Zero-shot :كافٍ ("هل هذا مه ّمة فرعية — ١ ّ المصطلح با نجليزية و الفرنسية؟"). مه ّمة فرعية  — ٢تَوحيد ترجمة المصطلحات حسب قائمة العميلFew-shot : ضروري (تُأعطيه َ 10-5مصطلحات مع ترجماتها المعتمدة ،فيتقيّد بها). مه ّمة فرعية  — ٣قرار :هل الترجمة تَتطلّب تَوضيحا ً للقارئ المحلّي؟ CoT : يَنفع ("ف ّكر :هل المصطلح معروف للقارئ العربي؟ إن ال ،اقترح ت َوضيحا ً قصيراً"). استخدمها َمعاً ،ت َختصر ساعات.

تطبيق عملي للمسار "أ" — كاتب محتوى ت َريد كتابة منشورات سوشيال ميديا لعميل عربي يَملك متجر مالبس. المنهجية .1 :ابد " :Zero-shotاكتب لي  3منشورات إنستغرام عن خصومات العيد .2 ".النتيجة عاديّة .انتقل إلى :Few-shot

ُسلوب منشوراتي: هذا أ َّب ،وخزانتك َ ّ ضيوفها 🌙" تستحق َر "رمضان ق ّ َ تخفيض ...دعوة لتجّ دد .خصومات حتى "٪40 "كل

ّة في السن "العيد بدون فستان جديد؟ عيدنا ما يجي إال مر ِّخصم  ٪30بمناسبة عيد اكتب لي  5منشورات بنفس األُسلوب ل ست َحصل على منشورات تُأشبه ُأسلوبك تماماً. َ

تطبيق عملي للمسار "ب" — مبرمج ت َكتب دالّة تُأن ِّ ّ َظف نصوصا ً عربيّة من المسافات الزائدة والتشكيل. المنهجيةّ CoT .1 :والً" :فَ ّكر في الحاالت الحدّية ّوالً ،ثم اكتب الكود". سيُأن ّ سطرين؟ ماذا عن TAB؟ ماذا عن َظم ت َفكيره :ماذا عن المسافة بين النموذج َ َ التشكيل المر ّكب؟ ثم يَكتب كودا ً يُأغ ّ َطيها كلّها. عط النموذج  5مدخالت و  5مخرجات Few-shot .1الختبار الكودِّ َ : مت ََوقَّعة ،ثم اطلب منه كتابة دالّة ( clean_arabic)textت َجتاز كل االختبارات.

</div>

---

[← Ch 2](chapter-02.md) · [Home](README.md) · [Ch 4 →](chapter-04.md)
{% endraw %}
