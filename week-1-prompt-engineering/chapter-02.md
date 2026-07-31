# الفصل الثاني · Chapter 2

{% raw %}

**كيف يفكّر النموذج اللغويّ الكبير**  
*How an LLM Thinks*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner(: count Tokens in five Arabic sentences and five English sentences using a free Tokenizer (e.g., platform.openai.com/tokenizer). Record the difference. Output: a comparison table. Success criterion: you grasp why Arabic consumes roughly twice as many Tokens. Exercise 2 (Beginner): send the same prompt (e.g., "Write me a line of poetry about the sea") to Claude, ChatGPT, and Gemini. Compare answers. Output: three answers with notes on style. Success criterion: you can identify stylistic differences between the three. Exercise 3 (Intermediate): test hallucination. Ask ChatGPT )or another model): "Give me five scholarly books on volcanoes in Yemen, with author and year." Verify each

reference on Google. Record which are real and which are invented. Output: a five-line report. Success criterion: you find at least one fabricated reference. Exercise 4 (Intermediate(: build a "context file" for a project. Pick a project you intend to work on )a small web app, a book translation). Write a context.md containing: goal, audience, language, style, constraints. This file will be pasted at the start of every new conversation about the project. Output: a context.md file. Success criterion: when you use it in a fresh session, the model understands the project quickly without long explanation. Exercise 5 (Challenge(: run a "Temperature" experiment. If you have API access (Claude or OpenAI), send the same prompt at three temperatures )0, 0.7, 1.5). If not, use the chat interface's "Regenerate" five times and compare answers.

Output: 3–5 answers with an analysis of variation. Success criterion: you understand when randomness helps and when it hurts.

Solution Key Exercise 1: Arabic consumes about 1.5–2× Tokens compared to English. Reason: tokenizers were originally designed for English, and break Arabic words into smaller fragments. Exercise 2: typically you'll find: - ChatGPT: leans toward classical style. - Claude: may flag if a topic has multiple interpretations. - Gemini: may add an image or link. Exercise 3: in our tests, models invent references for local Yemeni topics 60–80% of the time. Don't use the model to extract scholarly references directly. Use it only to point you to research tools. Exercise 4: a good context file is 5–10 lines, not a novel. Example:

Project: web app for scheduling appointments at Yem Audience: small clinics (>5 staff) in Sanaa and Tai Language: Arabic UI, English code.

Style: simple, fast loading, works on old Android p Constraints: limited budget, must work on intermitt Exercise

5:

temperature gives near-fixed answers.

Temperature 1.5 gives surprising but sometimes inaccurate ones. Creativity needs higher temperature; accuracy needs lower.

Self-Assessment ☐ Do I understand why an Arabic sentence consumes more Tokens than English? ☐ Can I explain to a friend what a "context window" is without technical jargon? ☐ Do I know how to avoid hallucination on tasks that need precision? ☐ Do I grasp the practical differences among Claude, ChatGPT, and Gemini?

☐ Do I accept that the same prompt can yield different answers, and that this is normal?

Chapter Capstone Build a personal reference file model-comparison.md containing three tables: 1. Token comparison for 10 sentences (5 Arabic + 5 English). 2. Comparison of the three models' answers on 5 different tasks. 3. A list of 5 question types where the model hallucinates, with your strategy for each. You'll come back to this file in coming weeks to choose the right model for each task.

Review Questions 1. Why does "limited memory" work as a metaphor for the model's behavior?

2. What is the relationship between Tokens, the context window, and the cost of using an API? 3. Name three practical ways to reduce hallucination in model outputs.

Chapter 3: The Six Elements of an Effective Prompt ٓ ٗ ُٔع ۡنهُأ َم ۡسـ ﴿وال ﴾و َال ت َۡق ُأ َ َص َر َو ۡٱلفُأ َؤادَ ُأك ُّل ُأو ٰلَئِّكَ َكان َ َس لَكَ ِّب ِّهۦ ِّع ۡل ۚ ٌم ِّإ َّن ٱلس َّۡم َع َو ۡٱلب َ ف َما لَ ۡي َ "And do not pursue that of which you have no knowledge. Indeed, the hearing, the sight, and the heart — about all those, one will be questioned."

Why "Six Elements"? Many books offer a "framework" for prompts, each author with their own acronym: CRAFT, RACE, STAR, and others. The framework I will present is grounded in what Anthropic (the maker of Claude) recommends in its official documentation, lightly adjusted for an Arabic-writing audience. Six elements that, when present in your prompt, almost guarantee highquality output.

Memorize these six elements as you would the pillars of prayer: 1. Context 2. Role 3. Task 4. Format 5. Examples 6. Constraints

Element 1: Context Context is the information the model needs to know before it begins. Why are you asking? Who is the audience? What happened before this moment? Prompt without context: "Write me an email." The model doesn't know to whom, why, or in what language. It will produce a generic email. Prompt with context: "I'm a marketing manager at a Sanaa startup. A client requested a meeting and I missed his message

three days ago because of an internet outage. I want to send him an apology email plus a new meeting suggestion, in English, in a professional but warm tone." Now the model knows: your identity, the historical context, the language, the tone. The reply will be useful. Practical rule: snippets are good, paragraphs are not. Two or three lines. Don't drown the model in history and irrelevant details. State only what serves the task.

Element 2: Role The model takes on the color of the role you give it. When you say "You are a language teacher," it writes like a language teacher. When you say "You are a software engineer," it writes like one. This is not theater; it's a deep directive shaping vocabulary, ordering, and examples. Prompt without role: "Explain to me what a database is." You'll get a mediocre explanation.

Prompt with role: "You are a computer-science professor explaining to first-year students. Explain to me what a database is in 200 words, with an example from everyday life." You'll get a simplified explanation, in a student's language, with an example (e.g., "the school library is like a database"). Strong role examples: - "You are a lawyer specializing in employment contracts in the Gulf states." - "You are a content writer for a digital marketing firm; your tone is friendly and pragmatic." - "You are a Python programmer with 10 years of experience; you write clean, concise code." - "You are a family doctor; you answer in simple language that doesn't frighten the patient."

Element 3: Task The task is what you actually want. It must be actionable (start with a verb: write, analyze, summarize, translate, explain), specific, and measurable. Weak task: "Help me with my research."

Clear task: "Write me a 300-word introduction for a university research paper on the impact of nutrition on academic achievement, including: definitions of the two key terms, the importance of the topic, and three themes the paper will cover." Note: clear verb (write(, quantity (300 words), type (research introduction), specified components )definitions + importance + themes).

Element 4: Format How do you want the output displayed? Paragraphs? Bullet points? A table? JSON? This is an important choice because the same content presented differently can be very useful or worthless. Prompt without format: "Compare Claude and ChatGPT." You'll get a continuous wall of text, hard to read. Prompt with format: "Compare Claude and ChatGPT in a three-column table (Feature | Claude | ChatGPT(. Cover five features: context window, Arabic writing, code, price, security."

Useful formats to request: - Table - Bullet list - Numbered list - Short paragraphs with subheadings - JSON )for coders) Markdown - Text at a 10-year-old reading level

Element 5: Examples Examples are the strongest tool in your kit. The model learns from examples astonishingly fast. Give it two or three examples of what you want, and it will mimic the style precisely. Prompt without examples: "Write me catchy Instagram captions for a Yemeni restaurant in the Gulf." You'll get ordinary captions. Prompt with examples: "Write me catchy Instagram captions for a Yemeni restaurant in the Gulf. Example of the style I want: 
- 'If mandi had a voice, it would be poetry 🍛' 
- 'In every plate of saltah... your grandmother's story returns to the table'

Write me five captions in this style." You'll get poetic, emotional captions that mirror your examples. This technique is called Few-shot prompting, and we'll go deeper in the next chapter.

Element 6: Constraints Constraints are what you don't want. What are the red lines? The maximum length? The style you reject? Examples of useful constraints: - "Do not exceed 200 words." - "Do not use English terms." - "Do not invent sources — if uncertain, say so." - "Avoid any mention of politics." - "Do not use phrases like 'absolutely' or 'in fact.'" Constraints protect you from common errors. Add 2–4 constraints to every production prompt.

"5 Words to a Production Prompt" We start from a 5-word prompt and end at a complete production prompt. Step 0 (5 words(: "Summarize this article for me." Step 1 (with context): "I'm studying research methods at Sanaa University. Summarize this article for me." Step 2 (with role): "You are a research-methods professor. I'm a Sanaa University undergraduate. Summarize this article for me." Step 3 )with precise task): "You are a research-methods professor. I'm an undergraduate. Read the attached article and summarize it in 250 words, covering: the main hypothesis, methodology, results, and the research gap." Step 4 (with format(: same as above + "Write the summary in four short paragraphs, each with a subheading."

Step 5 (with example): same + "Example of the style: 'The paper hypothesizes that... uses a methodology... concludes that... and exposes a gap in...'" Step 6 (with constraints): same + "Do not use long sentences )15-word maximum). Do not invent results not present in the text. Tell me if any portion is unclear." The result: a prompt that started simple has become a gem. It will produce a summary you can use directly in your research.

Track A Example (Writing) Amateur prompt: "Write me a product description for an online store." Engineered prompt:

Context: I run a small online store selling Yemeni incense in the Saudi market. Role: You are a commercial copywriter who knows Gulf advertising language.

**Task:**  Write me a product description for the incense )200 words). Format: Three paragraphs — product story, benefits, call to buy. Examples: "Incense with a Hadhan note, reminding you of your grandfather's home in Hadhramaut..." Constraints: Do not use English words. Do not exaggerate with more than three positive adjectives per paragraph.

Track B Example (Programming( Amateur prompt: "Write me a Python function to convert dates." Engineered prompt:

Context: I'm building an app receiving dates from an API in different formats )ISO 8601, RFC 2822, Unix timestamp).

Role: You are an experienced Python developer who writes testable code.

**Task:**  Write a function parse_date)input) that recognizes the three formats and returns a datetime object. Format: Python code only, with docstring, plus two-line comments per logic block. Examples:

Input "2026-04-27T10:30:00Z"

returns datetime(2026, 4, 27, 10, 30, 0). Constraints: Don't use external libraries except datetime and email.utils. Raise ValueError for unrecognized formats.

Hands-On Practice: Converting an Amateur Prompt Pick a task you need this week. Write its prompt your usual way, then rewrite it with the six elements. Send both to the

same model, and save the answers. This experiment shows the leap in quality.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مبتدئ) :قس عدد  Tokensفي خمس ُأج َمل عربية وخمس ُأج َمل إنجليزية باستخدام داة  Tokenizerم ّجانية (مثل /platform.openai.com س ّجل الفرق. َ .)tokenizer الناتج :جدول مقارنة .معيار النجاح :تستوعب لماذا العربية ت َستهلك ضعف ا نجليزية تقريباً. تمرين ( ٢مبتدئ) :رسل نفس السؤال (مثالً" :اكتب لي بيت شعر عن البحر") لـ Claudeو  ChatGPTو  .Geminiقارن ا جابات. الناتج :ثالث إجابات مع مالحظاتك على األسلوب .معيار النجاح :تستطيع ن ت َحدّد فروقات سلوبية بين النماذج الثالثة.

سط) :اختَبِّر ال َهلوسة .اطلب من  ( ChatGPTو غيره)َ " :عطني تمرين ( ٣متو ّ خمسة كتب علميّة عن البركان في اليمن ،مع المؤلّف وسنة النشر ".ثم ت َحقّق من ي ُأمختلَق. ك ّل مرجع في َ .Google ي منها حقيقي و ّ س ّجل ّ الناتج :تقرير من خمسة سطر .معيار النجاح :ت َكتشف على األق ّل مرجعا ً ُأمختلَقاً. "ملف سياق" لمشروع .اخت َر مشروعا ً ت َنوي العمل عليه ابن تمرين ( ٤متو ّ ّ سط)ِّ : (مثالً :ت َطبيق ويب بسيط ،و ترجمة كتاب) .اكتب ملفّا ً اسمه context.md صق في بداية ك ّل يَحوي :الهدف ،الجمهور ،اللغة ،األسلوب ،القيود .هذا ّ الملف َ سيُأل َ محادثة جديدة عن المشروع. ملف  .context.mdمعيار النجاح :حين ت َستخدمه في جلسة جديدة ،النموذج الناتجّ : يَفهم المشروع بسرعة دون شرح طويل. جر تجربة "الحرارة" .إن كان لديك وصول لـ API )Claude تمرين ( ٥تح ّدٍّ)ِّ َ : و َ ،)OpenAIرسل نفس األمر بثالث حرارات ( .)1.5 ،0.7 ،0إن لم يَكن، مرات في الواجهة العادية ،وقارن است َخدم خاصيّة " "Regenerateخمس ّ ا جابات. الناتج 5-3 :إجابات مع ت َحليل اختالفها .معيار النجاح :ت َستوعب متى ت َنفع العشوائية َضر. ومتى ت ّ

مفتاح الح ّل التمرين  :١العربية ت َستهلك تقريبا ً  ×2-1.5من ا نجليزية .السبب :الـ tokenizer ص ِّ ّمم ساسا ً لإلنجليزية ،في ّ ُأجزئ الكلمات العربية إلى رموز صغر. ُأ التمرين  :٢ستجد عادةًَ :ChatGPT - :ميّال إلى األسلوب الكالسيكي- . :Claudeقد يُأعطيك ت َنبيها ً إن كان الموضوع يَحتمل ت َأويالت :Gemini - .قد يُأضيف صورة و رابطاً. التمرين  :٣في تجاربنا ،النماذج ت َخترع َمراجع للمواضيع المحلّية اليمنية بنسبة .60-80٪ال تَستخدم النموذج الستخراج َمراجع علميّة مباشرة .استَخدمه فقط للتوجيه إلى أدوات البحث. ملف سياق جيّد يَحوي  10-5سطر .ليس روايةً .مثال: التمرين ّ :٤

المشروع :تطبيق ويب لجدولة المواعيد لعيادات أسنان يم ّفين) في صنعاء وت ّ من  5موظ الجمهور :عيادات صغيرة (أقل اللغة :العربية (واجهة) و اإلنجليزية (الكود). َّحميلَ ، يعمل على هواتف أندرويد األسلوب :بسيط ،سريع الت

ّ القيود :ميزانية محدودة ،يجب أن َ يعمل على إنترنت متقط التمرين  :٥حرارة  0تُأعطي إجابة شبه ثابتة .حرارة  1.5تُأعطي إجابات قد ت َكون مدهشة لكن حيانا ً غير دقيقة .ا بداعية ت َتطلّب حرارة على ،الدقّة ت َتطلّب َق ّل.

تقييم ذاتي ☐ هل َفهم لماذا ت َستهلك الجملة العربية  Tokensكثر من ا نجليزية؟ ☐ هل َستطيع ن َشرح لصديق ما هي "نافذة السياق" بدون لُأغة تقنيّة؟ ☐ هل َعرف كيف َتفادى ال َهلوسة في مه ّمة ت َحتاج دقّة؟ ☐ هل َستوعب الفرق العملي بين  Claudeو  ChatGPTو Gemini؟ ☐ هل َدرك ّن نفس السؤال قد يُأعطي إجابات مختلفة ،و ّن هذا طبيعي؟

مشروع الفصل شخصي يُأس ّمى  ،model-comparison.mdت َحفظ فيه لف َمرجعي ابن َم ّ ِّ ّ ثالثة جداول: .1مقارنة بين الـ  Tokensفي  10جمل ( 5عربية  5 +إنجليزية). .2مقارنة إجابات النماذج الثالثة على  5مها ّم مختلفة. .3قائمة بـ  5نواع من األسئلة التي يُأ َهلوس فيها النموذج ،مع طريقتك في ت َفاديها. الملف في األسابيع القادمة الختيار النموذج األنسب لك ّل مه ّمة. ست َعود إلى هذا ّ َ

أسئلة المراجعة .1لماذا "الذاكرة المحدودة" للنموذج ت َصلح كاستعارة لفهم سلوكه؟ .2ما العالقة بين الـ  Tokenونافذة السياق وكلفة استخدام الـ API؟ .3اذكر ثالث ُأ ط ُأرق عمليّة لت َقليل ال َهلوسة في إجابات النموذج.

الفصل الثالث :العناصر الستة لألمر الفعّال ٓ ع ۡنهُأ َم ۡسـُٔ ٗ وال﴾ ﴿و َال ت َۡق ُأ ص َر َو ۡٱلفُأ َؤادَ ُأك ُّل ُأو ٰلَئِّكَ َكانَ َ س لَكَ ِّب ِّهۦ ِّع ۡل ۚ ٌم ِّإ َّن ٱلس َّۡم َع َو ۡٱلبَ َ ف َما لَ ۡي َ َ

لماذا "ستّة عناصر"؟ كثير من الكتب ت َعرض "إطار العمل" ( )Frameworkلألوامر ،ولك ّل كاتب اختصاره الخاص ،CRAFT، RACE، STAR :وغيرها .ا طار الذي ي على ما تُأوصي به شركة ُ Anthropicأمنتِّجة  Claudeفي سأَعرضه عليك ُأمبَن ّ وثائقها الرسمية ،و ُأمعَدَّل قليالً ليُأناسب الكاتب العربي .ستّة عناصر ،إذا ُأو ِّجدت في ضمنت جودة الناتج بنسبة عالية جدّاً. مركَ ، ستّة كما ت َحفظ ركان الصالة .هي: اِّحفَظ هذه العناصر ال ّ .1السياق ()Context .2الدور ()Role .3المه ّمة ()Task .4التنسيق ()Format .5األمثلة ()Examples .6القيود ()Constraints

األول :السياق ()Context العنصر ّ السياق هو المعلومات التي يَحتاج النموذج إلى َمعرفتها قبل ن يَبد ِّ .ل َم ت َطلُأب ما ت َطلب؟ لمن المحتوى؟ ما الذي َحدث قبل هذه اللحظة؟ أَمر بدون سياق" :اكتب لي إيميل". سيُأنتج إيميالً عاماً. ي لغةَ . النموذج ال يَعرف لمن ،وال ِّل َم ،وال بأ ّ أَمر بسياقَ " :نا مدير ت َسويق في شركة ناشئة في صنعاء .عميلي طلب اجتماعا ً وفاتته إجابتي قبل ثالثة يّام بسبب انقطاع النتُ .أريد ن َكتب له إيميل اعتذار + ي ودافئ". اقتراح موعد جديد ،باللغة ا نجليزية ،بأسلوب احتراف ّ ست َكون النموذج اآلن يَعرف :هويّتك ،السياق التاريخي ،اللغة ،األسلوب .ا جابة َ مفيدة. سطرين و ثالثة .ال تُأغرق النموذج قاعدة عملية :السياق المقطع جيّد ،ليس فقرات. َ بالتاريخ والتفاصيل غير المه ّمة .اذكر ما يَخدم المه ّمة فقط.

العنصر الثاني :الدور ()Role مدرس لغة" يَكتب تلون بحسب الدور الذي تُأعطيه .حين ت َقول له " َنت ّ النموذج يَ ّ مدرس .حين ت َقول " َنت مهندس برمجيّات" يَكتب بأسلوب مهندس .هذا بأسلوب ّ ليس ت َمثيالً ،بل توجيها ً عميقا ً يُأؤثّر على المفردات ،والترتيب ،واألمثلة. أَمر بدون دور" :اشرح لي ما هي قاعدة البيانات". ست َحصل على شَرح متوسّط. أَمر بدورَ " :نت ُأستاذ علوم حاسوب يَشرح لطالب السنة األُأولى .اشرح لي ما هي قاعدة البيانات في  200كلمة ،بمثال من الحياة اليومية". ست َحصل على شَرح ُأمبسَّط ،بلغة الطالب ،مع مثال (مثالً" :مكتبة المدرسة كقاعدة َ بيانات"). صص في عقود العمل في دول الخليج". أَمثلة قويّة من األَدوارَ " - :نت محام متخ ّ ٍ يَ " - ".نت ُأمبَرمج " َنت كاتب محتوى لشركة ت َسويق رقميُ ،أسلوبك ودود وعمل ّ Pythonبخبرة  10سنوات ،ت َكتب كودا ً نظيفا ً و ُأمختصراًَ " - ".نت طبيب َسرة، تُأجيب بلغة بسيطة ال تُأخيف المريض".

العنصر الثالث :المه ّمة ()Task المه ّمة هي ما تُأريد فعالً .يَجب ن ت َكون فعليّة (ت َبد بفعل :اكتب ،حلّل ،ل ّخص، ت َرجم ،اشرح) ،و ُأمحدَّدة ،وقابلة للقياس. مه ّمة ضعيفة" :ساعدني في بحثي". ي من  300كلمة عن َثر التغذية على مه ّمة واضحة" :اكتب لي مقدّمة بحث جامع ّ ي ،ت َشمل ت َعريف المصطل َحين األساسيَّين ،و َهمية الموضوع، التَّحصيل الدراس ّ سيَتناولها البحث". وثالثة محاور َ مكونات محدّدة الحظ :فعل واضح (اكتب) ،عدد ( 300كلمة) ،نوع (مقدّمة بحث)ّ ، (ت َعريفات َ +همية  +محاور).

العنصر الرابع :التنسيق ()Format قرار مه ّمّ ، ألن كيف تُأريد ن يَظهر الناتج؟ فقرات؟ نقاط؟ جدول؟ كود JSON؟ هذا ٌ عديم القيمة. نفس المحتوى َمعروضا ً بطريقة مختلفة قد يَكون مفيدا ً جدّا ً و َ أَمر بدون تنسيق" :قارن بين  Claudeو ".ChatGPT نص متواصل صعب القراءة. ست َحصل على ّ َ

أَمر بتنسيق" :قارن بين  Claudeو  ChatGPTفي جدول من ثالثة عمدة: (الميزة |  .)Claude | ChatGPTغ ِّ ّ َط خمس ميزات :نافذة السياق ،الكتابة العربية ،الكود ،السعر ،األمان". ِصيَغ مفيدة لتَطلُبها - :جدول  -قائمة نقاط ( - )Bullet pointsقائمة ُأم َرقَّمة - نص فقرات قصيرة بعناوين فرعية ( JSON -للمبرمجين) ّ - Markdown - بمستوى قراءة لطفل في عمر العاشرة

العنصر الخامس :األمثلة ()Examples عدّتك .النموذج يَت َعلّم من األمثلة بسرعة مذهلة .إذا َعطيته األمثلة َقوى َداة في ُأ سيُأقَلّد األسلوب بدقّة. مثالَين و ثالثة لما تُأريدهَ ، أَمر بدون أَمثلة" :اكتب لي عناوين جذّابة لمنشورات إنستغرام عن مطعم يمني في الخليج". ست َحصل على عناوين عاديّة. َ أَمر بأَمثلة" :اكتب لي عناوين جذّابة لمنشورات إنستغرام عن مطعم يمني في الخليج .مثال لألسلوب الذي ُأريده: 
- 'لو كان للمندي صوت ،لكان شعرا ً 🍛' صة جدّتك ت َعود إلى المائدة' سلتة ...ق ّ 
- 'في ك ّل صحن َ

اكتب لي خمسة عناوين بهذا األسلوب". ست َحصل على عناوين عاطفيّة شعريّة ،تُأشبه َمثلتك. َ سنتع ّمق فيها في الفصل القادم. هذه التقنية اسمها  Few-shot promptingو َ

العنصر السادس :القيود ()Constraints القيود هي ما ال تُأريد .ما هي الخطوط الحمراء؟ ما الطول األقصى؟ ما األسلوب الذي ت َرفضه؟ أَمثلة على القيود المفيدة" - :ال ت َتجاوز  200كلمة" - ".ال ت َستخدم مصطلحات ي إنجليزية" - ".ال ت َخترع مصادر — إن كنت غير متأ ّكد ،قل ذلك" - ".ت َجنّب ّ ذكر للسياسة" - ".ال ت َستخدم كلمات مثل 'بِّك ّل تأكيد' و 'في الواقع'". القيود ت َحمي من األخطاء الشائعة .ضع منها  4-2قيود في ك ّل َمر إنتاجي.

مثال " 5كلمات إلى أَمر إنتاجي" نَبد من سؤال بـ  5كلمات ،وننتهي بأَمر إنتاجي كامل. الخطوة  5( 0كلمات)" :ل ّخص هذا المقال لي".

ي في جامعة صنعاء .ل ّخص لي هذا الخطوة ( 1مع سياق)َ " :نا َدرس البحث العلم ّ المقال". الخطوة ( 2مع دور)َ " :نت ُأستاذ منهجية بحثَ .نا طالب جامعي في صنعاء. ل ّخص لي هذا المقال". الخطوة ( 3مع مه ّمة دقيقة)َ " :نت ُأستاذ منهجية بحثَ .نا طالب جامعي .اقر المقال ال ُأمرفَق ول ّخصه في  250كلمة ،شامالً :الفرضية الرئيسية ،المنهجية، النتائج ،الفجوة البحثية". الخطوة ( 4مع تنسيق) :نفس األَمر السابق " +اكتب المل ّخص في ربع فقرات ي". قصيرة ،ك ّل فقرة بعنوان فرع ّ الخطوة ( 5مع مثال) :نفس األَمر السابق " +مثال على األسلوب' :ت َفترض الورقة ّن ...وت َستخدم منهجاً ...وت َخلُأص إلى ...وت َكشف فجوة في"'... الخطوة ( 6مع قيود) :نفس األَمر السابق " +ال ت َستخدم الجمل الطويلة ( 15كلمة النص كحدّ َعلى للجملة) .ال ت َخترع نتائج غير موجودة في النصَ .خبرني إن كان ّ غير واضح في موضع ما". سيُأنتج لك مل ّخصا ً يُأمكنك استخدامه في بحثك النتيجةَ :مر بَدا بسيطاً ،صار جوهرةَ . مباشرة.

مثال للمسار "أ" (الكتابة) أَمر ها ٍّو" :اكتب وصفا ً لمنتج لمتجر إلكتروني". أَمر مهندَس:

ي في السوق السياق :أَنا أَملك متجرا ً إلكترونيا ً صغيرا ً يَبيع البخور اليمن ّ السعودي. الدور :أَنت كاتب محتوى تجاري ،ت َعرف لُأغة اإلعالنات الجذّابة باللهجة المحلّية.

**المهمّة:** اكتب لي وصفا ً لمنتج البخور ( 200كلمة). صة المنتج ،فوائده ،دعوة للشراء. التنسيق :ثالث فقرات :ق ّ ضن ،يُأذ ّكرك ببيت َجدّك في حضرموت"... ا َمثلة" :بَخور بنكهة ال َح َ القيود :ال ت َستخدم كلمات إنجليزية .ال تُأبالغ بأَكثر من ثالث صفات إيجابية لك ّل فقرة.

مثال للمسار "ب" (البرمجة) حول التواريخ". أَمر ها ٍّو" :اكتب لي دالّة  Pythonت ُأ ّ

أَمر مهندَس:

بصيَغ مختلفة (ISO السياق :أَنا أَبني ت َطبيقا ً يَستقبل تواريخ من ِ API .)RFC 2822، Unix timestamp ،8601 الدور :أَنت ُأمبَرمج  Pythonبخبرة ،ت َكتب كودا ً قابالً لالختبار. صيَغ َتعرف على ال ِ ّ

**المهمّة:** اكتب دالّة ) parse_date(inputت ّ الثالث وتُأرجع كائن .datetime طرين ت َعليق لك ّل كتلة التنسيق :كود  Pythonفقط ،مع  ،docstringو َ س َ منطق. ا َمثلة :ال ُأمدخل " "2026-04-27T10:30:00Zيُأرجع ).datetime(2026, 4, 27, 10, 30, 0 القيود :ال ت َستخدم مكتبات خارجية إال  datetimeو للصيَغ غير ق استثناء ِ ValueError .email.utilsأَل ِ المعروفة.

تطبيق عملي :تَحويل أَمر ها ٍّو اخت َر َم َه َّمة ت َحتاجها هذا األسبوع .اكتب َمرها بطريقتك العاديّة ،ثم َ ِّعد كتابته ستّةَ .رسل النسخت َين لنفس النموذج ،واحفظ ا جابت َين .هذه التجربة بالعناصر ال ّ ستُأريك القفزة في الجودة. َ

</div>

---

[← Ch 1](chapter-01.md) · [Home](README.md) · [Ch 3 →](chapter-03.md)
{% endraw %}
