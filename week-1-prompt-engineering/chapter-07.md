# الفصل السابع · Chapter 7

{% raw %}

**إدارة السياق الطويل والمستندات**  
*Managing Long Context and Large Documents*

> LLM4Yemen · Track A+B · Week 1 · Prompt Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

Exercise 1 (Beginner(: count Tokens in a long document. Take an Arabic Wikipedia article (5,000–8,000 words). Use a Tokenizer to count Tokens. Record the result. Output: a count with an estimate of which models can hold it. Success criterion: you can estimate what each model accommodates.

Exercise 2 (Beginner): test "Lost in the Middle." Take a long text (3,000–5,000 words), insert a specific fact in its middle )e.g., a secret sentence). Paste into the model and ask: "What is the secret sentence in this text?" Compare with the same experiment placing the fact at the start. Output: a careful comparison. Success criterion: you observe that the model may fail to find it in the middle. Exercise 3 (Intermediate): build Map-Reduce for an extraction task. Pick a long scholarly article. Chunk it into 4 parts. Have the model extract "technical terms" from each part. Then combine, deduplicating. Output: a clean term list. Success criterion: a complete, duplicate-free list. Exercise 4 (Intermediate): decide when a big window justifies its cost. Pick 3 scenarios in your work. For each, evaluate: do I need 200K Tokens? Or will 32K with chunking suffice? Compute the cost difference.

Output: a decision document for 3 scenarios. Success criterion: a logical decision at reasonable cost. Exercise 5 (Challenge(: analyze a 50-page document with Map-Reduce. Pick a long report )e.g., a UN Yemen report — freely downloadable). Execute the full Map-Reduce. Produce a final 1,000-word analytical report. Output:

a complete analytical document + process documentation. Success criterion: the final analysis is usable for a decision or article. Hint: this exercise can take 2–3 hours. Don't rush.

Solution Key Exercise 1: a 5,000-word Arabic Wikipedia article ≈ 10,000– 12,000 Tokens. Easily fits any modern model. Exercise 2: in 70–80% of cases, the model finds the fact. In 20–30%, it fails — especially deep in the middle, or if the secret sentence's style matches the surrounding text.

Exercise 3: Map-Reduce yields a list 30–50% more accurate than Zero-shot on the entire text, especially for rare terms. Exercise 4: a sample decision matrix: - "Monthly summary of customer reports" (200 pages(: chunking + 32K Tokens (3× cheaper). - "Search a single legal report once": 200K Tokens (one-time cost is reasonable). - "A permanent Q&A system on customer documents": RAG )we'll build it in Week 3). Exercise 5: the final report should contain: an executive summary, 5 main ideas, recommendations. You can publish this on LinkedIn as your first work in document analysis.

Self-Assessment ☐ Do I understand why a big window doesn't automatically mean better quality? ☐ Can I explain Map-Reduce to a colleague in 3 sentences? ☐ Do I know when to chunk and when to use the whole window? ☐ Do I appreciate "Lost in the Middle" even in advanced

models? ☐ Do I have a sense of when I'll need RAG (Week 3(? Chapter Capstone Pick an important long document for you (40–100 pages: a thesis, government report, employment contract, short book). Execute Map-Reduce analysis. Produce: an executive summary )300 words), a textual mind map, 10 questions worth answering. Save it all in prompts/long-documentanalyzer.md.

Review Questions 1. Why might even a 1M-Token model fail at deep analysis of a 500-page book? 2. What's the practical difference between Map-Reduce and RAG for handling large documents? 3. When is "answering from immediate context" better than "answering from general knowledge"?

Chapter 8: Prompts for Translation and Arabic Academic Writing ۡ ض َو ﴿ت ِّ س ٰ َم ٰ َو َّ َو ِّم ۡن َءا ٰيَ ِّت ِّهۦ خ َۡل ُأق ٱل ٖ َف َ ۡل ِّسنَ ِّت ُأك ۡم َو َ ۡل ٰ َو ِّن ُأك ۡۚم ِّإ َّن ِّفي ٰذَلِّكَ َأل ٓ ٰي ِّ ت َو ۡٱأل َ ۡر ٱخ ِّت ٰلَ ُأ َِّ﴾لّ ۡل ٰعَ ِّل ِّمين "And among His signs is the creation of the heavens and the earth, and the diversity of your tongues and colors. Indeed, in that are signs for those of knowledge."

Why a Whole Chapter on Arabic? You operate in a bilingual market. Your Gulf client writes to you in Arabic. Your Upwork client writes to you in English. You translate between two worlds. And in this niche, you can outperform non-Arab competitors because you know the language from the inside, you know its subtleties, you know its dialects.

Language models know Arabic, yes, but not the way native speakers do. They fall short on: - Differences between dialects (Yemeni vs. Gulf vs. Egyptian(. - Modern technical terms in Arabic. - Formal Arabic register vs. friendly register. Constructing Arabic academic sentences )which differ from English in length and detail). Your role: to be the smart editor who takes the model's output and lifts it to a professional standard.

Arabic-English Translation Challenges Challenge 1: sentence-length disparity. A 30-word Arabic sentence may translate into two or three English sentences. Or vice versa: a terse English sentence needs expansion in Arabic to be understood. Challenge 2: terms without direct equivalents. Words like "( "ت َكافلtakaful(, "( "بركةbaraka), "عرف ') " ُأurf) — how do you translate them into English without losing meaning? And the reverse: "Diversity, Equity, Inclusion" — how do you render this in Arabic without sounding flat and literal?

Challenge 3: register. Is the text formal, business, casual, or academic? Each calls for a different tone. Challenge 4: idiom. "Break a leg" doesn't translate literally; you find an Arabic equivalent (" "موفَّق/ ")"بالتَّوفيق.

Register Matching Register is the key to professional translation. The model without direction picks a default register that may not fit. The five common types: 1. Formal:

governmental correspondence, contracts, scholarly papers. Example: "The company has the honor to inform you..." 2. Business: professional but not overwrought. Example: "We would like to update you on the latest project progress..." 3. Conversational: close to spoken. Example: "Let me explain quickly..."

4. Academic: precise, with technical terms, source-backed. Example: "The findings reveal a statistically significant correlation..." 5. Dialect: Yemeni, Gulf, Egyptian, Levantine. Each requires specific understanding. How do you ask the model for register? Clearly:

Translate the following text into English with a ]w Target audience: department managers at tech compan

Preserve meaning while adapting examples for a Gulf Track A Example — Dialect Adaptation A Yemeni client in Sanaa asks you to translate an ad post into English for a U.S. audience. The original:

" ت َوصل َمطعمنا الجديد بطلباتكم خالل. السالم عليكم،زبائننا األَوفياء على البركة َ . اطلبوا اآلن واست َلموا قهوة َم ّجانية.نصف ساعة."

Bad (literal( translation:

"Our loyal customers, peace be upon you. Our new restaurant connects to your orders within half an hour. Order now and receive free coffee. Upon the blessing."

Professional )audience-adapted) translation:

"Hey there, food lovers! 👋 Our new restaurant delivers fresh orders to your door in under 30 minutes. Order now and get a free coffee on the house. ☕"

What changed? Register became conversational and warm rather than formal. Religious greetings became culturally equivalent expressions. Emoji added because the U.S. audience expects them. How does the model write this? With a precise prompt:

Translate this advertising post into English for a (20-35). Tone: warm, casual, commercial.

- Replace Islamic greetings with greetings common i - Add 1-2 contextually appropriate emojis. - Don't exceed 50 English words. - Original text: "]text here["

Arabic Academic Writing Academic Arabic has special conventions: 1. Long, complex sentences are more acceptable than in academic English. 2. Use of the passive voice is more common ("ت َم إجراء الدراسة..." rather than "We conducted the study..."(. 3. Bilingual term gloss at first mention: "النَّماذج اللُأغويّة الكبيرة (Large Language Models, LLMs)." 4. Citations and references in standard styles )APA, Harvard, Chicago). A sample academic prompt:

>role< You are a university research-methods professor in >/role<

>task< Write an Abstract for a university research paper i Length: 250 words. >/task<

>paper_topic< Title: "The impact of AI applications on communicat among Yemeni university students." >/paper_topic<

>structure< The abstract has 4 paragraph-sentences: 1. General framework and problem (60 words( 2. Methodology used (60 words) 3. Main findings (70 words) 4. Practical importance )60 words) >/structure<

>style< - Use the passive voice where appropriate - Use English terms in parentheses at first mention - Avoid first-person pronouns - Don't use journalistic phrasing or exaggeration >/style< Result: an abstract ready for publication after light review.

Building an Academic Paragraph Each Arabic academic paragraph follows a pattern: 1. Topic sentence that presents the idea. 2. 2–4 supporting sentences with examples and evidence. 3. Closing sentence that bridges to the next paragraph. A prompt for building an academic paragraph: Build an academic Arabic paragraph (130-150 words) ]the main idea[

Follow the structure: - Topic sentence presenting the idea - Three detail sentences with concrete examples - Closing sentence opening the next paragraph

Use at least two Arabic-English term pairs in the f "( العربيةEnglish(".

Common Failure Modes and Fixes Failure 1: the model uses "translation-textbook language" — stiff and unnatural. Fix: provide examples from texts you write yourself. )Fewshot) Failure 2: modern technical terms have no recognized equivalent. Fix: state explicitly: "If no recognized Arabic equivalent exists, use the English term in Latin script within the Arabic text, with a brief gloss at first mention."

Failure 3: the English translation feels "non-American," as if written by non-native speakers. Fix: specify the style: "American English, conversational, contractions allowed (it's, don't, etc.), avoid formal British constructions." Failure 4: poetry or literature loses its soul in translation. Fix: don't request literal translation. Request "Adaptation" or poetic translation. "Translate this Arabic poem freely, preserving the emotional tone over the literal meaning."

Track B Example — App Localization You're building an Arabic app and want to translate the UI into English. The model can do this, but the trap: app buttons need a specific tone (clear, short, action-oriented). Structured prompt: >task<

Translate mobile app UI strings from Arabic to Engl >/task< >style_guide< - Tone: clear, direct, action-oriented - Button length: 1-3 English words - Verbs in imperative form - No icons, no emoji >/style_guide<

>glossary< - "َفظ " → "حSave" - "" → "إلغاءCancel" َ" → "Confirm" - "ت كيد >/glossary<

>input< 1. Button: "َّغييرات َفظ الت "ح 2. Button: "ّة "إلغاء العملي َ َنت 3. Message: "َذف؟ ّد من رغبتك في الح َ ك مت "هل أ َ" 4. Heading: "ّتفاصيل الحساب الشَّخصي >/input<

Result: a list of consistent translations following a specific Style Guide. This is how big companies operate.

Hands-On Practice: Translate 500 Words in Different Tones Pick an Arabic 500-word passage (e.g., a book introduction(. Translate into English in three tones: 1. Formal academic (for a scholarly journal). 2. Professional business (for a company website). 3. Engaging journalistic )for a blog). Compare results. This drill shows the power of "tone" as a variable.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين عملية
 تمرين ( ١مبتدئ) :قُأس  Tokensفي وثيقة طويلةُ .أخذ َمقاالً عربيا ً من ويكيبيديا س ّجل ( 5000-8000كلمة) .استخدِّم  Tokenizerلقياس عدد الـ َ .Tokens النَّتيجة. الناتج :قياس َمع ت َوقّع كم نموذج يَستوعبه .معيار النجاح :ت َستطيع ت َقدير ما يَستوعبه ك ّل نموذج. صا ً طويالً (5000-3000 تمرين ( ٢مبتدئ) :اخت َبر "الضَّائع في الوسط"ُ .أخذ نَ ّ النص في لصق ّ كلمة)َ ،دخل معلومة محدّدة في َوسطه (مثالً جملة ّ سرية)ِّ َ . النص؟" قارن بنفس التَّجربة لكن السرية في هذا النموذج ،واسأل" :ما الجملة ّ ّ المعلومة في البداية. الناتج :مقارنة دقيقة .معيار النجاح :ت َالحظ ّن النموذج قد يَفشل في ا يجاد في الوسط. ابن  Map-Reduceل َمه ّمة استخراج .اخت َر َمقاالً علميّا ً تمرين ( ٣متو ّ سط)ِّ : طويالً .قَ ّ طعه إلى  4جزاء .اطلب من النموذج استخراج "ال ُأمصطلحات الفنّية" من المكرر. ك ّل جزء .ثم اجمعها و َزل َّ

الناتج :قائمة ُأمصطلحات نَظيفة .معيار النجاح :قائمة كاملة بال ت َكرار. ّ َستحق النَّافذة الكبيرة الكلفة .اخت َر  3سيناريوهات سط)َ :حدّد متى ت تمرين ( ٤متو ّ في ع َملك .قَيّم لك ّل سيناريو :هل َحتاج 200K Token؟ م ت َكفيني  32Kمع ت َقطيع؟ احسب فرق الكلفة. الناتج :مستند قرار لـ  3سيناريوهات .معيار النجاح :قَرار َمنطقي ب ُأكلفة معقولة. تمرين ( ٥تح ّدٍّ)َ :حلّل وثيقة  50صفحة بـ  .Map-Reduceاخت َر تقريرا ً طويالً (مثالً تقرير األُأمم المتّحدة عن اليمن ،يُأمكن تنزيله م ّجاناً) .نَفّذ خطوات -Map Reduceبالكاملَ .نتِّج تقريرا ً ت َحليليا ً نهائيا ً من  1000كلمة. ي كامل  +ت َوثيق للعملية .معيار النجاح :التَّحليل النهائي يَنفع الناتج :مستند ت َحليل ّ التّخاذ قرار و لكتابة مقال. تلميح :قد يَستغرق هذا التمرين  3-2ساعات .ال ت َستعجل.

مفتاح الح ّل التمرين  :١مقال ويكيبيديا  5000كلمة عربية ≈ .Token 12,000-10,000 ي نَموذج حديث بسهولة. يَستوعبه َ ّ

التمرين  :٢في  ٪80-70من الحاالت ،النموذج يَجد المعلومة .في  ٪30-20يَفشل، النص مت َجانسا ً (ال يَختلف ُأسلوب الوسط و إن كان ّ خا ّ صة إن كانت في عمق َ السرية عن السياق). الجملة ّ التمرين  Map-Reduce :٣يَنتج قائمة َ ّ دق بـ  ٪50-30مقارنة بـ Zero-shot صة في ال ُأمصطلحات النادرة. على ّ النص كامالً ،خا ّ التمرين  :٤نَموذج للقَرار" - :ت َلخيص شَهري لتقارير عمالء" ( 200صفحة): لمرة": ت َقطيع َ ( 32K Token +رخص بـ " - .)×3بَحث في تقرير قانوني واحد ّ المرة معقولة)" - .نظام دائم لألَسئلة على وثائق العميل": ( 200K Tokenالكلفة ّ سنبنيه في األُأسبوع .)3 َ ( RAG التمرين  :٥التَّقرير النهائي يَجب ن يَحوي :مل ّخص تنفيذيَ 5 ،فكار رئيسيّة، توصيات .ت َستطيع نَشره على لينكد إن كأ َ ّول عمل لك في ت َحليل المستندات.

تقييم ذاتي ☐ هل َفهم لماذا النَّافذة الكبيرة ال ت َعني تلقائيا ً جودة َفضل؟ ☐ هل َستطيع شرح  Map-Reduceلزَ ميل في ُ 3أج َمل؟ ☐ هل َعرف متى َستخدم ت َقطيعا ً ومتى َستخدم النَّافذة كلَّها؟ َطورة؟ الوسط" حتى في النَّماذج المت ّ ☐ هل ُأدرك َمحدوديّة "الضَّائع في َ سأست َخدم ( RAGاألُأسبوع الثالث)؟ ☐ هل عندي ت َوقّع لمتى َ

مشروع الفصل اخت َر مستندا ً طويالً ( 100-40صفحة) مه ّما ً لك (بَحث ،تقرير حكومي ،عقد عمل، كتاب قصير) .نَفّذ ت َحليالً بـ َ .Map-Reduceنتج :مل ّخص تنفيذي ( 300كلمة)، ّ ستحق المستند ا جابة عنها. خَريطة األَفكار ( Mind Mapن ّ صي)َ 10 ،سئلة يَ احفظ ك ّل ذلك في -prompts/long-document .analyzer.md

أَسئلة المراجعة .1لماذا حتى نَموذج بنافذة  1M Tokenقد يَفشل في ت َحليل عميق لكتاب من 500صفحة؟ .2ما الفرق العملي بين  Map-Reduceو  RAGفي َمعالجة الوثائق الكبيرة؟ َ .3متى ت َكون "ا جابة من السياق المباشر" َفضل من "ا جابة من المعرفة العامة" للنموذج؟

الفصل الثامن :األَوامر للترجمة والكتابة األَكاديمية بالعربيّة ض َو ۡ ت س ٰ َم ٰ َو ِّ ﴿و ِّم ۡن َءا ٰيَ ِّت ِّهۦ خ َۡل ُأق ٱل َّ ف َ ۡل ِّسنَ ِّت ُأك ۡم َو َ ۡل ٰ َو ِّن ُأك ۡۚم ِّإ َّن ِّفي ٰذَلِّكَ َأل ٓ ٰيَ ٖ ت َو ۡٱأل َ ۡر ِّ ٱخ ِّت ٰلَ ُأ َ ِّلّ ۡل ٰعَ ِّل ِّمينَ ﴾

لماذا فص ٌل كام ٌل للعربيّة؟ ي اللُأغة .عميلك في الخليج يَكتب لك بالعربيّة .عميلك على َنت ت َعمل في سو ٍ ق ثُأنائ ّ Upworkيَكتب لك با نجليزيّةَ .نت ت َترجم بَين العالَ َمين .وفي هذا الموضع تفوق على المنافسين غير العرب ألنّك ت َعرف اللُأغة من الداخل، ت َحديداً ،يُمكنك أن ت َ ّ ت َعرف فروقها الدقيقة ،ت َعرف لهجاتها. النماذج اللُأغوية ت َعرف العربيّة ،نعم ،لكنّها ال ت َعرفها كأَهلها .عندها ت َقصير في- : ي) - .ال ُأمصطلحات التَّقنيّة ي مقابل مصر ّ ي مقابل خليج ّ الفروق بين اللهجات (يَمن ّ الرسميّة العربية مقابل النَّبرة الودودة - .بناء الجمل الحديثة بالعربيّة - .النَّبرة َّ األَكاديميّة العربيّة (التي ت َختلف عن ا نجليزية في طولها وت َفصيلها). دورك :ن ت َكون ال ُم َح ِ ّرر الذَّكي الذي يَأخذ ناتج النموذج ويَرفعه إلى مستوى ي. احتراف ّ

تَحدّيات الترجمة العربيّة-اإلنجليزيّة التَّحدّي األ َ ّول :الفرق في طول الجملة .الجملة العربيّة قد ت َكون من  30كلمة، تُأت َر َجم إلى جملت َين و ثالث با نجليزيّةَ .و العكس :جملة إنجليزية ُأمختصرة ت َحتاج إلى ت َوسيع بالعربيّة لت َكون مفهومة. التَّحدّي الثاني :المصطلحات بدون ُمقابل مباشر .كلمة مثل "ت َكافل" و "بركة" و عرف" — كيف تُأترجمها با نجليزيّة بدون فقدان معناها؟ كذلك بالعكس: " ُأ " — "Diversity, Equity, Inclusionكيف تُأترجمها بالعربيّة بدون ن ت َبدو َحرفيّة باهتة؟ ي؟ التَّحدّي الثالث :النَّبرة ( .)Registerهل ّ ي ،تجار ّ ي ،كاديم ّ ي ،عام ّ النص رسم ّ ك ٌّل منها يَتطلّب ُأسلوبا ً مختلفاً. التَّحدّي الرابع :اإليديوم (األَمثلة الشَّعبيّة) "Break a leg" .با نجليزية ال تُأت َر َجم َحرفيّاً ،بل ب َما يُأكافئها بالعربيّة ("بالتَّوفيق" و "موفَّق").

َمطابقة النَّبرة ()Register Matching النَّبرة هي مفتاح الترجمة االحترافيّة .النموذج بدون توجيه يَختار نَبرة افتراضيّة قد ال تُأناسب السياق.

األَنواع الخمس الشائعة: .1رسميّة ( :)Formalتُأست َخدَم في المراسالت الحكوميّة ،العقود ،األَوراق َتشرف الشركة بإبالغكم"... العلميّة .مثال" :ت ّ .2تجاريّة ( :)Businessمهنيّة لكن ليست مت َكلّفة .مثال" :نَود إطالعكم على آخر مستجدّات المشروع"... .3محادثة ( :)Conversationalقريبة من المنطوق .مثال" :خَلّيني َشرح لك بسرعة"... .4أَكاديميّة ( :)Academicدقيقة ،بمصطلحات فنّيّة ،مدعومة بمصادر. مثال" :ت َكشف نتائج الدراسة عن ارتباط ذي داللة إحصائية"... ي .ك ٌّل منها يَتطلّب فهما ً ي ،مصر ّ ي ،شام ّ ي ،خليج ّ .5لهجيّة ( :)Dialectيَمن ّ صاً. خا ّ كيف تَطلب النَّبرة من النموذج؟ بِّوضوح:

َبرة [تجارّ ترجم النصّ التالي إلى اإلنجليزّ ية دافئة] ية بن َهَ ّة في دبي َقسام في شركات تقني دف :مدراء أ الجمهور المست

ِّظ على المعنى مع َ َمريكيّ. تكييف األَمثلة لسياق خليجيّ-أ حاف

مثال على تَكييف اللَّهجة (المسار "أ") ي في صنعاء يَطلب منك ت َرجمة منشور إعالني إلى ا نجليزيّة لجمهور عميل يَمن ّ النص األَصلي: ي. ّ َمريك ّ

"زبائننا األَوفياء ،السالم عليكم .ت َوصل َمطعمنا الجديد بطلباتكم خالل على البركة". نصف ساعة .اطلبوا اآلن واست َلموا قهوة َم ّجانيةَ .

ترجمة سيّئة ( َحرفيّة):

"Our loyal customers, peace be upon you. Our new .restaurant connects to your orders within half an hour ".Order now and receive free coffee. Upon the blessing

ترجمة احترافيّة ( َمعَدَّلة للجمهور):

"Hey there, food lovers! 👋 Our new restaurant delivers fresh orders to your door in under 30 minutes. Order "☕ .now and get a free coffee on the house

َحولت إلى ت َعابير ما الذي ت َغيّر؟ النَّبرة ت َجاريّة دافئة ال رسميّة .التَّعابير الدينيّة ت ّ ثقافيّة ُأمكافئة .ا يموجي ُأضيفت أل َ ّن الجمهور األَمريكي يَتوقّعها. كيف يَكتب النموذج هذا؟ بأَمر دقيق:

َ ترجم هذا المنشور اإلعالني إلى اإلنجليزّ ية لجمهور أمريكيّ ية ،تجارّ َفوّ ية. َّبرة :ودودة ،ع ( 20-35سنة) .الن

َحيات شائعة في السوق األَمر ّة بت َّحيات اإلسالمي ِّل الت َبد استِّف  2-1إيموجي ُ َين للسياق. مناسب َض أ ال َتتجاوز  50كلمة باإلنجليزّ ية. النصّ األَصلي:"[النصّ هنا]"

الكتابة األَكاديميّة بالعربيّة صة: الكتابة األَكاديميّة العربيّة لها قواعد خا ّ .1الجمل الطويلة المعقَّدة كثر قبوالً من ا نجليزيّة األَكاديميّة. جريَت الدراسة "...بدالً من .2استخدام المبني للمجهول كثر شيوعا ً (" ُأ ِّ ّ جرينا.)"... "نَحن َ َ واإلنجليزي في َ ّول ذِّكر" :النَّماذج اللُأغويّة العربي .3المصطلحات بال َحرفَين ّ ّ الكبيرة (.")Large Language Models, LLMs .4االقتباسات والمراجع تُأكت َب بصيغة معروفة (،APA، Harvard .)Chicago أَمر أ َ كاديمي نَموذجي: ّ

<>role ُ بحث جامعيَّ ، ّة َ ُستاذ َ اللغة العرب تعمل في قسم منهجي َنت أ أ <>role/

<>task اكتب ُ ً (ِّ )Abstract ّة ّة األَكاديمي َحث جامعيّ بالعربي لب ملخّصا طول الملخّص 250 :كلمة. <>task/

<>paper_topic َّ َثر َ الذكاء االصطناعيّ على َ مهارا تطبيقات َحث" :أ ُنوان الب ع َّواصل لدى طّ ّة". َمني الب الجامعات الي الت <>paper_topic/

<>structure الملخّص َ َل-فقرات: ُم يحوي  4ج ّ والمشكلة ( 60كلمة) .1اإلطار العام َخَ دمة ( 60كلمة) ُست ّة الم َنهجي .2الم ّة ( 70كلمة) َّئيسي َّتائج الر .3الن ّة ( 60كلمة) ّة العملي .4األَهمي <>structure/

<>style ِّم المبنيّ للمجهول حيث ُ يناسب استخدُصطلحات اإلنجليزّ ِّكر ّل ذ َو َوسَين عند أ ية بين ق ِّل الم َعم استُ ّ َناَ ، َنحن) ِّم (أ تكل َمائر الم ّب ض تجن ِّم َ ال َّة أو ُ مبالغات تعابير صحفي َخد تست <>style/

النَّتيجة :مل ّخص جاهز للنَّشر بعد مراجعة بسيطة.

بناء الفقرة األَكاديميّة كل فقرة في الكتابة األَكاديميّة العربيّة ت َتبع نَمطاً: .1جملة افتتاحية ت َطرح ال ِّفكرة. ُ 2-4 .2ج َمل تَفصيليّة ت َشرحها بأَمثلة و َدلّة. .3جملة ختاميّة ت َربط بالفقرة التالية. أَمر لبناء فقرة أَكاديميّة: ّة ( 150-130كلمة) عن: ّة بالعربي َكاديمي ابنِّ فقرة أ ّة] َّئيسي ِّكرة الر [الف َّ اتبع البنية: ّة َ ِّكرة تطرح الف جملة افتتاحيَل َ ّة ب َمثلة محسوسة تفصيلي ُم ثالث جّة َ تفتح الباب لما َ يلي جملة ختاميّ َ َّ َّ ين-إنجليزيين َين عربي مصطلح ِّم على األَقل استخد بصيغة "العربية (.")English

َمواطن الفشل الشائعة و ِعالجها فشل  :١النموذج يَستخدم لُغة "كتب الترجمة" — جامدة وغير طبيعيّة. عطه َمثلة من نُأصوص ت َكتبها َنت بنفسك)Few-shot( . ال ِعالجِّ َ : فشل  :٢ال ُمصطلحات التَّقنيّة الحديثة ال تَجد لها ُمقابالً. ي ال ِعالج :قُأل َ صراحة "إن لم ت َجد ُأمقابالً عربيا ً معتمداً ،استخدِّم ال ُأمصطلح ا نجليز ّ يَ ،مع شَرح موجز عند َ ّول ذِّكر". ب َحرفَيه ( )Latin scriptفي ّ النص العرب ّ فشل  :٣التَّرجمة اإلنجليزيّة تَبدو "غير أَمريكيّة" ،وكأَنّها ُكتِبت من غير الناطقين. ال ِعالجَ :حدّد األُأسلوب,American English, conversational" : contractions allowed )it's, don't, etc.(, avoid formal British ".constructions شِعر أو األَدب تَفقد روحها. فشل  :٤ترجمة ال ّ ال ِعالج :ال ت َطلب ترجمة َحرفيّة .اطلب "( "Adaptationت َكييفاً)َ ،و ترجمة شَعريّةTranslate this Arabic poem freely, preserving the" . ".emotional tone over the literal meaning

مثال للمسار "ب" — توطين تطبيق ت َبني ت َطبيقا ً عربيّاً ،ت َريد ترجمة الواجهة إلى ا نجليزيّة .النموذج يُأمكنه ن يَفعل هذا ،ولكن الف ّخَ :زرار التَّطبيق ت َحتاج إلى نَبرة محدّدة (واضحة ،قصيرة ،فعليّة). أَمر َمهيكَل: <>task

ترجم ُ نصوص واجهة َ ّة إلى اإلنجليز تطبيق  Mobileمن العربي <>task/

<>style_guide َنبرةclear, direct, action-oriented : ّر 3-1 :كلمات باإلنجليزّ ية طول الز األَفعال في صيغة األَمر ()Imperativeَيقونات ،ال إيموجي ال أ<>style_guide/

<>glossary َفظ" → ""Save "ح" -إلغاء" → ""Cancel "َت كيد" → ""Confirm <>glossary/

<>input َّغييرات" َفظ الت ِّر" :ح .1ز ّة" ِّر" :إلغاء العملي .2ز َنت ُ َذف؟" ّد من رغبتك في الح َ ك مت .3رسالة" :هل أ ُنوانَ" : تفاصيل الحساب الشَّخصيّ" .4ع <>input/ النَّتيجة :قائمة ترجمات ُأمتّسقة َوفق ُ Style Guideأم َحدَّد .هكذا ت َعمل ال َّ شركات الكبرى.

تطبيق عملي :ترجمة  500كلمة بنَبرات ُمختلفة اخت َر فقرة عربيّة ( 500كلمة ،مثالً مقدّمة كتاب) .ت َرجمها إلى ا نجليزيّة بثالث نَبراتَ .1 :كاديميّة َرسميّة ( ِّل َمجلّة ِّعلميّة) .2 .تجاريّة احترافيّة ( ِّل َموقع شركة).3 . دونة). صحفيّة جذّابة ( ِّل َم ّ قوة "النَّبرة" كَمتغ ِّيّر. قارن النَّتائج .هذا التَّمرين يُأريك ّ

</div>

---

[← Ch 6](chapter-06.md) · [Home](README.md) · [Ch 8 →](chapter-08.md)
{% endraw %}
