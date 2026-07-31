# الفصل السادس · Chapter 6

{% raw %}

**الأوامر الهيكليّة — XML و Markdown**  
*Structured Prompts — XML and Markdown*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner): convert a plain-text prompt into a Markdown one. Pick an old prompt of yours. Convert it. Test both.

Output: two versions + notes. Success criterion: you grasp why Markdown improves readability. Exercise 2 (Beginner(: build a structured XML prompt from scratch. Pick a task (e.g., summarizing a YouTube video transcript). Use at least 4 XML tags. Output: a structured prompt + the model's output. Success criterion: the output is cleaner than without structure. Exercise 3 )Intermediate): compare 3 documents in one prompt. Pick 3 Upwork job ads. Build a prompt containing the three documents in separate XML tags, and ask the model to compare them. Output: a 3-document prompt + a comparison table from the model. Success criterion: the model doesn't conflate the documents. Exercise 4 (Intermediate(: build a prompt that requests JSON as output. Pick an analytical task (classification, extraction). Define a schema in XML. Test on 3 inputs.

Output: 3 valid JSON outputs. Success criterion: you can read them programmatically without errors. Exercise 5 )Challenge): build a multi-stage analytical prompt. Scenario: analyzing a 2,000-word legal document. The prompt contains: - A full document - Instructions in 4 separate tags An example of the desired output - A reminder at the end Test on a real document (e.g., an employment contract, software license, or website terms). Output: a long prompt + a complete document analysis. Success criterion: the analysis yields a risk table + recommendations + a usable summary. Hint: you may need a 1,000-word prompt itself. That's normal for production tasks.

Solution Key Exercise 1: Markdown noticeably improves readability but doesn't dramatically improve output quality (5–10%) for short prompts. Real benefit shows in longer prompts.

Exercise 2: XML improves output quality by 15–30% on medium prompts, especially with Claude. The model understands section boundaries better. Exercise 3: in a 3-document prompt without structure, the model sometimes conflates (cites strengths of doc 1 against doc 2(. With XML, conflation is rare. Exercise 4: the model produces valid JSON 95%+ of the time when you specify a schema clearly. Failures usually come from invalid values )e.g., confidence > 1) or missing fields. Track B: add validation in code. Exercise 5: a sample prompt exceeds 1,500 words. Expected output: bulleted analysis with line-number references in the document. You can hand this output to a lawyer for completing the assessment.

Self-Assessment ☐ Do I distinguish when to use XML vs. Markdown? ☐ Can I write a 3-document prompt without the model getting

confused? ☐ Do I understand why a final reminder helps with long documents? ☐ Can I request output as JSON with a defined schema? ☐ Have I started writing reusable structured prompt templates?

Chapter Capstone Build a document analysis template structured with XML, accepting: document type (contract, report, email), full text, and output language. The template produces: summary + key points + recommendations. Test on 3 different documents. Save it as prompts/document-analyzer.md. This is one of the most valuable prompts you'll own in your career.

Review Questions 1. Why does Anthropic recommend XML over Markdown for complex prompts? 2. What is the practical benefit of repeating instructions at the end of the prompt after long documents?

3. When is requesting JSON output more important than requesting plain text?

Chapter 7: Managing Long Context and Large Documents ﴿ص ۡي ٰنَهُأ ِّك ٰت َبٗ ا َ ﴾و ُأك َّل ش َۡيءٍ َ ۡح َ "And everything We have enumerated in writing."

The Scale Challenge In Chapter 2 we noted that 2026 context windows reached 200K (Claude(, 1M (Gemini), and 128K (ChatGPT). Astonishing numbers. 200K Tokens is roughly a medium-sized book )250–300 pages). The question: does the model actually understand all of this with the same quality? The honest answer: not always. There's a known phenomenon called "Lost in the Middle." Research shows: the model recalls beginnings and endings precisely, but sometimes forgets or neglects the middle. So feeding 100 pages doesn't yield 100 pages of comprehension.

This chapter: how to handle large documents intelligently.

What Do "Big Windows" Really Mean? Imagine reading a 300-page book, then someone asks: "What was on page 152?" You may or may not recall. The model is similar. When text is in its immediate cognitive grasp (first 20– 30 pages, last 20–30 pages(, it answers precisely. The middle is less reliable. Research evidence: - "Lost in the Middle" )Liu et al., 2023): retrieval accuracy from the middle is 20–30% lower than from start/end. - "Needle in a Haystack" tests: models often miss small details inside long text. Practical takeaway: don't rely on a model to read 100 pages in one shot. Chunk. Organize. Direct.

Strategies for Chunking Large Documents Chunking means splitting the document into small pieces (5–20 pages each), working on each separately, and finally combining results. Common methods: 1. By headings: split by section headings. Each section = a chunk. 2. By word count: every 1,000–2,000 words = a chunk. Useful for long text without clear headings. 3. By topic: use the model itself to break the document into topics, then work on each topic. 4. Overlapping chunks: each chunk contains 10% of the previous chunk's end and 10% of the next chunk's start. Helps preserve context.

Concrete example: you have a 50-page research paper. Steps: 1. Chunk into 5 parts (10 pages each(. 2. Summarize each chunk )3 paragraphs). 3. Collect the five summaries. 4. Send the model: "Build a coherent final summary from these five summaries." Result: a more accurate summary than throwing 50 pages in one shot.

Map-Reduce Pattern for Big Documents The idea is from programming, perfectly applicable here: 
- Map: work on each chunk in isolation and produce a partial result. 
- Reduce: combine all partial results into a final result. Example: extract "all legal risks" from a 100-page contract.

Map: - Chunk 1 (pages 1-20(: "Extract all legal risks in this section." - Chunk 2 )pages 21-40): same prompt. - ... five times. Reduce: - "These are the five risk lists. Combine them, deduplicate, and rank by severity." Result: a comprehensive list that misses no risk.

When to Use the Big Window Without Chunking Not every task needs chunking. If you use Claude with 200K or Gemini with 1M, you can paste the document whole when: 
- Searching for a specific fact: "Find any mention of the deadline in this contract." (The model is good at search.) 
- Entity extraction: "Extract all person and company names in this report."

- Answering a question that depends on a single passage: "What is the most beautiful simile in this short story?" In these cases, the big window works well.

When the Big Window Loses In tasks demanding deep understanding of the whole document: 
- "What is the unifying philosophical theme of this book?" 
- "How does the protagonist evolve across chapters?" 
- "Is there an internal contradiction in the author's arguments?" In these cases, the model loses precision in the middle. The fix: chunking + combining.

RAG: A Quick Look (Deep Dive in Week 3) RAG means Retrieval-Augmented Generation. The idea: instead of pasting an entire document, you build a system that retrieves only the relevant parts of your question and passes them to the model. Example: instead of pasting 1,000 pages of Yemeni labor law, you build RAG. When the user asks "What's the penalty for tardiness?" the system retrieves articles 12 and 13 only, and passes them to the model. The model answers from a small, precise context. When to use RAG? - Knowledge base is very large (thousands of documents(. - Many varied questions. - Need high precision and verifiable sources. When to stick with the big window? - Single document )max 200 pages). - Used once or twice. - No need for a permanent system.

We'll build complete RAG in Week 3. For now, just understand the difference.

Track A Example — Summarizing a Research Paper Scenario: you have a 30-page scholarly paper to summarize in 500 words as part of a thesis. The right method: 1. Chunk the paper into 5 sections (intro, background, methodology, results, conclusion). 2. For each section, prompt:

I'm a graduate research student. This is the ]metho Summarize it in an 80-word paragraph in academic Ar Don't invent, don't omit important details. 1. Collect the five paragraphs. 2. Final prompt:

These are five-paragraph summaries of an entire pap coherent 500-word summary. Ensure logical flow betw Result: a precise, deep summary.

Track B Example — Codebase Analysis Scenario: you have a Python project with 50 files. You want to understand its structure. The right method: 1. Build the file tree: tree -L 3 . Copy and paste it into the model. 2. To the model: "This is the project tree. Which 5 files should I read first to understand the architecture?" 3. Paste those 5 files (if they fit the window). 4. Ask: "Describe the project's architecture in 200 words, based on these five files." 5. Continue with sub-files as needed.

This is more efficient than pasting 50 files at once.

Hands-On Practice: Map-Reduce on a Long Story Pick a 5,000–10,000-word short story (you can copy from a free site). Chunk into 4–5 parts. Summarize each separately. Then combine into a final summary. Compare with pasting the whole story in one prompt. The difference will show you the power of Map-Reduce.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 صا ً إلى َمر بـ  .Markdownاخت َر َمرا ً تمرين ( ١مبتدئ)َ :ح ّول َمرا ً مكتوبا ً نَ ّ قَدِّيما ً عندكَ .ح ّوله .اخت َبر النسخت َين.

الناتج :نسختان  +مالحظات .معيار النجاح :ت َستوعب لماذا الـ  Markdownيَجعل قراءة األَمر َسهل. صفر .اخت َر مه ّمة (مثالً: ابن َمرا ً َمهي َكالً بـ  XMLمن ال ِّ ّ تمرين ( ٢مبتدئ)ِّ : صه) .استخدِّم على األَق ّل َ 4وسوم .XML ت َلخيص فيديو يوتيوب من خالل ن ّ الناتجَ :مر َمهيكَل  +ناتج النموذج .معيار النجاح :الناتج َنظف من َمر بدون هيكلة. سط) :قارن بين  3وثائق في َمر واحد .اخت َر  3إعالنات وظائف من تمرين ( ٣متو ّ ابن َمرا ً يَحوي الوثائق الثالث في َوسوم  XMLمنفصلة ،ويَطلب من ِّ .Upwork النموذج ُأمقارنتها. الناتجَ :مر بثالث وثائق  +جدول مقارنة من النموذج .معيار النجاح :النموذج ال يَخلط بين الوثائق. ابن َمرا ً يَطلب  JSONكناتج .اخت َر َم َه َّمة ت َحليلية (ت َصنيف، تمرين ( ٤متو ّ سط)ِّ : استخراج بيانات)َ .حدّد  schemaللناتج بـ  .XMLاخت َبر على ُ 3أمدخالت. الناتج 3 :ناتج  JSONصحيح .معيار النجاح :ت َستطيع برمجيا ً قراءة الناتج بدون َخطاء.

ابن َمرا ً ت َحليليّا ً ُأمتعدّد المراحل .السيناريو :ت َحليل وثيقة قانونيّة تمرين ( ٥تح ّدٍّ)ِّ : بطول  2000كلمة .األَمر يَحوي - :وثيقة كاملة  -تعليمات في َ 4وسوم منفصلة - مثال على الناتج المطلوب  -تذكير في النهاية اخت َبره على وثيقة حقيقية (مثالً عقد عمل ،و ترخيص برمجة ،و ُأ شروط استخدام موقع). الناتجَ :مر طويل  +ت َحليل وثيقة كاملة .معيار النجاح :التَّحليل يَنتج جدول َمخاطر +توصيات  +مل ّخص يَنفع التّخاذ قرار. تلميح :قد ت َحتاج إلى َمر بطول  1000كلمة لألَمر نفسه .هذا طبيعي لل َمها ّم ا نتاجيّة.

مفتاح الح ّل التمرين  :١الـ  Markdownيُأ َحسّن قابليّة القراءة بشكل ملحوظ ،لكن ال يُأ َحسّن جودة الناتج كثيرا ً ( )٪10-5لألَوامر القصيرة .الفائدة الحقيقيّة ت َظهر في األَوامر الطويلة. التمرين  :٢الـ  XMLيُأحسّن جودة الناتج بـ  ٪30-15في األَوامر متوسّطة الطول، صة مع  .Claudeالنموذج يَفهم الفروق بين األَقسام بشكل َوضح. خا ّ

التمرين  :٣في َمر بثالث وثائق ،النموذج بدون هيكلة يَخلط َحيانا ً (يَقول َمزايا الوثيقة  1على حساب الوثيقة  .)2مع  ،XMLااللتباس نادر. التمرين  :٤النَّموذج يَنتج  JSONصحيحا ً بنسبة  +٪95حين تُأحدّد schema بوضوح .الفشل يَأتي عادة ً من قِّيَم خاطئة (مثالً  )confidence > 1و حقول ضف  validationفي الكود. مفقودة .للمسار "ب"ِّ َ : التمرين  :٥األَمر النَّموذجي يَتجاوز  1500كلمة .الناتج المت َوقَّع :ت َحليل بنُأقاط ُأم َرتَّبة لمحام ليُأ َك ّمل +إشارات إلى َرقام السطور في الوثيقة .ت َستطيع إعطاء هذا الناتج ٍ التَّقييم.

تقييم ذاتي ☐ هل ُأفَ ّرق بين متى َستخدم  XMLومتى Markdown؟ ☐ هل َستطيع كتابة َمر بثالث مستندات دون ن يَختلط النموذج؟ ☐ هل َفهم لماذا التَّذكير في نهاية األَمر مفيد للوثائق الطويلة؟ ☐ هل َستطيع طلب ناتج بصيغة  JSONبـ  schemaمحدّدة؟ ☐ هل بَد ت في كَتابة قوالب َوامر َمهيكَلة قابلة عادة االستخدام؟

مشروع الفصل ابن قالب تَحليل وثائق َمهيكَل بـ  ،XMLيَستقبل :نَوع الوثيقة (عقد ،تقرير ،إيميل)، ِّ النص الكامل ،ولغة ال ُأمخرج .القالب يُأنتج :مل ّخص ِّ +نقاط مه ّمة  +ت َوصيات. ّ اخت َبره على  3وثائق مختلفة .احفظه في -prompts/document .analyzer.mdهذا َحد َه ّم األَوامر التي ست َملكها في حياتك المهنيّة.

أَسئلة المراجعة .1لماذا تُأوصي شركة  Anthropicبـ  XMLبدالً من  Markdownفي األَوامر المعقّدة؟ .2ما الفائدة العمليّة من ت َكرار التَّعليمات في نهاية األَمر بعد المستندات الطويلة؟ ي؟ .3متى يَكون طلب ناتج َ JSONه ّم من طلب ناتج ن ّ ي عاد ّ ص ّ

الفصل السابع :إدارة السياق الطويل والمستندات الكبيرة ص ۡي ٰنَهُأ ِّك ٰت َبٗ ا﴾ ﴿و ُأك َّل ش َۡيءٍ َ ۡح َ َ

تَحدّي األَحجام الكبيرة في الفصل الثاني تَعَلّمنا ّن نَوافذ السياق َوصلت في  2026إلى (200K )Claude و ( 1M )Geminiو ( .128K )ChatGPTهذه َرقام مذهلة200K Token . تُأساوي تقريبا ً كتابا ً متوسّطا ً ( 300-250صفحة). السؤال :هل النموذج فعالً يَفهم كل هذا ال َك ّم بنفس الجودة؟ ا جابة الصادقة :ال، ليس دائما ً .هناك ظاهرة معروفة اسمها "الضائع في الوسط" (Lost in the النص ونهايته بدقّة عالية ،ويَنسى و .)Middleت َقول البحوث :النموذج يَت َذ ّكر بداية ّ يُأهمل الوسط حياناً .لذلك إدخال  100صفحة ال يَعني الحصول على  100صفحة من الفهم. في هذا الفصل :كيف نَتعامل مع المستندات الكبيرة بذكاء.

ماذا تعني "نَوافذ كبيرة" فعالً؟ سأَلَك َحدهم" :ما المعلومة التي َوردت في ت َخيّل نّك ت َقر كتابا ً من  300صفحة ،ثم َ النص ضمن الصفحة 152؟" قد ت َتذ ّكر ،وقد ال ت َتذ ّكر .النموذج كذلك .حين يَكون ّ آخر  30-20صفحة) ،يُأجيب بدقّة. قُأدرته العقلية المباشرة ( َول  30-20صفحةِّ ، سط الكتاب َق ّل موثوقية. َو َ أَدلّة من البحوث - :ورقة "( :Lost in the Middle" )Liu et al., 2023دقّة استرجاع المعلومة من الوسط قل بـ  ٪30-20مقارنة بالبداية - .اختبار "Needle قش) :النماذج ت َنسى عادة ً ت َفاصيل صغيرة َوسط ( "in a Haystackإبرة في كومة ّ َص طويل. ن ّ سِم. خالصة عمليّة :ال ت َعتمد على نموذج لقراءة  100صفحة في رصاصة واحدة .قَ ّ نَ ِ ّ ظمَ .و ِ ّجه.

استراتيجيّات تَقطيع المستندات الكبيرة ()Chunking التَّقطيع هو ت َقسيم الوثيقة إلى َجزاء صغيرة ( 20-5صفحة) ،ثم العمل على ك ّل جزء بشكل منفصل ،و خيرا ً جمع النَّتائج.

ال ُ ط ُرق الشائعة: .1التَّقطيع بالعناوين :قَسّم الوثيقة بحسب العناوين الرئيسية .ك ّل قسم = جزء. .2التَّقطيع بعدد الكلمات :ك ّل  2000-1000كلمة = جزء .مفيد للنُّصوص َّ الطويلة بال عناوين واضحة. .3التَّقطيع بالموضوع :استخدِّم النموذج نفسه ليُأقَ ّ طع الوثيقة إلى َمواضيع ،ثم اعمل على كل موضوع. .4التَّقطيع المتداخل :كل جزء يَحوي  ٪10من نهاية الجزء السابق و ٪10 من بداية الجزء التالي .يُأساعد على االحتفاظ بالسياق. مثال عملي :لديك بَحث جامعي من  50صفحة .الخطوات .1 :قَ ّ طعه إلى َ 5جزاء ( 10صفحات لكل جزء) .2 .ل ّخص ك ّل جزء على ِّحدَة ( 3فقرات) .3 .اج َمع "ابن مل ّخصا ً نهائيّا ً مت َماسكا ً المل ّخصات الخمسةَ .4 .ط ِّلق النموذج على المجموع: ِّ من هذه المل ّخصات الخمسة". النَّتيجة :مل ّخص َ ّ دق م ّما لو َر َميت  50صفحة دفعة واحدة.

نَ َمط  Map-Reduceللمستندات الكبيرة ال ِّفكرة من عالَم البرمجة ،ت َنطبق هنا تماماً: 
- ( Mapالخريطة) :اع َمل على ك ّل جزء بمعزل عن غيره و َنتج نتيجة جزئية. 
- ( Reduceالجمع) :اج َمع ك ّل النَّتائج الجزئية في نتيجة نهائية. مثال :ت َريد استخراج "ك ّل المخاطر القانونيّة" من عقد طويل ( 100صفحة). - :Mapجزء ( 1الصفحات " :)20-1استخرج ك ّل المخاطر القانونيّة في هذا مرات. الجزء - ".جزء ( 2الصفحات  :)40-21نفس األَمر ... - .وهكذا ّ 5 صنّفها حسب " - :Reduceهذه قوائم المخاطر الخمس .اجمعهاَ ،زل َّ المكرر ،و َ الخطورة". ي مخاطرة. النَّتيجة :قائمة شاملة ال ت َفقد َ ّ

أَين نَستخدم النَّافذة الكبيرة بدون تَقطيع؟ ليست ك ّل المها ّم ت َتطلّب ت َقطيعاً .إذا كنت ت َستخدم  Claudeبنافذة  200Kو Geminiبـ  ،1Mيُأمكنك إلصاق المستند كامالً في حاالت: ي ذِّكر للموعد النهائي في هذا 
- بَحث عن َمعلومة محدّدة" :ابحث عن ّ العقد( ".النموذج يَجيد البحث). 
- استخراج كيانات (" :)entitiesاستخرج ك ّل َسماء األَشخاص والشركات في هذا التَّقرير". صة 
- إجابة سؤال يَعتمد على فقرة واحدة" :ما َجمل ت َشبيه في هذه الق ّ القصيرة؟" في هذه الحاالت ،النَّافذة الكبيرة ت َعمل جيّداً.

َمتى تَخسر النَّافذة الكبيرة؟ في المها ّم التي ت َتطلّب فهما ً عميقا ً للوثيقة ك ِلّها: ي الجامع لهذا الكتاب؟" 
- "ما الموضوع الفلسف ّ َتطور الشخصيّة الرئيسية عبر الفصول؟" 
- "كيف ت ّ المؤلّف؟" ي في ُأحجج ِّ 
- "هل هناك ت َناقض داخل ّ

في هذه الحاالت ،النَّموذج يَفقد الدقّة في الوسط .الح ّل :التَّقطيع  +الجمع.

سنتع ّمق في األُسبوع الثالث) :RAGنَظرة سريعة ( َ RAGتعني ( Retrieval-Augmented Generationالتَّوليد ال ُأم َّ عزز باالسترجاع) .ال ِّفكرة :بدالً من إلصاق وثيقة كاملة ،ت َبني نظاما ً يَست َرجع فقط صلة بسؤالك ،ثم يُأ َم ّررها للنموذج. األَجزاء ذات ال ِّ ّ مثال :بدالً من إلصاق  1000صفحة من قانون العمل اليمني ،ت َبني  .RAGحين يَسأل المستخدم "ما عقوبة التَّأ ّخر؟" ،النظام يَست َرجع المادّة  12و  13فقط، ويُأ َم ّررها للنموذج .النموذج يُأجيب من سياق صغير دقيق. متى نَستخدم RAG؟  -قاعدة المعرفة كبيرة جدّا ً (آالف الوثائق) - .األَسئلة كثيرة ومت َّنوعة - .نُأريد دقّة عالية ومصادر قابلة للتَّحقّق. متى نَكتفي بالنَّافذة الكبيرة؟  -وثيقة واحدة ( 200صفحة كحدّ قصى) - .استخدام مرت َين - .ال نَحتاج إلى نظام دائم. مرة و ّ ّ سنبني  RAGكامالً في األُأسبوع الثالث .اآلن فقط افهم الفرق. َ

مثال للمسار "أ" — تَلخيص بَحث جامعي سيناريو :لديك ورقة علميّة من  30صفحة ،عليك ت َلخيصها في  500كلمة كَجزء َخرج. من بَحث ت ّ الطريقة الصحيحة: .1قَ ّ طع الورقة إلى َ 5قسام (مقدّمة ،خلفية ،منهجيّة ،نتائج ،خاتمة). .2لك ّل قسمَ ،مر:

َنا طالب َ ّ بحث جامعي .هذه قسم [المنهجية] من ورقة بحثي أ لخّصه في فقرة من  80كلمة بالعربية األَكاديمية. تتجاهل َ تخترع ،ال َ ال َ ّة. تفاصيل مهم .1اجمع الفقرات الخمس. َ .2مر َخير:

ّة كاملة .اجمعها في م هذه ملخّصات خمس فقرات لورقة علمي ّد من َ َماسك من  500كلمةَ . ّق المنطقي بين األَقسام تدف ت ك مت النَّتيجة :مل ّخص دقيق وعميق.

مثال للمسار "ب" — تَحليل قاعدة كود سيناريو :لديك مشروع  Pythonبـ  50ملفّاً .تُأريد فهم بنيته. الطريقة الصحيحة: ابن شجرة الملفات . tree -L 3 :انسخها و َلصقها في النموذج. ِّ .1 ي  5ملفّات ت َحتاج إلى قراءتها ّوالً لفهم .2للنموذج" :هذه شجرة المشروعّ َ . البنية؟" َ .3لصق الـ  5ملفّات (إن كانت ضمن النَّافذة). .4اطلب" :صف لي معماريّة المشروع في  200كلمة ،استنادا ً إلى هذه الملفّات الخمسة". َ .5كمل بالملفّات الفرعية حسب الحاجة. هذا َكفأ من إلصاق  50ملفّا ً دفعة واحدة.

صة طويلة تطبيق عملي Map-Reduce :لتَلخيص ق ّ صة قصيرة من  10,000-5,000كلمة (يمكن نَسخها من َموقع َم ّجاني). اخت َر ق ّ قَ ّ طعها إلى َ 5-4جزاء .ل ّخص ك ّل جزء على ِّحدَة .ثم اجمع المل ّخصات في مل ّخص

قوة نهائي .قارن النَّتيجة بمحاولة إلصاق الق ّ سيُأريك ّ صة كاملة في َمر واحد .الفرق َ .Map-Reduce

</div>

---

[← Ch 5](chapter-05.md) · [Home](README.md) · [Ch 7 →](chapter-07.md)
{% endraw %}
