# الفصل الأوّل · Chapter 1

{% raw %}

**لماذا هندسة الأوامر مهارة العصر**  
*Why Prompt Engineering Is the Skill of Our Era*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner(

**Goal:**  distinguish between a general question and an engineered one.

**Task:**  write a general question about a topic, then write an engineered version of it. Steps: 1. Choose a topic you know )e.g., learning English). 2. Write a general 5-word question. 3. Write an engineered version in 3–4 lines, defining: role, context, desired output. 4. Send both to the same model and compare the answers. Expected output: a comparison of two answers — one general, one usefully detailed. Success criterion: the second answer is usable directly in your work; the first is not. Hint: re-read the "drought in Hadhramaut" example to capture the style. Exercise 2 (Beginner(

**Goal:**  measure the time value of an engineered prompt.

**Task:**  do a task you would have done manually, and measure time before and after. Steps: 1. Pick a small writing task this week (email, lecture summary, message). 2. Estimate manual time. 3. Write an engineered prompt and let the model produce the first draft. 4. Record actual time with the model (including editing). Expected output: a small table — task, manual time, AI time, difference. Success criterion: at least 30% time saved. Exercise 3 )Intermediate)

**Goal:**  use AI to find suitable freelance jobs.

**Task:**  identify three Upwork jobs suitable for your current level. Steps: 1. Open Upwork; search "AI prompt," "translation," "content writing," or whatever fits your track. 2. Copy three job ads that look like they might suit you. 3. Ask the model:

"Analyze these three jobs. Which suit a beginner in X? What skills should I highlight in my proposal?" 4. Save the analysis. Expected output: a document analyzing three jobs with a recommendation. Success criterion: you can explain to a friend why you picked one over another. Exercise 4 (Intermediate(

**Goal:**  calculate expected return on your time investment in this skill.

**Task:**  build a personal scenario. Steps: 1. Write your current skills (languages, prior experience, university major). 2. Ask the model: "Given my profile, what career path gives the highest income within 18 months with 10 hours/week of learning? Give me a monthly plan." 3. Adjust the plan to your reality (stable internet? electricity? preferred work hours?).

Expected output: a detailed 18-month plan, broken down by month. Success criterion: the plan names specific skills, specific platforms, and numeric income goals. Exercise 5 )Challenge, 30+ minutes)

**Goal:**  simulate the experience of landing your first client.

**Task:**  write a proposal for a hypothetical Upwork job using the model. Steps: 1. Find an Upwork job in your field with a detailed description. 2. Copy the description. 3. Write an engineered prompt: "You are a professional Upwork proposal writer. Read this description and write me a 200-word English proposal that begins by understanding the client's need, mentions my skills, proposes work steps, and ends with a call to talk." 4. Edit the proposal to reflect your real skills. 5. Compare the final output with competitors' proposals on the same job. Expected output: a polished, send-ready proposal.

Success criterion: the proposal does not read as AI-written. It feels personal, specific, and solves the client's problem. Hint: do not copy the model's output verbatim. Read it, cut what doesn't apply, add your personal touch.

Solution Key Exercise 1: Sample model: General: "Teach me English." Engineered: "You are an English teacher specializing in Arabic speakers. I am at B1 (intermediate); my goal is to reach B2 in four months, studying one hour daily. Suggest a weekly plan covering: daily vocabulary, grammar skill, listening exercise, writing exercise. Make topics related to programming since that's my major." Expected quality difference: very clear. Exercise 2: Expected to save 40–60% of time on the first draft. Editing takes 10–20% of the original time.

Exercise 3: Look for jobs with fewer than 10 proposals, requiring a skill you have, with a fixed budget. Exercise 4: A good plan: months 1–3 to learn fundamentals, months 4–6 for free practice and portfolio building, months 7– 12 for first paid work, months 13–18 to specialize. Exercise 5: Common mistakes: too long, no client name, starts with "Hi" instead of referencing the project, asks no question.

Self-Assessment ☐ Can I explain to a friend the difference between Google search and prompt engineering? ☐ Do I know three freelance platforms a Yemeni can use? ☐ Do I have realistic numbers for what I can earn in the first year of this skill? ☐ Have I actually started experimenting with engineered prompts on an AI tool? ☐ Have I saved my hands-on practice output in a dedicated file I'll return to?

Chapter Capstone Build a document called my-ai-career-plan.md

containing: 1. Your name, age, major, city. 2. The track you chose (A or B) and why. 3. The three Upwork jobs you analyzed in Exercise 3. 4. The 18-month plan from Exercise 4. 5. A month-by-month expected income table. This document is your career compass. You will return to it in every chapter of this book and every week of the program.

Review Questions 1. What is the fundamental difference between "searching Google" and "asking an AI model"? Answer in three sentences. 2. Why is prompt engineering a "multiplier" of your other skills, not a "replacement" for them?

3. What return do you expect from 400 hours of learning this skill, and why does the return differ for a young Yemeni versus a young American?

Chapter 2: How an LLM "Thinks" ﴿علَّ َم َءادَ َم ۡٱأل َ ۡس َمآ َء ُأكلَّ َها َ ﴾و َ "And He taught Adam the names of all things."

A Metaphor Before We Begin Imagine a colleague at work. This colleague has read nearly every book ever published, memorized millions of articles, reviewed thousands of laws, and studied millions of lines of code. But they have a strange quirk: their memory is very short. When you bring them a new message, they forget what you said five minutes ago unless you repeat it. Likewise, when they're not sure of an answer, they invent a convincing one rather than say "I don't know." This description is simplified but useful. The Large Language Model (LLM) is a voracious reader, with limited memory, and sometimes overconfident. Understanding this nature is the key

to everything we will learn. You will not write a good prompt unless you understand who you are writing it to.

The Token: The Model's Unit of Measurement The model does not read words. It reads what are called Tokens. Each Token is a small piece of text — sometimes a whole common English word, sometimes part of a word, sometimes even a single character. As a rough rule: 
- 1 Token ≈ 4 English characters ≈ 0.75 English words 
- 1 Token ≈ 2 Arabic characters ≈ 0.5 Arabic words (Arabic consumes more Tokens) For example, "Hello, how are you today?" is six Tokens. The Arabic " "كيف حالك اليوم يا صديقي؟can be ten or more. Why does this matter to you? Two reasons: 1. Limits are imposed in Tokens, not words. When Claude advertises a 200,000-Token window, that's roughly 150,000 English words, or 100,000 Arabic words — about 250–300 book pages. 2. API

pricing is in Tokens. Every thousand Tokens costs cents. The longer your text to the model, the higher your bill.

The Context Window The model, as we said, has a short memory. That memory is the "context window" — a limited stretch of Tokens the model can see at once. It includes: 
- A system prompt, if present 
- Everything you've written in the conversation since it began 
- Everything the model has written 
- Any files you've attached When this window fills up, the oldest material is forgotten. So in long conversations, you may find the model "forgetting" your initial instructions. The fix: restate them in your latest message. Window types in 2026: - Free small models: 8K–32K Tokens ChatGPT-4 and GPT-4o: 128K Tokens - Claude (Sonnet,

Opus(: 200K Tokens - Gemini 1.5 Pro: 1M Tokens )the largest) - Experimental models: 2M–10M Tokens Larger

windows do not automatically mean better understanding. We will go deeper in Chapter 7.

Attention: How the Model Decides What Matters Inside the model is a mechanism called "Attention." Simplest explanation: the model looks at every word and asks, "which other words in the text matter for understanding this word?" Then it weights them. This lets it figure out who "he" refers to, or what the real subject of a sentence is. What does this mean for a good prompt? Every word in your prompt interacts with every other word. Therefore: - Cut distraction: every word that doesn't serve the goal is noise Place what matters in a prominent position (start or end) - Use unambiguous expressions

Why Does the Model Hallucinate? Hallucination: when the model gives you a wrong answer with confidence — invents a non-existent book, a fake citation, a fabricated phone number. The root cause: the model is designed to produce the most "probable" text, not the most "correct" text. It predicts the next word by statistics. If the context resembles a context where it learned a fact, it states it. If the context is unfamiliar, it invents something that fits the expected pattern. Hallucination is most common when: 1. You ask for specific scholarly references — it may fabricate citations. 2. You ask for precise numbers — it may give plausible but inaccurate ones. 3. You ask for dates after the model's training cutoff — it doesn't know. 4. You ask about very rare topics — it fills gaps with guesses. How do you avoid it? Three tricks: - Tell the model explicitly: "If you're not sure, say so." - Ask for sources, then verify the

source. - If possible, give it the source yourself (RAG — coming in Week 3(.

The Big Three Models in 2026 Three main models in the global market: Claude (from Anthropic): strong at long-form writing, analysis, programming. Handles nuance well. Preferred for academic editing. Strict policies on harmful requests. ChatGPT (from OpenAI): the most famous. Versatile. Best at image

generation (DALL-E).

Strong tool integrations.

Sometimes more "cautious" in its answers. Gemini (from Google): excellent integration with Google products (Drive, Docs, Gmail). Massive context window )1M+). Strong at video and image analysis. Which is best? There is no single answer. As a rule of thumb: - Long writing and precise translation: Claude - Diverse tasks and image generation: ChatGPT - Working with Google files and videos: Gemini

My advice: try all three on every task. The difference sometimes surprises you.

Why Does the Answer Differ Each Time? If you send the same prompt twice, you may get different answers. The reason: when generating each word, the model computes many probabilities (e.g., 30% "intelligence," 25% "intelligent," 15% "artificial"…). Then it samples randomly from the high-probability options. This setting is called Temperature. 
- Temperature 0: always pick the most probable word. Answers are nearly fixed. 
- Temperature 0.7–1.0: natural variation. Different but reasonable answers. 
- Temperature 1.5+: creative and random. Useful for poetry, dangerous for facts.

Most chat interfaces don't let you adjust temperature. APIs do. For Track B (coders): use low temperature for tasks that demand precision, high for creative tasks.

"Bad Prompt" vs. "Sober Prompt" Prompt that pushes hallucination:

"Give me five scholarly references on drought in Hadhramaut, with full author names and publication dates."

The model may invent. The names may be of nonexistent authors. The dates may be random. Prompt that avoids hallucination:

"I'm searching for scholarly references on drought in Hadhramaut. Do not invent names or references.

Instead: )1) suggest five English keywords I can use in Google Scholar. )2) Suggest three scholarly journals that might publish this kind of research. )3) If you know a well-known researcher in this field, tell me, but only confirm if you are 100% certain of the name."

The model now will not invent. It will give you real research tools.

Track B Example: Understanding the Model When Coding Imagine you're writing Python code that uses an API. You ask the model to write a new function. Then you ask it to modify it. Then you ask another modification. By the tenth message, the model may forget some of the early details. The fix: - In every long message, paste the current full code, don't just say "add feature X." - Create a "context file" preserving important architectural decisions, and paste it at the

start of every new conversation. - Use a model with a large window (Claude or Gemini) for long projects.

Hands-On Practice: Measuring the Model's "Memory" Open a fresh chat. Type:

"In this conversation, the secret name is: the Green Planet. Remember this. Then write me a 100-word short story on any topic."

Then send many messages on varied topics (10–15 of them). Finally type:

"What was the secret name I asked you to remember at the start of this conversation?"

If the model is still within its context window: it will recall it. If beyond: it may invent or say "I don't remember." This experiment lets you feel the limits of memory.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مستوى :مبتدئ)

**الهدف:** التمييز بين السؤال العام والسؤال المهندَس.

**المهمّة:** اكتب سؤاالً عاما ً عن موضوع تختاره ،ثم اكتب نسخة مهندَسة منه. الخطوات .١ :اخت َر موضوعا ً ت َعرفه (مثالً :ت َعلُّم اللغة ا نجليزية) .٢ .اكتب سؤاالً عاما ً من خمس كلمات .٣ .اكتب اآلن نسخة مهندَسة في  4-3سطر ،ت َحدّد فيها: الدور ،السياق ،الناتج المطلوب .٤ .ر ِّسل كال السؤالَين لنفس النموذج وقارن ا جابت َين. نص يقارن إجابت َين ،حدهما عامة و خرى تفصيلية مفيدة. الناتج المتوقّعّ : معيار النجاح :ا جابة الثانية ت َصلح فعالً الستخدامها في عملك ،ا جابة األولى ال. تلميح :اقر المثال عاله عن "بحث الجفاف في حضرموت" لتفهم األسلوب. تمرين ( ٢مستوى :مبتدئ)

**الهدف:** قياس القيمة الزمنية لألمر المهندَس.

**المهمّة:** قم بمه ّمة كنت ستفعلها يدوياً ،وقِّس الوقت قبل وبعد.

الخطوات .١ :اخت َر مه ّمة كتابية صغيرة كنت ستفعلها هذا األسبوع (إيميل ،تلخيص س ّجل الوقت الذي ت َتوقّع ن ت َستغرقه يدوياً .٣ .اكتب مرا ً محاضرة ،رسالة)َ .٢ . س ّجل الوقت الذي استغرقته مع مهندَسا ً للنموذج ،ودعه يُأنتج ّ المسودة األولىَ .٤ . النموذج (بما فيه التحرير). الناتج المتوقّع :جدول صغير :مه ّمة ،وقت يدوي ،وقت مع النموذج ،الفرق. معيار النجاح :ت َكون قد وفّرت ال ق ّل من  ٪30من الوقت. سط) تمرين ( ٣مستوى :متو ّ حرة مناسبة.

**الهدف:** استخدام الذكاء االصطناعي للبحث عن وظائف ّ

**المهمّة:** حدّد ثالث وظائف  Upworkمناسبة لمستواك الحالي. الخطوات .١ :افتح  Upworkوابحث عن ","AI prompt", "translation سخ ثالث إعالنات وظائف يبدو " "content writingو ما يناسب مسارك .٢ .ان َ لك نّها قد تناسبك .٣ .اطلب من النموذج" :حلّل هذه الوظائف الثالث .يّها مناسبة لمبتدئ في مجال X؟ ما المهارات التي يجب ن ستعرضها في عرضي؟" .٤ احتفظ بالتحليل. الناتج المتوقّع :مستند تحليل لثالث وظائف ،مع توصية يّها نسب لك. معيار النجاح :تستطيع ن تشرح لصديق لماذا اخترت وظيفة على ُأخرى.

سط) تمرين ( ٤مستوى :متو ّ

**الهدف:** حساب العائد المتوقّع الستثمار وقتك في ت َعلّم هذه المهارة. ابن سيناريو شخصيا ً لعائدك. المه ّمةِّ : صص جامعي).٢ . الخطوات .١ :اكتب مهارتك الحالية (لغات ،خبرات سابقة ،تخ ّ اطلب من النموذج" :بنا ًء على ملفّي هذا ،ما المسار المهني الذي يَحقّق على دخل خالل  18شهرا ً مع استثمار  10ساعات سبوعيا ً في التَّعلّم؟ َعطني خطة شهرية". ّ الخطة لتناسب واقعك (هل لديك إنترنت ثابت؟ كهرباء؟ توقيت العمل عدّل َ .٣ المفضّل؟). الناتج المتوقّعّ : صلة على مستوى الشهر. خطة  18شهرا ً مف ّ ّ صات محدّدة ،و هداف معيار النجاح: الخطة ت َذكر مهارات محدّدة ت َتعلّمها ،ومن ّ رقمية للدخل. تمرين ( ٥تح ّدٍّ +30 ،دقيقة)

**الهدف:** محاكاة تجربة استالم ّول عميل.

**المهمّة:** اكتب عرضا ً ( )Proposalلوظيفة  Upworkافتراضية باستخدام النموذج.

الخطوات .١ :ابحث في  Upworkعن وظيفة في مجالك ت َحوي وصفا ً تفصيلياً.٢ . سخ الوصف .٣ .اكتب مرا ً مهندَسا ً للنموذج " :نت كاتب عروض محترف على ان َ .Upworkاقر هذا الوصف ،واكتب لي عرضا ً من  200كلمة با نجليزية ،يَبد بفهم احتياج العميل ،يَذكر مهاراتي ،يَطرح خطوات العمل ،ويَنتهي بدعوة عدّل العرض ليَعكس مهاراتك الحقيقية .٥ .قارن الناتج النهائي للحديثَ .٤ ". بعروض المنافسين على نفس الوظيفة. ي جاهز لإلرسال. الناتج المتوقّع :عرض احتراف ّ ي ،محدّد ،يَح ّل معيار النجاح :العرض ال يَبدو مكتوبا ً بالذكاء االصطناعي .شخص ّ مشكلة العميل. سخ الكالم الذي يُأنتجه النموذج كما هو .اقر ه ،حذّف ما ال يَنطبق عليك، تلميح :ال ت َن َ ضف لمستك الشخصية. َ ِّ

مفتاح الح ّل التمرين  :١المثال النموذجي: السؤال العا ّم" :علّمني ا نجليزية" صص في الناطقين بالعربيةَ .نا مدرس لغة إنجليزية متخ ّ السؤال المهندَس " :نت ّ في مستوى ( B1متوسّط) ،هدفي ن َصل إلى  B2خالل ربعة شهر ،و َستطيع ن

ي ّ خطة سبوعية ت َتض ّمن :مفردات يومية ،مهارة َدرس ساعةً يومياً .اقترح عل ّ قواعد ،تمرين استماع ،تمرين كتابة .اجعل الموضوعات متعلّقة بمجال البرمجة صصي". ألنّه تخ ّ الفرق المتوقّع في الجودة :واضح جدّاً. المسودة األولى .التحرير يَأخذ التمرين  :٢المتوقّع توفير  ٪60-40من الوقت في ّ منك  ٪20-10من الوقت األصلي. التمرين  :٣ابحث عن وظائف بأق ّل من  10عروض ،ت َطلب مهارة عندك إجابة لها، وميزانية ثابتة. التمرين  :٤الخطة الجيّدة تتض ّمن :شهر  3-1لمعرفة األساسيات ،شهر 6-4 ألول وظائف مدفوعة ،شهر للتطبيق الم ّجاني وبناء َم ّ لف عمال ،شهر ّ 12-7 صص. 13-18للتخ ّ التمرين  :٥خطاء شائعة :عرض طويل جدّاً ،ال يَذكر اسم العميل ،يَبد بـ ""Hi بدالً من ذكر المشروع ،ال يَطرح سؤاالً.

تقييم ذاتي ☐ هل َستطيع ن َشرح لصديق الفرق بين البحث في جوجل وهندسة األوامر؟ الحر يَستفيد منها اليمني؟ صات للعمل ☐ هل َعرف ثالث من ّ ّ

☐ هل عندي رقام واقعية لما يمكن ن َكسبه في السنة األولى من هذه المهارة؟ ☐ هل بد ت بالفعل في تجربة كتابة وامر مهندَسة على نموذج للذكاء االصطناعي؟ خاص سأَعود إليه؟ ملف ّ ☐ هل احتفظت بناتج التطبيق العملي في ّ

مشروع الفصل ابن مستندا ً اسمه  my-ai-career-plan.mdيَحوي: ِّ صصك ،مدينتك. .1اسمك ،عمرك ،تخ ّ .2المسار الذي اخترته ( و ب) ولماذا. .3ثالث وظائف  Upworkحلّلتها في التمرين .٣ ّ .4 خطة  18شهرا ً من التمرين .٤ .5جدول دخل متوقّع شهر بشهر. ستعود إليه في ك ّل فصل من فصول هذا الكتاب هذا المستند هو بوصلتك المهنيةَ . وفي ك ّل سبوع من البرنامج.

أسئلة المراجعة ي بين "البحث في جوجل" و "طلب من نموذج للذكاء .1ما الفرق الجوهر ّ االصطناعي"؟ َ ِّجب في ثالث جمل.

.2لماذا ت َعتبر هندسة األوامر " ُأمضا ِّعفاً" لمهاراتك األخرى وليست "بديالً" عنها؟ .3ما العائد الذي ت َتوقّعه من  400ساعة من التَّعلّم في هذه المهارة ،ولماذا ي؟ ي وآخر مريك ّ يَختلف هذا العائد بين شابّ يمن ّ

اللغوي الفصل الثاني :كيف "يفكّر" النموذج ّ علَّ َم َءادَ َم ۡٱأل َ ۡس َمآ َء ُأكلَّ َها﴾ ﴿و َ َ

استعارة قبل الدخول تخيّل زميالً في عملك .هذا الزميل قر كل كتاب نُأشر في العالم تقريباً ،وحفظ ماليين المقاالت ،وراجع آالف القوانينّ ، واطلع على ماليين األكواد البرمجية .لكنّه يعاني من خصلة غريبة :ذاكرته قصيرة ج ّدا ً .حين تأتيه برسالة جديدة ،ينسى ما قُألت َه له قبل خمس دقائق ما لم ت َ ُأكن عدته في رسالتك .كذلك ،حين ال يَتأ ّكد من إجابة، يَخترع إجابةً مقنِّعة بدالً من ن يَقول "ال علم". هذا الوصف ُأمبسَّط ،لكنّه يَفي بالغرض .النموذج اللغوي ( )LLMقار ٌ ئ ش َِّرهٌ، ذاكرته محدودة ،ومعتدّ بنفسه حيانا ً كثر مما ينبغي .فَ ْهم هذه الطبيعة هو مفتاح ك ّل سنتعلّمه .لن ت َكتب مرا ً جيّدا ً ما لم ت َفهم لمن ت َكتبه. ما َ

الـ  :Tokenوحدة قياس النموذج النموذج ال يَقر كلمات .يَقر ما يُأس ّمى ( Tokenرموز) .ك ّل  Tokenقطعة النص — قد ت َكون كلمة كاملة في ا نجليزية الشائعة ،و جزءا ً من صغيرة من ّ كلمة ،و حتى حرفاً .كقاعدة تقريبية: 
- Token ≈ 4 1حرف إنجليزية ≈  0.75كلمة إنجليزية 
- Token ≈ 2 1حرف عربي ≈  0.5كلمة عربية (العربية ت َستهلك Tokensكثر) مثالً ،الجملة " "?Hello, how are you todayت َنقسم إلى ستّة ّ .Tokensما الجملة العربية "كيف حالك اليوم يا صديقي؟" فقد ت َنقسم إلى عشرة و كثر. لماذا يه ّمك هذا؟ لسببين .١ :الحدود َمفروضة بالـ  ،Tokensال بالكلمات .حين يُأقال ّ إن  Claudeنافذته  ،Token 200,000فهذا يعادل تقريبا ً  150,000كلمة إنجليزية ،و  100,000كلمة عربية .تقريبا ً  300-250صفحة كتاب .٢ .التسعير النص في الـ  APIsيَت ّم بالـ  .Tokensك ّل لف  Tokenت َكلّف بضعة سنتات. ّ الطويل الذي تُأرسله للنموذج يَكلّفك كثر.

نافذة السياق ()Context Window النموذج ،كما قلنا ،ذاكرته قصيرة .هذه الذاكرة هي ما يُأس ّمى "نافذة السياق" .هي مرة واحدة .ت َتض ّمن مساحة محدودة من الـ  Tokensيَستطيع النموذج ن يَراها في ّ هذه المساحة: نص نظام ( )system promptإن ُأوجد 
- ّ 
- ك ّل ما كتبته نت في المحادثة منذ بدايتها 
- ك ّل ما كتبه النموذج ي ملفّات رفقتها 
- ّ حين ت َمتلئ هذه النافذة ،يَنسى النموذج األقدم .ولذلك في المحادثات الطويلة ،قد ت َجد النموذج "يَنسى" تعليماتك األولى .الح ّل :أعد ذكرها في الرسالة األخيرة. نواع النوافذ في  - :2026النماذج الصغيرة الم ّجانية- 8K-32K Token : ChatGPT-4و (:GPT-4o: 128K Token - Claude )Sonnet, Opus ( 200K Token - Gemini 1.5 Pro: 1M Tokenاألكبر)  -نماذج تجريبية: 2M-10M Token سنتع ّمق في هذا في الفصل السابع. النوافذ الكبيرة ال تعني الفهم األفضل تلقائياًَ .

االنتباه ( :)Attentionكيف يَختار النموذج ما يُه ّم داخل النموذج آلية اسمها "االنتباه" (َ .)Attentionبسط شرح :النموذج يَنظر إلى النص مه ّمة لفَهم هذه الكلمة؟" ث ّم يُأعطيها ي الكلمات األخرى في ّ ك ّل كلمة ويَسألّ " : وزنا ً كبر .هذا ما يُأم ّكنه من فهم َمن يُأشير إليه ضمير "هو" ،و ما هو موضوع الجملة الحقيقي. ماذا يعني هذا لألمر الجيّد؟ يعني ّن ك ّل كلمة في مرك ت َتفاعل مع ك ّل الكلمات األخرى .لذلكَ - :بعد التشتيت :كل كلمة ال ت َخدم الهدف هي ضوضاء  -ضع المه ّم في موضع بارز (البداية و النهاية)  -است َخدم ت َعبيرات واضحة ال ت َحتمل كثر من تفسير

لماذا يُهلوس النموذج؟ ال َهلوسة ( :)Hallucinationن يُأعطيك النموذج معلومة خاطئة بثقة .مثالً، ي. يَخترع كتابا ً غير موجود ،و مرجعا ً وهمياً ،و رقم هاتف خيال ّ النص األكثر "احتماالً" ،ال األكثر ص ّمم نتاج ّ السبب الجوهري :النموذج ُأ "ص ّحة" .هو يَتنبّأ بالكلمة التالية بنا ًء على ا حصاءات .إذا كان السياق يُأشبه سياقا ً َحفظ فيه النموذج معلومةً ،يَقولها .وإذا كان السياق غريباً ،يَخترع معلومة تُأشبه ما كان متوقّعا ً منه.

كثر المواطن التي ت َحدث فيها ال َهلوسة .١ :عند طلب مراجع علميّة محدّدة — قد يَخترع المراجع .٢ .عند طلب رقام دقيقة — قد يُأعطي رقاما ً قريبة ال حقيقية.٣ . عند طلب تواريخ بعد تاريخ تدريب النموذج — ال يَعرفها .٤ .عند المواضيع النادرة جدّا ً — يَمأل الفجوات بالتخمين. كيف تَتفاداها؟ بثالثة ِّحيَل - :اطلب من النموذج صراحة" :إذا كنت غير متأ ّكد ،قُأل عطه ذلك - ".اطلب منه ن يُأشير إلى المصدر ،ثم ت َحقّق من المصدر - .إن َمكنِّ َ ، سنراه في األسبوع الثالث). المصادر بنفسك (َ ،RAG

الفرق بين النماذج الكبرى عام 2026 ثالثة نماذج رئيسية في السوق العالمي: ي في الكتابة الطويلة ،التحليل ،البرمجة. ( Claudeمن شركة  :)Anthropicقو ّ يَتعامل مع الفروق الدقيقة جيّداً .مفضّل في التحرير األكاديمي .سياسته في رفض الضارة صارمة. الطلبات ّ ( ChatGPTمن شركة  :)OpenAIاألكثر ُأ شهرةً .متعدّد االستخدامات .فضل في توليد الصور ( .)DALL-Eتكام ٌل قوي مع دوات خرى .حيانا ً كثر "ت َحفّظاً" في إجاباته. ( Geminiمن شركة  :)Googleتكامل ممتاز مع منتجات جوجل (,Drive .)Docs, Gmailنافذة سياق ضخمة ( .)+1Mجيّد في ت َحليل الفيديو والصور.

يّها َفضل؟ ال يوجد جواب واحد .كقاعدة عا ّمة - :الكتابة الطويلة والترجمة الدقيقة: المتنوعة وتوليد الصور - ChatGPT :العمل مع ملفّات - Claudeالمها ّم ّ GoogleوالفيديوهاتGemini : جرب الثالثة في ك ّل مه ّمة .الفرق حيانا ً يَفاجئك. نصيحتيّ :

مرة؟ لماذا يَختلف الجواب ك ّل ّ مرت َين ،قد ت َحصل على جوابَين مختلفَين .السبب :في توليد إذا َرسلت نفس السؤال ّ ك ّل كلمة ،النموذج يَحسب احتماالت كثيرة (مثالً ٪30 :كلمة "الذكاء"٪25 ، "الذكية"" ٪15 ،االصطناعي" .)...ثم يَختار عشوائيا ً من بين االحتماالت العالية. هذا ا عداد يُأس ّمى "الحرارة" (.)Temperature 
- حرارة  :0النموذج يَختار دائما ً الكلمة األكثر احتماالً .ا جابة شبه ثابتة. 
- حرارة  :1.0-0.7ت َّنوع طبيعي .ا جابات مختلفة لكنّها معقولة. 
- حرارة  :+1.5إبداعية وعشوائية .مفيدة لل ّ َطرة للحقائق. شِّعر ،خ ِّ في الواجهات العادية ال ت َستطيع تعديل الحرارة .لكن في  APIنعم .للمسار "ب" (المبرمجين) :است َخدم حرارة منخفضة للمها ّم التي ت َتطلّب دقّة ،وعالية لإلبداعية.

مثال "السؤال السيّئ" مقابل "السؤال المفهوم" سؤال يَدفع لل َهلوسة:

"أَعطني خمسة مراجع علميّة عن الجفاف في حضرموت ،مع األسماء الكاملة للباحثين وتواريخ النشر".

النموذج قد يَخترع .األسماء قد ت َكون لباحثين غير موجودين .التواريخ قد ت َكون عشوائية. سؤال يَتفادى ال َهلوسة:

"أَنا أَبحث عن مراجع علمية عن الجفاف في حضرموت .ال ت َخترع أسماء أو مراجع .عوضا ً عن ذلك )١( :اقت َرح خمس كلمات مفتاحية باإلنجليزية أَستخدمها في  Google Scholarللبحث )٢( .اقت َرح ثالث ّ مجالت علميّة محتملة قد ت َنشر هذا النوع من األبحاث )٣( .إذا كنت ت َعرف باحثا ً مشهورا ً في هذا المجال ،أَخبرني ،وأ َ ّكد لي إن كنت متأ ّكدا ً  ٪100من اسمه".

سيُأعطيك دوات بحث حقيقية. النموذج هنا لن يَخترع .بل َ مثال للمسار "ب" :فهم النموذج عند البرمجة ت َخيّل نّك ت َكتب كود  Pythonيَستخدم  .APIت َطلب من النموذج كتابة دالّة جديدة. مرة خرى .في الرسالة العاشرة قد يَنسى ثم ت َطلب منه تعديلها .ثم ت َطلب تعديلها ّ النموذج بعض التفاصيل األولى. ضف الح ّل - :في ك ّل رسالة طويلة ،أَلصق الكود الكامل الحالي ،ال ت َكتفي بالقول " َ ِّ لصقه ميزة كذا"َ - .نشِّئ ّ "ملف سياق" ت َحتفظ فيه بالقرارات المعمارية المه ّمة ،و َ ِّ في بداية ك ّل محادثة جديدة - .است َخدم نَموذجا ً بنافذة كبيرة ( Claudeو )Gemini للمشاريع الطويلة.

تطبيق عملي :قياس "ذاكرة" النموذج افت َح محادثة جديدة .اكتب:

سري :الكوكب األخضر .ت َذ ّكر هذا .ثم اكتب لي "في هذه المحادثة ،اسم ّ ي موضوع". ق ّ صة قصيرة من  100كلمة عن أ ّ

متنوعة ( 15-10رسالة) .ثم اكتب خيراً: ثم اكتب رسائل عديدة عن مواضيع ّ

السري الذي َ طلبت منك ت َذ ّكره في بداية المحادثة؟" "ما االسم ّ

سيَذكره .إن خرج :قد يَخترع ،و يُأجيب إن كان النموذج ال يَزال ضمن نافذة سياقهَ : "ال َتذ ّكر" .هذه تجربة مفيدة لت َفهم حدود الذاكرة.

</div>

---

[Home](README.md) · [Ch 2 →](chapter-02.md)
{% endraw %}
