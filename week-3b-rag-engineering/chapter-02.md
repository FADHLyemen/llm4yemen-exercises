# الفصل الثاني · Chapter 2

{% raw %}

**البنية الأساسيّة لنظام RAG**  
*RAG Architecture — Five Stages*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 15 min

**Goal:**  run the previous script and observe the output.

**Requirements:**  complete setup from 2.9.

**Task:**  run rag_basic.py on a PDF you have (e.g., a lecture handout, your CV as PDF). Ask five questions, log them with answers. File: notes/ch02-ex1-runlog.md Success test: 
- At least two answers correct against the original. 
- At least one "Not in sources" answer (proof that the system respects boundaries). Hint: start with questions whose answers you already know. Reference: section 2.9.

### Exercise 2 (★) — 20 min

**Goal:**  observe the effect of chunk size on answer quality.

**Requirements:**  chapter code working.

**Task:**  create three versions of chunk_text with size=300, 800, 1500. Run the same five questions on each. Record results. File:

notes/ch02-ex2-chunksize.md rag_basic_300.py, and rag_basic_800.py,

rag_basic_1500.py. Success test: 
- Comparison table of 5 rows × 3 columns. 
- Closing comment in one paragraph: which size produced the best results and why. Hint: after editing, delete the temp Chroma file and rebuild (else you reuse old vectors(. Reference: section 2.4.

### Exercise 3 (★★) — 40 min

**Goal:**  add full-folder reading support.

**Requirements:**  Exercise 1 done.

**Task:**  modify rag_basic.py so that: 1. It reads all *.pdf files in ./docs/. 2. For each chunk, it stores metadata noting filename and page number. 3. When answering, it prints sources with filename and page. File: rag_basic_v2.py Success test: 
- Run on a folder with 3 PDFs. 
- In the answer, "Source: book2.pdf, p. 42" appears. 
- A question about a specific document returns the right filename in sources.

Hint: os.listdir and os.path.join. To know the page, link each chunk to a page_index in chunks as a list of tuples. Reference: sections 2.3 and 2.7.

### Exercise 4 (★★★) — 90 min

**Goal:**  build an interactive CLI for Project 1.

**Requirements:**  Exercise 3 done.

**Task:**  build a complete CLI with: 1. python rag_cli.py ingest ./docs — builds the index, persists Chroma to disk (persist_directory=".chroma"). 2. python rag_cli.py ask "your question" — uses the saved index, prints answer + sources. 3. python rag_cli.py chat — interactive loop, user types, system answers, until exit. 4. Optional --top-k 3 and --model gpt-4o flags.

File: rag_cli.py + requirements.txt + small README.md. Success test: 
- ingest ends with "Indexed N chunks from M files". 
- ask answers in under 3 seconds. 
- chat retains session history (so you can ask short follow-ups(. 
- --top-k actually changes the number of retrieved chunks. Hint:

use For argparse.

persistent Chroma:

chromadb.PersistentClient)path=".chroma"). Reference: entire chapter, especially 2.9.

Self-assessment ☐ I can explain the five stages on a whiteboard without reference. ☐ I can write a simple chunking function in under 10 minutes.

☐ I know that question embedding and chunk embedding must use the same model — this is mandatory. ☐ I know the difference between Ingestion Loop and Query Loop and where each function belongs. ☐ rag_basic.py works for me and gives reasonable answers. And success is from God.

Chapter 3 — Embeddings and How They Work "And He taught Adam the names — all of them." — Quran 2:31

3.1 The magic hidden behind two numbers In the previous chapter, you wrote a single line: embeddings = client.embeddings.create( model="text-embedding-3-small", input=chunks, ).data Then you saw that the system "understood" that "Sana'a" and "Yemen's capital" are semantically similar.

How? This chapter answers. We will not dive into neural-network mathematics; we will build the engineering intuition sufficient for you to choose the right model, evaluate it, and fix its mistakes.

3.2 The core idea: meaning has a place in space Imagine a map. Each city has two coordinates (longitude, latitude(. Sana'a and Taiz are close, but Sana'a and Tokyo are far apart. Embedding does the same, but in space with many dimensions )1,536 or 3,072). Each piece of text gets coordinates in this space, and meaning determines the coordinates. Texts similar in meaning have close vectors. Texts different in meaning have far vectors.

"Closeness" is usually measured by cosine similarity: how aligned the vectors' directions are, regardless of magnitude. It ranges between -1 (opposite( and 1 (perfectly aligned). cosine = (A · B) / (||A|| · ||B||)

cosine ≈ 1.0 → semantically identical cosine ≈ 0.7 → topically related

cosine ≈ 0.0 → unrelated cosine < 0 → opposite meanings )rare)

3.3 How does the model learn this representation? An embedding model is a large neural network trained on millions of text pairs: "these are related" / "these are not." The network learns weights so that: The output vector for a related text is close to that other text's vector. The output vector for an unrelated text is far from it.

After billions of examples, the network finds a magical representation: unnamed axes in high-dimensional space, each axis representing a hidden semantic feature (topic, tone, pronoun, tense, etc.(.

3.4 Embedding model families in 2026 3.4.1 OpenAI text-embedding-3 The most-used family. Two options: small (1,536 dimensions) — very cheap ($0.02/1M tokens), excellent quality for most cases. large (3,072 dimensions) — slightly higher quality, slower, more expensive )$0.13/1M). Good Arabic support. Our experiments show it captures modern standard Arabic smoothly. Dialects and classical Arabic are less precise. Useful

feature:

you can shrink dimensions via the dimensions parameter. With limited compute, ask for 512

dimensions instead of 1,536, gaining speed at modest quality cost.

3.4.2 Cohere embed-multilingual-v3 A model designed multilingual from day one. Supports 100+ languages including Arabic, Persian, and Urdu. Beats OpenAI on mixed texts (Arabic + English in same document( and dialects. Pricing similar to OpenAI, sometimes cheaper.

3.4.3 Multilingual-E5 (open source) A Microsoft Research model. Available on Hugging Face. Comes in sizes: small (110M), base (278M), large (560M). Benefit: completely free, works locally, no API costs. Drawback: needs a decent GPU )or long CPU time). The large model's quality is close to OpenAI text-embedding-3-small but slower.

Use it when: Budget is zero. Data is sensitive and cannot leave your network. You have a GPU server.

3.4.4 Voyage AI Specialized models. voyage-code-3 for code, voyagefinance-2 for finance, voyage-law-2 for law. They beat OpenAI in their domains because they were trained on domainspecific data. If your project is in a specialized domain (law, finance, medicine, code(, Voyage is worth trying.

3.5 Arabic-specific challenges Arabic poses four challenges to embedding models: a. Tashkeel )vocalization). "َب َ  " َكتand " ٌ " ُأكتُأبare the same letters without vocalization but mean different things. Modern models were largely trained on unvocalized text, so they rely on context. The weakness is clear in classical texts.

b. Multiple forms of the same letter. " ا، آ، إ، " are written differently and treated differently. Common solution: unify them before embedding (alif normalization(. c. Dialects. Yemeni and others are far from modern standard Arabic. Models capture only 60–70% of the meaning. d. Root words. A root (k-t-b) yields dozens of words. Good models learn to relate them, but not all.

3.6 How to choose an embedding model 3.6.1 Decision tree Is data sensitive (cannot leave the network)? └─ Yes → Multilingual-E5 locally └─ No

→ continue │ Is the domain specialized )code, law, financ └─ Yes → Voyage in its domain └─ No

→ continue │ Is the content multilingual or dialec └─ Yes → Cohere multilingual-v3 └─ No

→ OpenAI text-embedding-3-sm 3.6.2 Dimensions ↔ quality ↔ cost trade-off Dimensions

Memory size Search speed Retrieval quality very low very fast

-10% low fast -3% 1,536 (default( medium reasonable baseline

3,072 slow only +2% high Rule: don't raise dimensions unless evaluation shows you need to )Chapter 9).

3.7 Hands-on: comparing two models on Arabic text We will compare

text-embedding-3-small and embed-multilingual-v3.0 on a set of Arabic sentences.

Setup pip install openai cohere numpy In .env: OPENAI_API_KEY=sk-... COHERE_API_KEY=...

Code File: embed_compare.py """Compare OpenAI vs Cohere on Arabic semantic simi

import os import numpy as np from openai import OpenAI import cohere from dotenv import load_dotenv

load_dotenv(( oa = OpenAI)(

co = cohere.Client(os.getenv)"COHERE_API_KEY")(

# pairs: (sentence_a, sentence_b, expected_similari pairs = ] (""صنعاء عاصمة اليمن, ""العاصمة اإلدارية لليمن هي صنعاء, "high"), ("ً "القهوة اليمنية مشهورة عالميا, ""البن اليمني يحظى بسمعة دولية, "high"(, )""درست الذكاء االصطناعي, ""أحب أكل السمك, "low"(, )""الحضارة اإلسالمية ساهمت في علم الجبر, ""الخوارزمي عالم رياضيات مسلم, "medium"(, [

def cos)a, b(: a = np.array)a(; b = np.array)b(

return float)a @ b / (np.linalg.norm)a( * np.li def embed_openai(texts(:

r = oa.embeddings.create)model="text-embeddingreturn ]d.embedding for d in r.data[

def embed_cohere(texts): r = co.embed(

texts=texts, model="embed-multilingual-v3.0 input_type="search_document", ( return r.embeddings

print)f"}'Pair':<60{ }'Expected':<8{ }'OpenAI':>8{ print("-" * 90) for a, b, exp in pairs: oa_v = embed_openai(]a, b[( co_v = embed_cohere)]a, b[( s_oa = cos)oa_v]0[, oa_v]1[( s_co = cos)co_v]0[, co_v]1[(

print)f"}a]:25[{ | }b]:25[{ }exp:<8{ }s_oa:>8.3 Expected output ... high

0.812 0.847 ... high 0.741 0.793 ... low 0.124 0.087 ... medium

0.403 0.488 )Actual numbers will differ slightly, but the pattern holds: Cohere wins by a small margin on Arabic.) Run now: execute the script. Notice the difference. If your data is purely Arabic and budget allows, consider Cohere as a primary option.

3.8 Evaluating embedding quality on your own data General benchmarks are not enough. What matters is your model on your data. A simple recipe: 1. Choose 30 questions from your domain. 2. For each question, manually identify the "gold" passage (the one containing the answer).

3. Build two indexes: one with model A, the other with model B. 4. For each question, request the top-5 from each. 5. Compute "Recall@5" = the fraction of questions where the gold passage appears in the top-5. A model with Recall@5 = 0.85 is much better than 0.65, even if general benchmarks tied.

3.9 Arabic text preprocessing Before embedding, recommended: 1. Unify alif:  آ → ا، إ،أ. 2. Unify yaa: ( ى → يin modern texts(. 3. Strip tashkeel (if not semantic) via regex. 4. Normalize whitespace: many PDFs contain invisible spaces. import re

def normalize_arabic(text):

text = re.sub(r"]"[إأآا, ""ا, text( text = re.sub)r" "ي,""ى, text( text = re.sub)r"]ًٌٍَُِّ [", "", text( ْ

# remove tashke text = re.sub)r"\s+", " ", text) return text.strip)( Caution: if your text is religious (Quran, hadith), do not strip tashkeel. Tashkeel is semantic. Chapter 10 elaborates.

3.10 Embedding-layer architecture ┌──────────────────┐ │ Raw chunk

│ │ (Arabic + tags?) │ └────────┬─────────┘ │ ▼ ┌──────────────────┐ │

Preprocessor │ │ - normalize │ │ - strip tashkeel│ │ - clean whitesp │

└────────┬─────────┘ │ ▼ ┌──────────────────┐ │ Embedding API

│ │ (OpenAI/Cohere) │ └────────┬─────────┘ │ ▼ ┌──────────────────┐ │

Vector )1536-d) │ │ normalized? │ └────────┬─────────┘ │ ▼ ┌──────────────────┐ │

Vector store │ └──────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الثاني
 تمرين  ١٥ — )★( ١دقيقة النص السابق ومعاينة النتيجة.

**الهدف:** تشغيل ّ المتطلبات :اكتمال اإلعداد في .٢.٩ صك (مثالً مذ ّكرة محاضرة ،و

**المهمّة:** نفّذ  rag_basic.pyعلى  PDFيخ ّ سيرتك الذاتية كـ  .)PDFاطرح خمسة سئلة ،س ّجلها مع إجاباتها. الملفnotes/ch02-ex1-runlog.md : اختبار النجاح: بالنص األصلي. 
- جوابان على األقل صحيحان عند مقارنتهما ّ

- جواب واحد على األقل «( »Not in sourcesوهذا دليل ن النظام يحترم الحدود). تلميح :ابد بأسئلة تتأكد من إجاباتها نت والً. المرجع :فقرة .٢.٩

تمرين  ٢٠ — )★( ٢دقيقة

**الهدف:** تجربة تأثير حجم المقطع على جودة اإلجابات. المتطلبات :كود الفصل يعمل.

**المهمّة:** نشئ ثالث نسخ من  chunk_textبـ .size=300، 800، 1500 شغّل نفس األسئلة الخمسة على كل نسخة .س ّجل النتائج. الملفnotes/ch02-ex2-chunksize.md : و،rag_basic_800.py ،rag_basic_300.py .rag_basic_1500.py اختبار النجاح: 
- جدول مقارنة من  5صفوف ×  3عمدة. ي حجم عطى فضل نتائج ولماذا. 
- تعليق ختامي من فقرة واحدة عن ّ

تلميح :بعد التعديل ،احذف ملف  Chromaالمؤقت و عد البناء (وإال تستخدم متجهات قديمة). المرجع :فقرة .٢.٤

تمرين  ٤٠ — )★★( ٣دقيقة

**الهدف:** إضافة دعم قراءة مجلد كامل ،ال ملف واحد. المتطلبات :تمرين  ١منجز.

**المهمّة:** عدّل  rag_basic.pyبحيث: .1يقر ك ّل ملفات * pdf.في مجلد ./docs/. .2لكل مقطعّ ، يخزن  metadataيوضح اسم الملف ورقم الصفحة. .3عند اإلجابة ،يطبع المصادر مع سماء الملفات والصفحات. الملفrag_basic_v2.py : اختبار النجاح: 
- شغّله على مجلد فيه  3ملفات .PDF 
- في اإلجابة ،تظهر «المصدر ,book2.pdf :ص .»٤٢ 
- لو طرحت سؤاالً عن ملف ،االسم الصحيح يظهر في المصادر.

تلميح os.listdir :و  .os.path.joinلمعرفة رقم الصفحة ،اربط كل مقطع بـ  page_indexفي  chunksكقائمة من .tuples المرجع :فقرات  ٢.٣و .٢.٧

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء واجهة سطر وامر تفاعلية لمشروع  RAGاألول. المتطلبات :تمرين  ٣منجز. ابن  CLIكامل بالخصائص التالية: المهمةِ : — python rag_cli.py ingest ./docs .1يبني الفهرس ،يحفظ  Chromaعلى القرص (.)"persist_directory=".chroma " python rag_cli.py ask .2سؤالك" — يستخدم الفهرس المحفوظ ،يطبع اإلجابة  +المصادر. — python rag_cli.py chat .3حلقة تفاعلية ،يكتب المستخدم ،النظام يجيب ،حتى .exit

.4خيار  top-k 3--و model gpt-4o--كأرغومنتس اختيارية. الملف+ requirements.txt + rag_cli.py : README.mdصغير. اختبار النجاح: 
- ingestينتهي بطباعة «.»Indexed N chunks from M files ثوان. 
- askيجيب في قل من 3 ٍ 
- chatيحفظ تاريخ الجلسة في الذاكرة (لتسأل سؤال متابعة قصيراً). 
- top-k--يغيّر فعالً عدد المقاطع المسترجعة. تلميح :استخدم  .argparseللـ :Chroma persistent )".chromadb.PersistentClient(path=".chroma المرجع :كامل الفصل ،خاصة .٢.٩

التقييم الذاتي ☐ ستطيع شرح المراحل الخمس على لوح بيض دون مرجع. ☐ ستطيع كتابة دالة  chunkingبسيطة في قل من  10دقائق.

☐ عرف ن سؤال التضمين والتقطيع يجب ن يستخدم نفس النموذج كأمر إلزامي. ☐ عرف الفرق بين  Ingestion Loopو  Query Loopو ين تقع كل دالة منهما. ☐  rag_basic.pyيعمل عندي ويعطي إجابات معقولة. وهللا الموفّق.

الفصل الثالث — التضمينات ()Embeddings وكيف تعمل علَّ َم آدَ َم ا ْ َ ْس َما َء ُكلَّ َها﴾ — البقرة٣١ : ﴿و َ َ

٣.١السحر المخبّأ خلف رقمين في الفصل السابق ،كتبت سطرا ً واحداً: )embeddings = client.embeddings.create ,model="text-embedding-3-small", input=chunks (data. ثم ظهر لك ن النظام «يفهم» ن «صنعاء» و«عاصمة اليمن» متشابهان داللياً. كيف؟

هذا الفصل يجيب .لن نخوض في رياضيات الشبكات العصبية ،بل سنبني الحدس الهندسي الكافي لتختار النموذج الصحيح ،وتُأقيّمه ،وتُأصلح خطاءه.

٣.٢الفكرة األساسية :المعنى موضع في فضاء تخيّل خريطة .كل مدينة لها إحداثيتان (خط طول ،خط عرض) .صنعاء وتعز قريبتان ،لكن صنعاء وطوكيو بعيدتان. التضمين يفعل الشيء نفسه ،لكن في فضاء بأبعاد كثيرة ( 1,536و  3,072بعداً). نص تحصل على إحداثيات في هذا الفضاء ،والمعنى يحدّد اإلحداثيات. كل قطعة ّ النصوص المتشابهة دالليا ً تكون متجهاتها قريبة .النصوص المختلفة تكون متجهاتها بعيدة. «القرب» يُأقاس عادة بالـ  :cosine similarityمقدار اقتراب اتجاهَي المتجهين بصرف النظر عن طولهما .يتراوح بين ( 1-متعاكسان) و( 1متطابقان اتجاهاً). )||cosine = (A · B) / (||A|| · ||B

cosine ≈ 1.0 ً → متطابق دالليا cosine ≈ 0.7 → موضوع متقارب cosine ≈ 0.0

→ ال عالقة cosine < 0 → معنى متضاّ د )نادر(

٣.٣كيف يتعلّم النموذج هذا التمثيل؟ نموذج التضمين شبكة عصبية كبيرة ،د ِ ُّأربت على ماليين زواج النصوص« :هذان مرتبطان» « /هذان غير مرتبطين» .الشبكة تتعلّم وزنها بحيث: النص. بنص آخر يكون قريبا ً من متجه ذاك للنص المرتبط 
- المتجه الناتج ّ ّ ّ للنص غير المرتبط يكون بعيداً. 
- المتجه الناتج ّ بعد مليارات األمثلة ،الشبكة تجد تمثيالً سحرياً :محاور غير مس ّماة في الفضاء عالي األبعاد ،يُأمثّل كل محور خاصية داللية خفيّة (موضوع ،نبرة ،ضمير ،زمن، إلخ).

٣.٤عائالت نماذج التضمين في 2026 OpenAI text-embedding-3 ٣.٤.١ العائلة األكثر استخداماً .خياران: 
- 1,536( smallبعداً) — رخيص جدا ً ( 1M/$0.02توكن) ،جودة ممتازة لمعظم الحاالت. 
- 3,072( largeبعداً) — جودة على قليالً ،بطأ ،غلى (.)1M/$0.13

يدعم العربية بشكل جيد .تجاربنا تُأظهر نه يُأمسك بالمعنى الفصيح الحديث بسالسة. ما اللهجات والعربية الكالسيكية ،فأقل دقة. خاصية مفيدة :يمكنك تقليص األبعاد عبر بارامتر  .dimensionsلو حسابك محدود ،اطلب  512بعدا ً بدالً من  ،1,536تكسب سرعة بفقد جودة طفيف.

Cohere embed-multilingual-v3 ٣.٤.٢ نموذج مص َّمم متعدّد اللغات منذ البداية .يدعم  +100لغة بما فيها العربية والفارسية واألوردو. يفوز على  OpenAIفي النصوص المختلطة (عربي  +إنجليزي في نفس الوثيقة) وفي اللهجات. السعر مماثل لـ  ،OpenAIحيانا ً رخص.

( Multilingual-E5 ٣.٤.٣مفتوح المصدر) نموذج من  .Microsoft Researchمتاح على  .Hugging Faceيأتي بأحجام: (.small )110M(، base )278M(، large )560M

فائدته :مجاني تماماً ،يعمل محلياً ،ال تكاليف  .APIعيبه :يحتاج  GPUجيد ( و وقت طويل على  .)CPUجودة  largeقريبة من -OpenAI text ،embedding-3-smallلكنه بطأ. استخدمه حين: 
- الميزانية صفر تماماً. 
- البيانات حسّاسة ال يمكن إرسالها لخادم خارجي. 
- لديك خادم بـ .GPU

Voyage AI ٣.٤.٤ صصة voyage-code-3 .لألكواد-voyage ، نماذج متخ ّ تتفوق على OpenAI finance-2للمالية voyage-law-2 ،للقانونّ . صصية. في مجاالتها ألنها د ِ ُّأربت على بيانات تخ ّ صص (قانون ،مالية ،طب ،كود) Voyage ،يستحق لو مشروعك في مجال متخ ّ التجربة.

٣.٥تحديات اللغة العربية العربية تطرح ربعة تحديات على نماذج التضمين:

َب» و« ُأكتُأبٌ » نفس الحروف بدون تشكيل ،لكن أ .التشكيل (َ « .)Tashkeelكت َ المعنى مختلف .النماذج الحديثة د ِ ُّأربت غالبا ً على نصوص بدون تشكيل ،فتعتمد على السياق .ضعف هذا واضح في النصوص الكالسيكية. ب .األشكال المتعدّدة لنفس الحرف ، « .إ ،آ ،ا» تُأكتب مختلفة وتُأعا َمل حيانا ً مختلفة .ح ّل شائع :توحيدها قبل التضمين (.)alif normalization ج .اللهجات .اليمنية وغيرها بعيدة عن الفصحى الحديثة .النماذج تُأمسك بـ –60 70%من المعنى ال كثر. د .الكلمات الجذرية .الجذر (ك ت ب) يولّد عشرات الكلمات .النماذج الجيدة تتعلّم ربطها ،لكن ليست كلها.

٣.٦كيف تختار نموذج التضمين؟ ٣.٦.١شجرة قرار هل البيانات حسّاسة )ال يمكن إرسالها خارج الشبكة(؟ ً └─ نعم →  Multilingual-E5محليا → تابع

└─ ال │ ّص )كود ،قانون ،مالية(؟ هل المجال متخص └─ نعم →  Voyageفي مجاله → تابع

└─ ال │ هل المحتوى متعدد اللغات أو لهجات؟ └─ نعم → Cohere multilingual-v3

→ )embedding-3-small (default └─ ال ٣.٦.٢مقايضة األبعاد ↔ الجودة ↔ التكلفة األبعاد

حجم الذاكرة سرعة البحث جودة االسترجاع منخفض جدا ً سريع جدا ً

10%- منخفض سريع 3%- ( 1,536افتراضي) متوسط معقول المعيار بطيء

2%+فقط 3,072 عا ٍل القاعدة :ال ترفع األبعاد إال إذا ر يت من التقييم نّك تحتاج (الفصل التاسع).

نص ّ  مقارنة نموذجين على: ورشة تطبيقية٣.٧ عربي -embed  وtext-embedding-3-small سنقارن . على مجموعة جمل عربيةmultilingual-v3.0

اإلعداد pip install openai cohere numpy :env. في ...-OPENAI_API_KEY=sk ...=COHERE_API_KEY

الكود embed_compare.py :ملف e OpenAI vs Cohere on Arabic semantic similarity"""

import os import numpy as np from openai import OpenAI import cohere from dotenv import load_dotenv

()load_dotenv ()oa = OpenAI co = cohere.Client(os.getenv("COHERE_API_KEY"))

rs: (sentence_a, sentence_b, expected_similarity) # [ = pairs ,")"صنعاء عاصمة اليمن ,("high" ,""العاصمة اإلدارية لليمن هي صنعاء ,"ً )"القهوة اليمنية مشهورة عالميا ,("high" ,""البن اليمني يحظى بسمعة دولية ,")"درست الذكاء االصطناعي ,("low" ,""أحب أكل السمك ,")"الحضارة اإلسالمية ساهمت في علم الجبر ,("medium" ,""الخوارزمي عالم رياضيات مسلم ]

:def cos(a, b) a = np.array(a); b = np.array(b) @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

:def embed_openai(texts)

te(model="text-embedding-3-small", input=texts) return ]d.embedding for d in r.data[

:def embed_cohere(texts) )r = co.embed texts=texts, model="embed-multilingual-v3.0 ,"input_type="search_document ( return r.embeddings

:<60{ }'Expected':<8{ }'OpenAI':>8{ }'Cohere':>8{") print("-" * 90) :for a, b, exp in pairs oa_v = embed_openai(]a, b[) co_v = embed_cohere(]a, b[) s_oa = cos(oa_v]0[, oa_v]1[)

)[s_co = cos(co_v]0[, co_v]1 )"{| }b]:25[{ }exp:<8{ }s_oa:>8.3f{ }s_co:>8.3f

النتيجة المتوقعة Cohere OpenAI Expected --------------------------------------------------صنعاء عاصمة اليمن | العاصمة اإلدارية لليمن هي

0.847 ً | البن اليمني ي القهوة اليمنية مشهورة عالميا 0.793 درست الذكاء االصطناعي | أحب أكل السمك

0.087 الحضارة اإلسالمية ساهمت في | الخوارزمي عالم (األرقام الفعلية ستختلف قليالً ،لكن النمط ثابت Cohere :يفوز قليالً في العربية). شغّل اآلن :نفّذ السكربت .الحظ الفرق .لو كانت بياناتك عربية بحتة وميزانيتك تسمح ،اعتبر  Cohereخيارا ً ساسياً.

٣.٨تقييم جودة التضمين على بياناتك أنت النتائج العامة ( )Benchmarksال تكفي .ما يه ّم هو نموذجك على بياناتك.

0.488 طريقة بسيطة: .1اختر  30سؤاالً من مجالك. .2لك ّل سؤال ،حدّد يدويا ً المقطع «الذهبي» (الذي يحوي اإلجابة). .3نشئ فهرسين ،حدهما بنموذج  Aواآلخر بنموذج .B .4لك ّل سؤال ،اطلب على  5مقاطع من كل فهرس. .5احسب « = »Recall@5نسبة األسئلة التي ظهر مقطعها الذهبي ضمن الخمسة. نموذج بـ  Recall@5 = 0.85فضل بكثير من  ،0.65حتى لو كانت benchmarksالعامة متساوية.

للنص العربي ٣.٩المعالجة المسبقة ّ قبل التضمين ،يُأنصح بـ: .1توحيد األلف :أ ،إ ،آ → ا. .2توحيد الياء :ى → ي (في النصوص الحديثة). .3إزالة التشكيل (إن لم يكن داللياً) عبر .regex .4توحيد المسافات :كثير من  PDFsتحوي مسافات غير مرئية. import re

:def normalize_arabic(text) (text ," "ا,"]"[إأآاr)text = re.sub (text ," "ي,""ىr)text = re.sub

xt = re.sub(r"]ًٌٍَُِّ [", "", text) ْ # remove tashkeel text = re.sub(r"\s+", " ", text) ()return text.strip الفصل. التشكيل داللي. ال تُزل التشكيل،) حديث،صك ديني (قرآن ّ  لو ن:انتبه .صل ّ العاشر يف

ّ  مخ٣.١٠ طط معماري للتضمين ┐──────────────────┌ │ Raw chunk

│ │ (?Arabic + tags) │ ┘─────────┬────────└ │ ▼ ┐──────────────────┌ │

Preprocessor │ │ normalize - │ │strip tashkeel - │ │ clean whitesp -

│ ┘─────────┬────────└ │ ▼ ┐──────────────────┌ │ Embedding API

│ │ (OpenAI/Cohere)

│ ┘─────────┬────────└ │ ▼ ┐──────────────────┌ │ Vector (1536-d)

│ │ │ ?normalized ┘─────────┬────────└ │ ▼ ┐──────────────────┌ │

Vector store │ ┘──────────────────└

</div>

---

[← Ch 1](chapter-01.md) · [Home](README.md) · [Ch 3 →](chapter-03.md)
{% endraw %}
