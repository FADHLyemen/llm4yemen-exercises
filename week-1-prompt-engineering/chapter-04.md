# الفصل الرابع · Chapter 4

{% raw %}

**تقنيات أساسيّة — Zero-shot و Few-shot**  
*Foundational Techniques — Zero-shot, Few-shot*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner): use Zero-shot to classify 5 local Yemeni news headlines. Write the prompt, feed in the headlines, get the classifications. Output: 5 classifications. Success criterion: at least 4/5 correct. Exercise 2 (Beginner): use CoT to solve a math problem: "If my salary is 80,000 Yemeni rial and the exchange rate is 530 per dollar, and I save 15% monthly, how much will I save in dollars in a year?" Use "Think step by step." Output: a worked solution with the final answer. Success criterion: you can verify each step. Exercise 3 (Intermediate(: build a Few-shot for classifying customer messages. Provide 4 examples of customer messages with their classifications (Complaint / Inquiry / New Order / Praise). Then ask the model to classify 3 new ones. Output: a list of 3 messages with classifications. Success criterion: 3/3 correct.

Exercise 4 (Intermediate): compare Zero-shot vs. Few-shot for a creative task. Write 5 product titles via Zero-shot, then 5 via Few-shot (giving the model 3 style examples). Compare quality. Output: 10 titles + your analysis of the differences. Success criterion: you can identify when Few-shot wins and when it doesn't matter much. Exercise 5 )Challenge): combine all three techniques. Take a complex task: "Analyze a customer's purchase invoice and give recommendations." Steps: 1. Use CoT to reason about what kinds of information are needed. 2. Use Few-shot by giving 3 examples of past analyses. 3. Run the final analysis with Zero-shot on new data. Output: a complete analysis with notes on your technique choices. Success criterion: you can explain why you used each technique at each stage.

Hint: you may use a chain of conversations rather than a single prompt. That's normal in complex tasks.

Solution Key Exercise 1: classification usually succeeds with Zero-shot. If a headline fails, the cause is usually the headline's own ambiguity. Exercise 2: model solution: 1. Monthly salary in rial: 80,000 2. Savings rate: 15% → 80,000 × 0.15 = 12,000 rial monthly 3. Annual savings in rial: 12,000 × 12 = 144,000 rial 4. Conversion: 144,000 ÷ 530 ≈ $271.7 Exercise 3: a sample Few-shot:

Complaint: "I bought from you a week ago, the devic Inquiry: "Is the product available in blue?"

New Order: "I want to order ten units with the same Praise: "Excellent service, thank you. I'll recomme Exercise 4: Few-shot is clearly better for creative tasks because it imitates style. Zero-shot is fine for general content.

Exercise 5: a good sequence: - Conversation 1 (CoT(: "What information does a customer need from a purchase invoice to make a decision?" - Conversation 2 (Few-shot): "Here are 3 past analyses as templates. Analyze this invoice in the same style." - Conversation 3 )Zero-shot on new data): "Provide the five most important recommendations to the customer."

Self-Assessment ☐ Can I tell when to use Zero-shot vs. Few-shot? ☐ Do I understand why CoT improves accuracy on reasoning tasks? ☐ Do I know that Few-shot examples must be balanced? ☐ Do I realize CoT lengthens prompts and consumes more Tokens? ☐ Can I mix the three techniques in a real-world scenario?

Chapter Capstone Build a sentiment classifier for Arabic tweets using Fewshot. Steps: 1. Collect 10 real tweets from Twitter/X. 2.

Manually classify them: positive, negative, neutral, sarcastic. 3. Build a prompt with 6 examples (balanced across the four classes(. 4. Test the prompt on 4 tweets the model hasn't seen. 5. Measure accuracy )how many it got right). Save

this classifier as prompts/sentiment- classifier-arabic.md. You will add it to your library.

Review Questions 1. Why might Zero-shot fail on classifying local Yemeni text, despite succeeding on general text? 2. What is the practical difference between Few-shot and Fine-tuning, and when do we move from one to the other? 3. Why might CoT be harmful for a creative task like writing poetry?

Chapter 5: Advanced Techniques — Tree-of-Thoughts, ReAct, SelfConsistency ﴿يمٞ ع ِّل َ ﴾وفَ ۡوقَ ُأك ِّّل ذِّي ِّع ۡل ٍم َ "And above every possessor of knowledge is one more knowing."

What Makes a Technique "Advanced"? The three techniques in the previous chapter (Zero-shot, Fewshot, CoT) cover 80% of your daily tasks. This chapter is about the remaining 20%: tasks where the solution space is large, or that require interaction with the outside world, or that demand high reliability where errors are costly. Three techniques we'll study: 1. Tree-of-Thoughts (ToT( — for exploring multiple solution paths. 2. ReAct — for blending

reasoning with action )calling tools). 3. Self-Consistency — for verification by "voting." Plus a fourth: Meta-prompting — prompts that improve other prompts.

Tree-of-Thoughts: A Tree of Ideas Imagine a complex problem: "What is the best university major for me given my skills and the 2026 job market?" Chain-ofThought walks you down a single thinking path. Tree-ofThoughts opens several branches, evaluates each, then picks the best. How does ToT work in practice? Three steps: 1. Branching: ask the model to propose 3–5 different solution paths. 2. Evaluation: ask the model to score each path against specified criteria. 3. Selection: ask it to pick the best and develop it further. Practical example — choosing a major:

I'm a Yemeni high-school senior. Skills: strong Eng I love writing, want to work remotely.

Step 1 — Branch: suggest 4 different majors that mi For each: name, why it fits, what I'd be missing.

Step 2 — Evaluate: score each on: - Remote-work potential (1-5( - Demand 2026-2030 (1-5) - Difficulty in Yemen (1-5) - Effort/return ratio )1-5)

Step 3 — Recommend: pick the best major and give a The model explores the space rather than jumping to the first idea. When to use ToT? - Strategic decisions that don't permit error. - Problems with multiple solutions, each with trade-offs. Project planning.

Drawbacks: - Slow and expensive (more calls). - Overkill for routine tasks.

ReAct: Reasoning + Acting ReAct stands for Reasoning + Acting. The idea: the model doesn't just think; it calls external tools to gather real information and then continues thinking. Common tools: web search, calculator, API calls, reading a file, querying a database. ReAct scenario:

Question: "What's the weather in Taiz right now, an Model (Reasoning(: I need current weather. Model (Action): calls weather_api(city="Taiz")

Tool (Result): "29°C, humidity 60%, wind 12 km/h, c Model (Reasoning): Clear and suitable. Medium humid

Model )Answer): "Yes. Expected to dry in 3-4 hours.

ReAct solves hallucination because the model doesn't invent — it asks real tools. In 2026 practice: ReAct is now in most major tools: ChatGPT with "Browse" - Claude with "Computer Use" and "Web Search" - Gemini integrated with Google - Track B: written manually via libraries like LangChain or AutoGen. How do you write a ReAct prompt? You are a smart assistant who can call tools.

Available tools: search_web(query(, calculator)expr Answer the question below. When you need informatio tool with: TOOL_CALL: >tool_name<)>input<).

Question: "What's the global gold price per ounce n And what's that in Yemeni rial at the current excha The model will use search then calculator and combine the answer.

Self-Consistency: Voting Across Multiple Attempts Imagine asking three doctors for a diagnosis. Two say "infection," one says "allergy." Which do you take? Usually the majority (with reservations(. Self-Consistency applies the same logic to the model. Send the same prompt multiple times )with high temperature), get slightly varied answers, then pick the most frequent. This dramatically improves accuracy on reasoning tasks. Self-Consistency example:

Question: "If a train leaves Sanaa for Aden at 80 k another leaves Aden for Sanaa at 100 km/h, distance in how many hours do they meet?"

Ask the model 5 times with CoT each time.

Collect final answers: ]2 hours, 2 hours, 1.8 hours Most frequent: 2 hours. That's our final answer.

In practice: Track A can do this manually (5 Regenerate clicks). Track B writes a script to repeat the call and pick the most frequent. When does Self-Consistency justify the cost? - Complex math problems. - Important classifications that don't permit errors. - Sensitive decisions. When it doesn't? - Creative writing tasks (variety is desired, not consensus(. - Routine tasks )cost > benefit).

Meta-prompting: Prompts That Improve Prompts The most beautiful technique in this chapter: use the model itself to improve your prompts. The idea is simple: You are an expert prompt engineer. Read the prompt

to elicit a better answer from the model. Return th with a brief note on each change.

Original prompt: "Write me an article about AI." The model will critique and improve:

Improved prompt: "You are a tech writer in Arabic for a non-specialist audience. Write an 800-word article on the impact of AI on the labor market in Arab countries. Structure: introduction, 3 themes, conclusion. Rely on real statistics or state plainly that you're generating numbers for illustration..."

Then take this improved prompt and use it. I use this technique daily.

Combining Techniques in a Single Task Realistic scenario: you're analyzing a business decision ("Should I open a new branch?"(: 1. Meta-prompting: improve your prompt first with the model's help. 2. ReAct: ask the model to search for real market data. 3. ToT: explore 3 scenarios )large opening / small / postpone). 4. CoT: detailed thinking inside each scenario. 5. Self-Consistency: repeat the analysis 3 times and compare. Result: a decision with a depth and awareness rarely achieved manually.

Track A Example — Content Writer You're writing an important article for a Saudi client. You want top quality: 1. Write your draft prompt. 2. Use Meta-prompting: "Improve my prompt to produce a more compelling article." 3. Use ToT: "Suggest 4 angles for this article and evaluate each." 4. Pick the best and write. The client will notice the leap in quality.

Track B Example — Building an AI Application You're building a chatbot for a Yemeni online store: - ReAct is essential — the bot must check inventory, calculate shipping, validate coupons. - Self-Consistency for critical questions

(invoices, prices). - ToT for designing dialogue scenarios before coding.

Hands-On Practice: Meta-prompting on an Old Prompt Take a prompt you wrote in a previous chapter. Show it to the model with: "Improve this prompt and explain each change." Save the new version. This is a useful daily habit.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مبتدئ) :استخدِّم  Zero-shotلت َصنيف َ 5خبار محلّية يَمنية .اكتب األَمرَ ،دخل األَخبار ،احصل على التَّصنيف. الناتج 5 :ت َصنيفات .معيار النجاح 4/5 :صحيحة على األَق ّل. تمرين ( ٢مبتدئ) :استخدِّم  CoTلح ّل مسألة رياضية" :إذا كان راتبي 80,000 سأَدّخر بالدوالر في لاير يمني والصرف  530لكل دوالر ،و َدّخر  ٪15شهرياً ،كم َ سنة؟" استخدِّم "ف ّكر خطوة بخطوة". صل مع ا جابة النهائية .معيار النجاح :ت َستطيع التَّحقّق من ك ّل الناتج :ح ّل مف ّ خطوة. عط َ 4مثلة ابن  Few-shotلت َصنيف رسائل العمالءِّ َ . تمرين ( ٣متو ّ سط)ِّ : لرسائل عمالء مع ت َصنيفها (شَكوى  /استفسار  /طلب جديد  /مدح) .ثم اطلب من النموذج ت َصنيف  3رسائل جديدة. الناتج :قائمة بـ  3رسائل مع ت َصنيفها .معيار النجاح 3/3 :صحيحة. سط) :قارن  Zero-shot vs Few-shotل َم َه ّمة إبداعية .اكتب 5 تمرين ( ٤متو ّ عناوين للمنتج بـ  ،Zero-shotثم  5بـ ( Few-shotبإعطاء النموذج َ 3مثلة ألُأسلوبك) .قارن جودة العناوين.

الناتج 10 :عناوين  +ت َحليلك للفروقات .معيار النجاح :ت َستطيع ت َحديد متى -Few َ shotفضل ومتى ليس مه ّماً. تمرين ( ٥تح ّدٍّ) :مزيج التقنيّات الثالثُ .أخذ َم َه ّمة معقّدة" :حلّل قسيمة شرائية لعميل عط توصيات ".الخطوات: و َ ِّ .1استخدِّم  CoTللتَّفكير في َنواع المعلومات المطلوبة. .2استخدِّم  Few-shotبإعطاء َ 3مثلة لت َحليالت سابقة. َ .3طلق التَّحليل النهائي بـ  Zero-shotعلى بيانات جديدة. الناتج :ت َحليل كامل َمع شَرح اختيارك للتقنيات .معيار النجاح :ت َستطيع شَرح لماذا اخترت ك ّل تقنية في ك ّل مرحلة. ي في تلميح :قد ت َستخدم سلسلة محادثات ( )Chainال َمرا ً واحداً .هذا َمر طبيع ّ المها ّم المعقّدة.

مفتاح الح ّل التمرين  :١التَّصنيف يَنجح غالبا ً مع  .Zero-shotإن فشل في خبر ،السبب عادة ً غموض النص نفسه. التمرين  :٢ح ّل نَموذجي .1 :الراتب الشهري بالريال .2 80,000 :نسبة االدّخار: 12,000 = 0.15 × 80,000 → 15٪لاير شهريّا ً  .3االدّخار السنوي بالريال:

144,000 = 12 × 12,000لاير  .4التَّحويل271.7 = 530 ÷ 144,000 : دوالر تقريبا ً التمرين  Few-shot :٣نَموذجي:

ُريد است ّف .أ ُسبوع ،الجهاز توق َريت منكم منذ أ شَكوى" :اشت ّر باللون األَزرق؟" استفسار" :هل المنتج متوف

ُريد طلب عشر قطع بنفس المواصفات السابقة. طلب جديد" :أ َصدقائي". ً جزيالً .سَُوصي أ مدح" :خدمة ممتازة ،شكرا التمرين َ Few-shot :٤فضل بشكل واضح في المها ّم ا بداعيّة ألنّه يُأحاكي األُأسلوب Zero-shot .جيّد للمحتوى العا ّم. التمرين  :٥التَّسلسل الجيّد - :محادثة " :)CoT( 1ما المعلومات التي يَحتاجها العميل من قسيمة شرائية التّخاذ قرار؟"  -محادثة " :)Few-shot( 2إليك 3 ت َحليالت سابقة َكنَموذجَ .حلّل هذه القسيمة باألُأسلوب نفسه - ".محادثة -Zero( 3 shotعلى البيانات الجديدة)" :قَدّم التَّوصيات الخمس األَه ّم للعميل".

تقييم ذاتي ☐ هل َستطيع ت َحديد متى َستخدم  Zero-shotومتى Few-shot؟ ☐ هل َفهم لماذا  CoTيُأحسّن دقّة المها ّم االستدالليّة؟ ☐ هل َعرف َن األَمثلة في  Few-shotيَجب ن ت َكون مت َوازنة؟

☐ هل ُأدرك َ ّن  CoTتُأطيل األَمر وت َستهلك َ Tokensكثر؟ ☐ هل َستطيع مزج التقنيات الثالث في سيناريو واقعي؟

مشروع الفصل ابن ُمصنّفا ً للمشاعر للتغريدات العربيّة باستخدام  .Few-shotالخطوات .1 :اجمع ِّ صنّفها يدويا ً إلى :إيجابيّة ،سلبيّة ،محايدة، 10تغريدات حقيقية من تويتر َ .X. 2 / ابن َمرا ً بـ َ 6مثلة ( َمت َوازنة بين الفئات األَربع) .4 .اخت َبر األَمر على 4 ساخرةِّ .3 . مرة َصاب). تغريدات لم يَ َرها النموذج .5 .قِّس الدقّة (كم ّ احفظ هذا ال ُأمصنّف في -prompts/sentiment-classifier .arabic.mdستض ّمه إلى مكتبتك.

أَسئلة المراجعة .1لماذا قد يَفشل  Zero-shotفي َم َه ّمة ت َصنيف نصوص يَمنيّة محلّيّة ،رغم نَجاحه في ت َصنيف نصوص عا ّمة؟ .2ما الفرق العملي بين  Few-shotو Fine-tuning؟ ومتى نَنتقل من األ َ ّول إلى الثاني؟ ضارة في َم َه ّمة إبداعية َك ِّكتابة ِّشعر؟ .3لماذا قد ت َكون CoT ّ

الفصل الخامس :تقنيات متَقَ ّدِمة — -Tree-of Thoughts، ReAct، Self-Consistency ع ِّل ٞيم﴾ ﴿وفَ ۡوقَ ُأك ِّّل ذِّي ِّع ۡل ٍم َ َ

ما الذي يَجعل ال ِت ّقنية " ُمتَقَ ّدِمة"؟ ال ِّت ّقنيات الثالث في الفصل السابق ( )Zero-shot، Few-shot، CoTت َكفي لـ 80٪من مها ّمك اليومية .هذا الفصل عن الـ  ٪20المتَبَقّية :المها ّم التي تَكون فيها مساحة الح ّل كبيرة ،أو تَحتاج إلى تفاعل مع العالَم الخارجي ،أو تَتطلّب موثوقية عالية حيث الخطأ مكلف. سنَدرسها — Tree-of-Thoughts )ToT( .1 :الستكشاف عدّة ثالث تقنيات َ مسارات ح ّل — ReAct .2 .ل َمزج التَّفكير مع الفعل (استدعاء َدوات)-Self .3 . — Consistencyللتَّحقّق بطريقة "التَّصويت". ثم ت َقنية رابعة وهي َ — Meta-promptingوامر ت ُأ َحسّن َوامر ُأخرى.

:Tree-of-Thoughtsشَجرة األَفكار صص جامعي لي بَنا ًء على مهاراتي ت َخيّل نّك َمام مسألة معقَّدة" :ما فضل تخ ّ و َوضاع السوق في 2026؟"  Chain-of-Thoughtت َأخذك في ٍ ّ خط واح ٍد من التَّفكيرّ .ما  Tree-of-Thoughtsفت َفتح عدّة فروع ،تُأقَيّم ك ّل فرع ،ثم ت َختار األَفضل. كيف يَعمل  ToTفي الممارسة؟ فرع :اطلب من النموذج ن يَقترح  5-3مسارات ح ّل مختلفة. ثالث خطوات .1 :الت َّ ّ .2التَّقييم :اطلب من النموذج ت َقييم ك ّل مسار بمعايير محدّدة .3 .االختيار :اطلب اختيار األَنسب وت َطويره. صص: مثال عملي — اختيار التَّخ ّ ّ

ّ األخير من الثانوية .مهاراتي :ق َنا طالب يمنيّ في الصف أ ُريد العمل عن ُ بعد. ّ الكتابة ،أ ُحب ّات ،أ متوسّط في الرياضي ّصات جامعية مختلفة قد ّع :اقترح  4تخص َّفر الخطوة  — 1الت يناسبني ،ما َ ّص :اسمه ،لماذا ُ ينقصني فيه. ّ تخص لكل ّ َ ّص بهذه المعايير: تخص ّم كل َي َّقييم :ق الخطوة  — 2الت

إمكانية العمل عن ُبعد ()5-1 الطلب في )5-1( 2030-2026 صعوبة دراسته في اليمن ()5-1 -العائد على الجهد ()5-1

َفضل َ ُول َة أ ّة سَن ِّ خط َعط ّص وأ تخص َر أ َّوصية :اخت الخطوة  — 3الت سيَستكشف الفضاء بَدالً من القَفز إلى ّول فِّكرة. النموذج َ متى تَستخدم ToT؟  -قَرارات استراتيجيّة ال ت َقبل الخطأَ - .مسائل لها حلول متَن ّ َِّوعة لك ٍّل منها َمزايا - .ت َخطيط للمشاريع. عيوب  - :ToTبَطيء وكَلّفته َعلى ( َكثر استدعاءات) - .ال يُأناسب المها ّم الروتينيّة.

:ReActالتَّفكير  +الفعل ReActاختصار لـ ( Reasoning + Actingت َفكير  +فعل) .ال ِّفكرة :النموذج ال يَكتفي بالتَّفكير ،بل يَستدعي أَدوات خارجيّة للحصول على معلومات حقيقيّة ،ثم يُأ َك ّمل ت َفكيره. أَدوات شائعة :بحث ويب ،حاسبة ،استدعاء  ،APIقراءة ملف ،استعالم قاعدة بيانات.

سيناريو :ReAct َستطيع َ السؤال" :ما حالة الطقس اآلن في َ نشر غ ّ ،وهل أ تعز

النموذج (َ ّة. َعرف حالة الطقس الحالي َحتاج أن أ تفكير) :أ النموذج (فعل)َ : َداة ("weather_api)city="Taiz يستدعي أ

األَداة (نتيجة) ،C°29" :رطوبة  ،٪60رياح  ،km/h 12صافٍ"

النموذج (َ ّ صافٍ ومناسب .الرطوبة متوسّطة ،ا تفكير) :الجو النموذج (إجابة)" :نعمُ ، ّع جفا يمكنك نشر غسيلك .المتوق ReActيَح ّل مشكلة ال َهلوسة ّ ألن النموذج ال يَخترع — يَسأل َدوات حقيقية. في الممارسة  ReAct :2026موجود اآلن في معظم األَدوات الكبرى- : ChatGPTبـ " Browse" - Claudeبـ " "Computer Useو "Web Search" - Geminiبتكامله مع جوجل  -المسار "ب" :ت َكتبه يَدويا ً عبر مكتبات مثل  LangChainو .AutoGen كيف تَكتب أَمر ReAct؟

مساعد ذكي َ َنت ُ َدوات. تستطيع استدعاء أ أ األَدوات المتاحة_web)query(، calculator)expression( :

َجِّب على السؤال التالي .عند احتياجك معلومة ،استدع األَ أ ِّ

ُدخل>). بصيغة< :TOOL_CALL :اسم_األَداة>(<الم السؤال" :كم يبلغ سعر الذهب اآلن في السوق العالمي بال

وكم يساوي ذلك بالريال اليمني عند سعر الصرف الحالي؟" سيَستخدم البحث ث ّم الحاسبة ،ويَجمع ا جابة. النموذج َ

:Self-Consistencyالتَّصويت بين عدّة محاوالت سأَلت ثالثة َطباء عن ت َشخيصك .اثنان قاال "التهاب" ،وواحد قال ت َخيّل نّك َ "حسّاسية"َ .يّهما ت َأخذ؟ غالبا ً ت َختار ر ي األَكثرية (مع الت َّ َحفّظ). Self-Consistencyت َ َ طبّق نفس المنطق على النموذج .تُأعطيه نفس السؤال عدّة مرات (مع حرارة عالية) ،ت َحصل على إجابات مت َّنوعة قليالً ،ثم ت َختار األَكثر ّ ت َكراراً .هذا يُأ َحسّن الدقّة في المها ّم االستدالليّة بشكل كبير. مثال على :Self-Consistency

َلق قطار من صنعاء إلى عدن بسرعة  80ك السؤال" :إذا انط وقطار آخر من عدن إلى صنعاء بسرعة  100كم/س ،والمسافة َلتقيان؟" بعد كم ساعة سَي َ نطلب من النموذج  5محاوالت بـ  CoTفي كل واحدة.

َ نجمع اإلجابات النهائية 2[ :ساعة 2 ،ساعة 1.8 ،ساعة2 ، اإلجابة األَكثر َ ً 2 :ساعة .هذه إجابتنا النهائية. تكرارا في الممارسة :للمسار " " ت َستطيع فعل هذا يَدويّا ً ( 5ضغطات على .)Regenerateللمسار "ب" ت َكتب سكريبت يُأك َّرر االستدعاء ويَختار األكثر ت َكراراً. متى تَستحقّ  Self-Consistencyالتَّك ِلفة؟  -مسائل رياضيّة معقّدة - .ت َصنيفات مه ّمة ال ت َقبل الخطأ - .اتّخاذ قرارات حسّاسة. نوع َمطلوب ال ا جماع) - .مها ّم روتينية متى ال تَستحقّ ؟  -مها ّم كتابة إبداعيّة (الت َّ ّ (التَّكلفة ت َفوق الفائدة).

سن أَوامر :Meta-promptingأَوامر ت ُ َح ّ ال ِّت ّقنية األَجمل في هذا الفصل :استخدِّم النموذج نَفسه ليُأ َحسّن َوامرك .ال ِّفكرة بسيطة:

َسّنه ل َنت خبير في هندسة األَوامر .اقرأ األَمر التالي ،وح أ ّ َ ت َسَّن مع شرح موجز لكل َرجع األَمر المح َفضل من النموذج .أ أ األَمر األَصلي: "اكتب لي مقاالً عن الذكاء االصطناعي".

سيَنتقد َمرك ويُأ َحسّنه: النموذج َ األَمر الم َحسَّن" :أَنت كاتب مقاالت تقنيّة باللغة العربيّة لجمهور غير صص .اكتب مقاالً من  800كلمة عن أَثر الذكاء االصطناعي على متخ ّ سوق العمل في الدول العربية .هيكل المقال :مقدّمة 3 ،محاور ،خاتمة. اعتمد على إحصاءات حقيقية أو قُأل صراحةً إنّك ت ُأ َولّد األَرقام للتَّوضيح"...

ثم ت َأخذ هذا األَمر الم َحسَّن ،وت َستخدمه .هذه التَّقنية ذكية جدّا ً و َنا َستخدمها يومياً.

دَمج التقنيات في َم َه ّمة واحدة يَ :نت ت ُأ َحلّل قرارا ً تجاريا ً ("هل َفتح فرعا ً جديداً؟"): سيناريو واقع ّ َ :Meta-prompting .1حسّن َمرك ّوالً بمساعدة النموذج. :ReAct .2اطلب من النموذج البحث عن بيانات سوق حقيقيّة. :ToT .3استكشف  3سيناريوهات (افتتاح كبير  /صغير  /تأجيل). ي في ك ّل سيناريو. :CoT .4ت َفكير تفصيل ّ وقارن. :Self-Consistency .5ك َّرر التَّحليل ّ 3 مرات ِّ النتيجة :قرار بدرجة وعي وعمق نادرة.

مثال للمسار "أ" — كاتبة محتوى ت َكتب مقاالً مه ّما ً لعميل في السعودية .ت َريد َفضل جودة: مسودة األَمر. .1ت َكتب ّ .2ت َستخدم َ " :Meta-promptingحسّن َمري ليُأنتج مقاالً َكثر جذباً". .3ت َستخدم " :ToTاقترح  4زوايا مختلفة لهذا المقال ،وقَيّم ك ّل زاوية". .4ت َختار األَنسب وت َكتب المقال. سيَالحظ القفزة في الجودة. العميل َ

مثال للمسار "ب" — مبرمج تطبيق ذكاء اصطناعي ت َبني روبوت محادثة لمتجر إلكتروني يَمني ReAct - :ضروري — الروبوت يَجب ن يَستع ِّلم عن المخزون ،يَحسب التَّوصيل ،يَتحقّق من الكوبونات-Self - . Consistencyلألسئلة الحرجة (الفواتير ،األَسعار) ToT - .لت َصميم سيناريوهات الحوار قبل البرمجة.

تطبيق عملي Meta-prompting :على أَمر قديم ُأخذ َمرا ً َكت َبته في فصل سابق .اعرضه على النموذج مع طلبَ " :حسّن هذا األَمر، واشرح ك ّل ت َعديل ".احتفظ بالنسخة الجديدة .هذه عادة يَومية مفيدة.

</div>

---

[← Ch 3](chapter-03.md) · [Home](README.md) · [Ch 5 →](chapter-05.md)
{% endraw %}
