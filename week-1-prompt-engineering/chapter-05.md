# الفصل الخامس · Chapter 5

{% raw %}

**تقنيات متقدّمة — Tree-of-Thoughts**  
*Advanced Techniques — Tree-of-Thoughts*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner): use Meta-prompting to improve a simple prompt: "Write me an apology email." Ask the model to improve it. Output: an improved version + explanation. Success criterion: the new prompt contains at least 4 of the six elements.

Exercise 2 (Beginner(: use Self-Consistency on a problem. Ask the model to solve a math problem 5 times (Regenerate) and compare answers. Output: 5 answers with the most frequent identified. Success criterion: you understand why consensus improves reliability. Exercise 3 (Intermediate): build Tree-of-Thoughts for a personal decision. Pick a decision (e.g., "Should I study abroad or finish in Yemen?"). Execute the three steps (branch, evaluate, select). Output: an analysis with multiple branches and a backed decision. Success criterion: you can explain why you chose what you chose. Exercise 4 )Intermediate): simulate ReAct manually. Pick a question that needs research: "What's the average software engineer salary in the UAE in 2026?" Use the model to think, search Google, then feed the result back to the model.

Output: an attempt at simulated ReAct with notes on what the model did vs. what you did. Success criterion: you understand why ReAct beats hallucination. Exercise 5 (Challenge): combine all techniques. Take "How do I improve my income within 12 months?" and use at least 4 techniques: Meta-prompting to improve the question, ToT to explore options, CoT to analyze each, Self-Consistency for the final decision. Output: a complete analytical document with the techniques used at each stage. Success criterion: the document contains at least 4 considered options and a final decision with rationale. Hint: this exercise can take a full hour. Don't rush — this is practice for organized thinking, not speed.

Solution Key Exercise 1: a model improved prompt contains: - A role (e.g., "professional writer"( - Context (the office, client, situation) -

Specific task (length, type) - Tone (formal/warm) - Constraints (no excuses, no long justifications) Exercise 2: in 5 attempts, expect 4 or 5 matching answers for simple problems. For complex ones, you might see 3-2-0 )two common answers and one outlier). The common answer is best. Exercise 3: a good ToT reveals options you weren't considering. For example, on "study abroad," you may discover the "remote study + parallel freelance" option. Exercise 4: simulating ReAct takes patience. The takeaway: you understand why modern tools (like Claude with Web Search( are powerful. Exercise 5: a sample document: Stage 1 (Meta-prompting): improved prompt.

Stage 2 )ToT(: 4 options )network expansion, new sk Stage 3 (CoT for each option): cost-benefit analysi

Stage 4 )Self-Consistency): repeat the analysis, pi Final decision: ...

Self-Assessment ☐ Can I explain Tree-of-Thoughts with an example from my life? ☐ Do I understand why ReAct overcomes hallucination on recent information? ☐ Do I see when Self-Consistency justifies the extra cost? ☐ Do I use Meta-prompting regularly to improve my prompts? ☐ Can I combine 3 techniques in one task without confusion?

Chapter Capstone Pick an important career decision facing you or someone close to you. Build a complete analysis using ToT + CoT + SelfConsistency. Save the analysis to prompts/decisionframework.md. This is a template you'll use for every important decision from now on.

Review Questions 1. What is the fundamental difference between Chain-ofThought and Tree-of-Thoughts in terms of exploring the space? 2. Why is ReAct considered to go beyond mere "prompt engineering" into "systems engineering"? 3. When is Meta-prompting most useful: at the start of a project, midway, or at every stage? Why?

Chapter 6: Structured Prompts — XML and Markdown ﴿﴾ ِّإنَّا ُأك َّل ش َۡيءٍ َخلَ ۡق ٰنَهُأ ِّبقَدَ ٖر "Indeed, all things We created with predestination."

Why Structure? Chapter 3 taught the six elements. If your prompt is two or three sentences, you don't need structure — write it as plain text and you're done. But when prompts grow — embedded documents, multiple examples, detailed instructions — the model starts to falter. It forgets your initial instructions, mixes data with directives, and gives you mixed-up output. The solution: structure the prompt with XML tags or Markdown. This is not technical complexity, it's a map that helps the model distinguish parts of the prompt. Anthropic (Claude's maker) officially recommends XML because their

model is well-trained on it. ChatGPT and Gemini understand it too.

XML Tags: What Are They? XML tags are open/close markers shaped

like >tag<content>/tag<. Think of them as different highlighter colors on parts of your prompt. When you say to the model "this is the context," everything between >context< and >/context< is context. Common tags: - >context< — background information >task< — the task - >example< — an example >instructions< — the directives - >format< — the output format - >constraints< — constraints - >input< — input data - >output< — output schema You're free to choose tag names. But use clear, consistent names across your project.

A Simple Prompt Without Structure:

"I'm a marketing manager wanting product copy. The product: Yemeni sidr honey. Audience: Gulf women aged 30-45. Format: 100 words, 3 strong sentences. Style example: 'Honey from the heart of the desert, chosen by elders...'. Don't use English words. Write now."

This is correct, but it muddles in the model's mind. Audience may blur with product.

The Same Prompt Structured with XML:

>role<You are a professional Arabic copywriter.>/ro >context< Company: a honey farm in Hadhramaut.

Product: authentic Yemeni sidr honey.

Target audience: Gulf women (30-45) interested in n Platform: Instagram. >/context<

>task< Write a product description in 100 words, in 3 stro >/task<

>example< "Honey from the heart of the desert, chosen by elde >/example<

>constraints< - Do not use any English word - Do not exceed 100 words - Exactly 3 sentences - Avoid blunt exaggeration >/constraints<

The model sees the prompt clearly partitioned. Output is stronger and cleaner.

Markdown: The Lighter Alternative Markdown is lighter than XML, using simple symbols: - # for top heading - ## for subheading - - for list - **bold** for emphasis - ``` for code blocks Same prompt in Markdown: # Role Professional Arabic copywriter.

# Context - Company: honey farm in Hadhramaut - Product: authentic Yemeni sidr honey - Audience: Gulf women 30-45 - Platform: Instagram

# Task Product description (100 words, 3 sentences).

# Style example < "Honey from the heart of the desert, chosen by el

# Constraints - No English words - Don't exceed 100 words - Exactly 3 sentences Which is better? As a rule: - XML: better for nested sections, when working with Claude, or for complex programmatic prompts. - Markdown: better for everyday prompts and easier to read.

Working with Multiple Documents in One Prompt Imagine you want the model to compare three employment contracts. How do you paste them all in one prompt without chaos?

Solution: use tags that contain the documents. >task< Compare the three contracts below and tell me which as a Yemeni employee, with reasons. >/task<

>contract id="1" company="Company X"< ]content of contract 1[ >/contract<

>contract id="2" company="Company Y"< ]content of contract 2[ >/contract<

>contract id="3" company="Company Z"< ]content of contract 3[ >/contract<

>comparison_criteria< - Base salary - Housing/insurance allowances - Working hours and vacation - Termination terms - Probation period >/comparison_criteria<

>output_format< Comparison table + recommendation in one paragraph. >/output_format< The model sees clearly: three distinct documents, to be compared on stated criteria.

The Art of Organizing Long Prompts Golden rule: Instructions at the start, data in the middle, reminder of the output at the end. Why? Because the model is influenced by "later context" more than earlier in many cases. If you put instructions only at the start, some may be forgotten with a long document. Repeating them at the end triggers recall.

Recommended structure: >instructions< ]Detailed instructions, 3-10 lines[ >/instructions<

>documents< ]Long document content[ >/documents< >reminder< Now re-read the instructions above and produce the in the requested format precisely. >/reminder< This technique noticeably raises output quality on long documents.

Track A Example — Summarizing a Research Paper >role< You are a university research-methods professor. >/role<

>task< Summarize the attached paper in 400 words, in acade >/task<

>format< The summary contains 4 paragraphs: 1. Goal and problem (100 words( 2. Methodology (100 words) 3. Main results (100 words) 4. Importance and application )100 words) >/format<

>paper< ]Paste the paper text here[ >/paper< >constraints< - Do not invent results not in the paper

- If the paper is in English, translate technical t - Use academic, not journalistic, language >/constraints<

>reminder< Re-read the attached paper, then give me the summar >/reminder<

Track B Example — Building a Sentiment Analysis API >system_role<

You are a sentiment analysis engine for Arabic text You always return valid JSON. >/system_role<

>task< Analyze the text and return JSON containing: - sentiment: "positive" | "negative" | "neutral" - confidence: a number between 0 and 1

- reasoning: brief explanation in Arabic )two lines >/task< >output_schema< }

"sentiment": "string )one of: positive, negative, "confidence": "number between 0 and 1", "reasoning": "string in Arabic, max 100 words" { >/output_schema<

>example_input< "Service was average, food very good, but the wait >/example_input<

>example_output< } "sentiment": "neutral", "confidence": 0.7,

ُ ّ االنتظار "reasoning": "َّقييم العام محايد الت.ّ يذم كن { >/example_output<

>input< ]the comment text here[ >/input< Hands-On Practice Rewrite a prompt you worked on in Chapter 3 using XML. Test both versions on the same model. Note the difference.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مبتدئ) :استخدِّم  Meta-promptingلت َحسين َمر بسيط" :اكتب لي إيميل اعتذار ".اطلب من النموذج ت َحسينه. الناتج :نسخة م َحسَّنة  +شرح .معيار النجاح :األَمر الجديد يَحوي  4من العناصر ستّة على األَق ّل. ال ّ تمرين ( ٢مبتدئ) :استخدِّم  Self-Consistencyلمسألة .اطلب من النموذج َح ّل مرات ( ،)Regenerateوقارن ا جابات. مسألة رياضية ّ 5 الناتج 5 :إجابات مع ت َحديد األَكثر ت َكراراً .معيار النجاح :ت َستوعب لماذا ا جماع يُأحسّن الموثوقية. ي .اخت َر قرارا ً تمرين ( ٣متو ّ سط)ِّ : ابن  Tree-of-Thoughtsالتّخاذ قرار شخص ّ (مثالً" :هل ُأسافر للدراسة في الخارج م َكمل في اليمن؟") .نَفّذ الخطوات الثالث َفرع ،ت َقييم ،اختيار). (ت ّ الناتج :ت َحليل بعدّة فروع وقرار َمدعوم .معيار النجاح :ت َستطيع شَرح لماذا اخترت ما اخترت.

حاك  ReActيَدوياً .اخت َر سؤاالً يَحتاج إلى بحث" :ما متوسّط سط)ِّ : تمرين ( ٤متو ّ راتب مهندس برمجيات في ا مارات في 2026؟" استخدِّم النموذج للتَّفكير ث ّم عط النموذج النتيجة و َكمل التَّفكير. ابحث في جوجل ،ث ّم َ ِّ الناتج :محاولة محاكاة  ReActمع شَرح ما الذي قام به النموذج وما قُأمت َنت به. معيار النجاح :ت َفهم لماذا  ReActيَتغلّب على ال َهلوسة. تمرين ( ٥تح ّدٍّ) :مزج ك ّل التقنياتُ .أخذ سؤال "كيف َحسّن دخلي خالل 12 شهراً؟" واستخدِّم  4تقنيات على األَق ّل في حلّه Meta-prompting :لت َحسين السؤال ToT ،الستكشاف خياراتِّ CoT ،لت َحليل ك ّل خيارSelf-Consistency ، للقرار النهائي. ي كامل مع ت َوثيق ال ِّت ّقنيات المستخدمة في ك ّل مرحلة .معيار الناتج :مستند ت َحليل ّ النجاح :المستند يَحوي على األَق ّل  4خيارات َمدروسة و قرارا ً نهائيّا ً مع ُأمبَ ّررات. تلميح :قد يَستغرق هذا التمرين ساعة كاملة .ال ت َستعجل — هذا ت َمرين على التَّفكير ّ المنظم ال على السرعة.

مفتاح الح ّل التمرين  :١األَمر الم َحسَّن النَّموذجي يَحوي - :دور (مثالً" :كاتب مهني")  -سياق (المكتب ،العميل ،الموقف)  -مه ّمة محدّدة (طول ،نوع)  -نَبرة (رسمية  /دافئة) - قيود (ال َعذار ،ال ت َبريرات طويلة)

التمرين  :٢في  5محاوالت ،ت َتوقّع  4و  5إجابات مت َطابقة للمسائل البسيطة. للمسائل المعقّدة قد ت َكون ( 0-2-3إجابتان شائعتان وواحدة شاذّة) .ا جابة الشائعة هي األَفضل. التمرين  ToT :٣جيد يَكشف خيارات لم ت َكن ت َفكر فيها .مثالً للسؤال عن السفر :قد حر بالتَّوازي" لم يَخطر لك. ت َكتشف خيار "دراسة عن بُأعد  +عمل ّ التمرين  :٤محاكاة  ReActت َتطلّب صبراً .النَّتيجة :ت َفهم لماذا األَدوات الحديثة (مثل  Claudeمع  )Web Searchقويّة جدّاً. ف نَموذجي: التمرين َ :٥ملَ ّ َمر محسَّن. المرحلة  :)Meta-prompting( 1أ

المرحلة  4 :)ToT( 2خيارات (َ ّ ،مهارة جديدة ،شراكة منتف ّ خيار)َ : تحليل تكاليف وفوائد. المرحلة  CoT( 3لكل

المرحلة َ :)Self-Consistency( 4 َّحليل ،اختيار تكرار الت القرار النهائي... :

تقييم ذاتي ☐ هل َستطيع شرح  Tree-of-Thoughtsبمثال من حياتي؟ ☐ هل َفهم لماذا  ReActيَتغلّب على ال َهلوسة في المعلومات الحديثة؟ ّ َستحق التَّكلفة ا ضافيّة؟ ☐ هل ُأدرك متى  Self-Consistencyت

☐ هل َستخدم  Meta-promptingبانتظام لت َحسين َوامري؟ ☐ هل َستطيع دَمج  3تقنيات في َم َه ّمة واحدة بدون ت َشويش؟

مشروع الفصل ابن ت َحليالً كامالً اخت َر قرارا ً مهنيّا ً مه ّما ً ت َواجهه َنت و شخص قريب منكِّ . باستخدام  .ToT + CoT + Self-Consistencyاحفظ التَّحليل في ست َستخدمه في .prompts/decision-framework.mdهذا قالب َ ك ّل قرار مه ّم من اآلن فصاعداً.

أَسئلة المراجعة .1ما الفرق الجوهري بين  Chain-of-Thoughtو Tree-of-Thoughts من حيث استكشاف الفضاء؟ مجرد "هندسة َوامر" إلى "هندسة َنظمة"؟ .2لماذا ت َعدّ  ReActتقنية ت َتعدّى ّ .3متى يَكون َ Meta-promptingكثر فائدة :في بداية َمشروع ،في منتصفه ،م في ك ّل مرحلة؟ ولماذا؟

الفصل السادس :األَوامر الهيكليّة —  XMLو Markdown ﴿ ِّإنَّا ُأك َّل ش َۡيءٍ َخلَ ۡق ٰنَهُأ ِّبقَدَ ٖر﴾

لماذا ال َهيكلة؟ علَّمتُأكَ ستّة عناصر لألَمر .لو كان َمرك من جملت َين و ثالث ،ال في الفصل الثالث َ صا ً عاديّا ً وانتهى األَمر .لكن حين يَكبر األَمر — حين يَحوي ت َحتاج هيكلة .ت َكتبه نَ ّ وثائق ملصقةَ ،مثلة متعدّدة ،ت َعليمات تفصيلية — يَبد النموذج في التَّخبّط .ينسى تعليماتك األولى ،يَخلط بين البيانات واألَوامر ،يُأعطيك ناتجا ً َمخلوطاً. الح ّل :هَيكلة األَمر بـ  XML tagsو  .Markdownهذه ليست ت َعقيدا ً تقنيّاً ،بل َخريطة تُأساعد النموذج على التَّمييز بين َجزاء األَمر .شَركة ُ ( Anthropicأمنتجة )Claudeتُأوصي رسميا ً بـ ّ XML مدرب على فهمه جيّداً. ألن نموذجها َّ ChatGPTو  Geminiيَفهمانه يضاً.

:XML tagsما هي؟ XML tagsهي َوسوم ت َفتح وتُأغلق ،ت َأخذ الشكل <>tagمحتوى<.>tag/ ف ّكر فيها كأَنّها أَلوان مختلفة على َجزاء َمرك .حين ت َقول للنموذج" :هذا هو السياق" ،فَكل ما هو بين < >contextو < >context/هو سياق. الوسوم الشائعة — >context< - :المعلومات الخلفيّة — >task< - ال ُأمه ّمة  — >example< -مثال  — >instructions< -التَّعليمات - صيغة المطلوبة  — >constraints< -القيود - < — >formatال ِّ ّ < — >inputالبيانات ال ُأمدخلة  — >output< -صيغة الناتج الوسوم .لكن استخدِّم َسماء واضحة وثابتة في ك ّل َنت ُأح ّر في اختيار َسماء َ َمشروعك.

مثال أَمر بسيط بدون هيكلة:

"أَنا مدير ت َسويق أَريد كتابة وصف للمنتج .المنتج :عسل سدر يَمني. الجمهور :نساء خليجيات في عمر  .45-30التَّنسيق 100 :كلمة 3 ،جمل

قويّة .مثال على األُأسلوب' :عسل من قلب الصحراء ،يَختاره الكبار .'...ال ت َستخدم كلمات إنجليزية .اكتب اآلن".

هذا َمر صحيح ،لكنّه يَختلط في عقل النموذج .الجمهور قد يُألتبس مع المنتج.

نفس األَمر َمهي َكالً بـ :XML َنت كاتب نصوص َ ّة محترف>role/<. ّة عربي تسويقي <>roleأ

<>context الشركةَ : مزرعة عسل في حضرموت. المنتج :عسل سدر َ َصلي. يمني أ

َهَ دف :نساء خليجيات ( 45-30سنة) َ ّمن ب يهتم ُست الجمهور الم ّة :إنستغرام. المنص <>context/

<>task ُمل قوّ ية. ً للمنتج من  100كلمة ،في  3ج اكتب وصفا <>task/

<>example يختاره الكبار قبل الصغارَ ، "عسل من قلب الصحراءَ ، يستح <>example/

<>constraints ال َتستخدم أيّ كلمة إنجليزية ال َتتجاوز  100كلمة اكتب  3جمل بالضبط َّة ّب المبالغات الفج تجن <>constraints/ النموذج يَرى األَمر ُأمقسَّما ً إلى َقسام واضحة .الناتج َقوى و َنظف.

خف :Markdownالبديل األ َ ّ خف من  ،XMLت َستخدِّم رموزا ً بسيطة # - :للعنوان Markdownصيغة َ ّ الرئيسي  ## -للعنوان الفرعي  - -للقائمة َ - ص العَريض ``` - **نصّ** للنَّ ّ للكود نفس األَمر بـ :Markdown

#الدور كاتب نصوص َ ّة محترف. ّة عربي تسويقي #السياق الشركةَ :مزرعة عسل في حضرموت المنتج :عسل سدر ََصلي يمني أ الجمهور :نساء خليجيات 45-30ّة :إنستغرام المنصّة ُهم #الم َل). ُم وصف المنتج ( 100كلمة 3 ،ج #مثال على األُسلوب

> "عسل من قلب الصحراءَ ، يختاره الكبار قبل الصغار"...

#القيود ال كلمات إنجليزية ال َتجاوز  100كلمة َل بالضبط ُم 3 -ج

َيّهما َفضل؟ كقاعدة عا ّمةَ :XML - :فضل عند ت َداخل األَقسامَ ،و عند عمل بـ َ ،Claudeو عند كَتابة َوامر برمجية معقَّدةَ :Markdown - .فضل لألَوامر العادية اليومية ،و سهل للقراءة.

العمل بمستندات متعدّدة في أَمر واحد ت َخيّل نّك تُأريد من النموذج ن يُأقارن بين ثالثة عقود عمل .كيف تُألصقها كلّها في َمر واحد دون فوضى؟ الح ّل :استخدِّم َوسوم ت َحتوي على المستندات. <>task

َّ َفضل ل يها أ َخبرني أ قارن بين العقود الثالثة التالية ،وأ ّف َ يمني ،مع شَرح األَسباب. كموظ <>task/

<"=contract id="1" companyشركة >"X ّل] [محتوى العقد األَو <>contract/

<"=contract id="2" companyشركة >"Y [محتوى العقد الثاني] <>contract/

<"=contract id="3" companyشركة >"Z [محتوى العقد الثالث] <>contract/

<>comparison_criteria الراتب األساسي َبدالت السكن والت مين ساعات العمل وإجازات شَروط إنهاء العقد فترة االختبار<>comparison_criteria/

<>output_format جدول مقارنة  +توصية في فقرة واحدة. <>output_format/ النموذج يَفهم بوضوح :هذه ثالث وثائق مت َميّزة ،يَجب مقارنتها بمعايير محدّدة.

فَ ّن تَنظيم األَوامر الطويلة قاعدة ذَهبيّة :التَّعليمات في البداية ،البيانات في الوسط ،تذكير بالناتج في النهاية. لماذا؟ ّ ألن النموذج يَتأَثّر بـ "السياق ال ُأمتأ َ ِّ ّخر" كثر من المتقدّم في كثير من الحاالت .إن َوضعت تعليماتك في البداية فقط ،قد يُأنسى بعضها مع وثيقة طويلة. ت َكرارها في النهاية يُأ َحفّز التَّذ ّكر. َهيكل ُموصى به: <>instructions [َ تعليمات تفصيلية 10-3 ،سطور] <>instructions/

<>documents [محتوى المستندات الطويلة] <>documents/ <>reminder َّ دم الناتج َّعليمات في األعلى ،وق َعد قراءة الت اآلن ،أ ّة. بالصيغة المطلوبة بدق <>reminder/

هذه ال ِّت ّقنية ت َرفع جودة الناتج بشكل ملموس مع المستندات الطويلة.

مثال َمهيكَل للمسار "أ" — تَلخيص بحث جامعي <>role ُستاذ منهجية بحث جامعي. َنت أ أ <>role/

<>task ُرفقة في  400كلمة ،باللغة العر ّة الم لخّص الورقة العلمي <>task/

<>format الملخّص َ يحوي  4فقرات: .1الهدف والمشكلة ( 100كلمة) ّة ( 100كلمة) .2المنهجي َّتائج الرئيسية ( 100كلمة) .3الن .4األَهمية والتطبيق ( 100كلمة) <>format/

<>paper [الصق نصّ الورقة هنا] <>paper/ <>constraints تخترع َ ال َنتائج غير مذكورة في الورقة إن كانت الورقة باإلنجليزيةَ ،ُصطلحات الفنية ترجم الم ّة ّة ال صحفي َكاديمي استخدم لغة أ<>constraints/

<>reminder َعطني الملخّص بالصيغة ا ُرفقة ،ثم أ َعد قراءة الورقة الم أ <>reminder/

مثال َمهيكَل للمسار "ب" — بناء  APIلتَحليل المشاعر <>system_role ّك َ ّة. تحليل مشاعر للنصوص العربي َنت محر أ ُ ً. ً دائما ترجع  JSONصحيحا <>system_role/

>task< َّ َ JSON َرجع :يحوي وأ،لل النصّ التالي ح "sentiment: "positive" | "negative" | "neutral 1  و0  عدد بين:confidence )َين شرح موجز بالعربية (سطر:reasoning >task/<

>output_schema< { ": "string )one of: positive, negative, neutral(" ,"confidence": "number between 0 and 1" "reasoning": "string in Arabic, max 100 words" } >output_schema/<

>example_input< ّّد ج ّ االنتظار طو لكن،ً دا الطعام جي،"الخدمة كانت متوسّطة >example_input/<

>example_output< { ","sentiment": "neutral ",confidence": 0.7

"" :"reasoningالنصّ َ َوازنة. يحوي إيجابيات وسلبيات مت } <>example_output/

<>input َ َّعليق هنا] [نصّ الت <>input/ تطبيق عملي ع َملت عليه في

</div>

---

[← Ch 4](chapter-04.md) · [Home](README.md) · [Ch 6 →](chapter-06.md)
{% endraw %}
