# الفصل الثالث · Chapter 3

{% raw %}

**التضمينات (Embeddings)**  
*Embeddings — How They Work*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 20 min

**Goal:**  understand the effect of normalization on embedding.

**Requirements:**  running embed_compare.py.

**Task:**  add a normalize=True/False option to the script. Run the same pairs twice, with and without normalization. Record the difference. File: embed_compare_norm.py Success test: 
- Comparison table with 4 rows. 
- In at least one pair, normalization improves similarity by < 5%. Hint: use normalize_arabic from section 3.9. Reference: sections 3.7 and 3.9.

### Exercise 2 (★) — 20 min

**Goal:**  measure embedding cost on a realistic budget.

**Requirements:**  calculator.

**Task:**  a client has 5,000 documents averaging 4 pages (500 tokens/page). Compute: 1. Total cost for first-time ingestion. 2. Monthly query cost )assume 1,000 queries/day, 50 tokens each). 3. Compare OpenAI small vs OpenAI large vs Cohere multilingual. File: notes/ch03-ex2-cost.md Success test: 
- For each model, specific number for ingestion and monthly queries. 
- Recommendation with economic justification.

Hint: 2026 prices — OpenAI small: $0.02/1M, large: $0.13/1M, Cohere: $0.10/1M. Reference: section 3.4.

### Exercise 3 (★★) — 45 min

**Goal:**  build a Recall@5 evaluation on real data.

**Requirements:**  rag_basic.py from Chapter 2.

**Task:**  1. Choose a 30-page Arabic PDF )article, book chapter). 2. Read it manually, write 15 questions and identify the gold paragraph for each. 3. Build two indexes: one with OpenAI small, the other with Cohere. 4. For each question, retrieve top-5 from each index, compute whether the gold paragraph is in the top 5. 5. Print Recall@5 for each model.

File:

evaluate_recall.py + notes/ch03-ex3- results.md. Success test: 
- Recall@5 is a clear number for each model. 
- At least two "hard" questions (similar paragraphs( where the models differ. 
- Closing paragraph: "I recommend ___ because ___." Hint: store questions and gold paragraphs in JSON. Identify the "gold passage" by chunk_id, not by text (for precise comparison). Reference: sections 3.7 and 3.8.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a visual semantic-search interface.

**Requirements:**  Streamlit )pip install streamlit).

**Task:**  build a Streamlit app with: 1. A field to upload 3–5 Arabic sentences as a small database. 2. A question field. 3. A "Search" button. 4. Display passages sorted by similarity, with cosine value for each. 5. A sidebar selecting between OpenAI and Cohere. 6. A diagnostic panel: time elapsed, tokens used, dollar cost. File:

streamlit_semantic.py requirements.txt. Success test: 
- App opens with streamlit run streamlit_semantic.py. 
- Search actually runs on two models. 
- The interface displays cosine to three decimals. 
- Displayed cost is accurate.

+ Hint: use time.perf_counter() for timing. For cost: count tokens with tiktoken. Reference: entire chapter.

Self-assessment ☐ I can explain cosine similarity to a colleague visually. ☐ I know at least three embedding models and can compare them succinctly. ☐ I apply Arabic normalization before embedding by default. ☐ I can compute Recall@5 on small data to evaluate a model. ☐ I know why "general benchmarks" alone are not enough. And success is from God.

Chapter 4 — Chunking Strategies "And [it is] a Quran which We have separated [by intervals] that you might recite it to the people over a prolonged period." — Quran 17:106

4.1 What happens when RAG fails? In 90% of "RAG isn't giving good answers" cases, the cause is not the model, nor the database, nor even the prompt. The cause is chunking. Cut too much and you lose context. Cut too little and you bring in too much noise. Cut wrongly and you separate the idea from its evidence. Chunking is engineering art, not formula. In this chapter we learn five strategies, test them on one text, and announce the winner.

4.2 Strategy one — Fixed-size chunking The simplest method. Choose a size (e.g., 500 tokens(, an overlap amount (e.g., 100 tokens), and cut. def fixed_chunk(text, size=500, overlap=100): chunks, i = ][, 0 while i < len(text): chunks.append)text]i:i+size[) i += size - overlap return chunks Pros: simple, fast, deterministic. Cons: cuts mid-sentence, breaks paragraphs, separates headings from their content. When to use it? When documents have uniform shape (short comments, for instance), or as a baseline for comparison.

4.3 Strategy two — Recursive chunking This is what LangChain uses by default. It tries separators in priority order, using the highest-priority one that keeps the chunk under the size limit. A typical separator order: ]"\n\n", "\n", ""۔, ".", ""؟, "?", "!", "،", ",", " ", ""[. The algorithm: 1. Try splitting the text on \n\n (paragraph boundaries(. 2. If a resulting chunk exceeds the size, recursively split on \n within it. 3. Continue with smaller separators. def recursive_chunk(text, size=500, overlap=100,

seps=)"\n\n", "\n", " "؟,"." ," if len(text( <= size: return ]text[ for sep in seps: if sep == "":

return ]text]i:i+size[ for i in range(0 if sep in text: parts = text.split(sep) chunks, current = ][, "" for p in parts:

candidate = current + sep + p if cu if len(candidate( <= size: current = candidate else: if current: chunks.append)current( if len)p( <= size: current = p else:

chunks.extend)recursive_chu current = "" if current: chunks.append)current) return chunks return ]text[

Pros: respects text structure, generally keeps paragraphs intact. Cons: slightly slower, more complex code, doesn't know meaning so it may join two unrelated paragraphs. When to use it? The default for most projects. Use this unless you have reason not to.

4.4 Strategy three — Sentence-aware Cuts always on sentence boundaries. Uses a languageprocessing library (such as nltk or pyarabic( to split text into sentences, then groups them into chunks under a size limit. import re

def sentence_chunk(text, size=500): # Arabic sentence enders: . ! ؟ ۔ sentences = re.split(r"(?<=].!\)[؟۔s+", text( chunks, current = ][, "" for s in sentences: if len)current( + len)s( + 1 <= size:

current = current + " " + s if current else: if current: chunks.append)current) current = s if current: chunks.append(current) return chunks Pros: every chunk has complete sentences. Excellent for human reading and evaluation. Cons: very long Arabic sentences )300+ words) break the rule. Doesn't preserve paragraphs as units.

4.5 Strategy four — Semantic chunking Cut based on meaning. Embed each sentence, compute the similarity between each sentence and the previous, and if similarity drops sharply (topic shift(, cut there.

import numpy as np from openai import OpenAI oa = OpenAI)(

def semantic_chunk(text, threshold=0.5(: sentences = re.split)r"(?<=].!\)[؟۔s+", text( if len)sentences( < 2: return ]text[ vecs = oa.embeddings.create)

model="text-embedding-3-small", input=sente (.data vecs = ]np.array)v.embedding( for v in vecs[ chunks, current = ][, ]sentences]0[[ for i in range)1, len)sentences)(: sim = float(vecs]i[ @ vecs]i-1[ / (

np.linalg.norm)vecs]i[) * np.linalg.nor )( if sim < threshold: chunks.append(" ".join)current)( current = ]sentences]i[[

else: current.append(sentences]i[( if current: chunks.append)" ".join)current)( return chunks Pros: cuts where the topic shifts. Semantically coherent chunks. Cons: expensive (embeds every sentence). Much slower. Needs threshold calibration. When to use it? Texts with diverse topics within one document (encyclopedic books, broad reports).

4.6 Strategy five — Hierarchical (parent-child) Stores small chunks (for search) and large chunks )for context). Searching the small ones gives precision, then the parent chunks are passed to the model to give wider context.

Each small chunk has a parent_id pointing to a larger chunk. At retrieval time: 1. Find the small chunks closest to the question. 2. Collect unique parent_ids. 3. Send the parent chunks to the model. Pros: search precision + context capacity. Excellent for structural documents (books, reports(. Cons: double storage, query complexity.

4.7 Special-data chunking 4.7.1 Tables Don't cut a table. Store it as one chunk )even if large). If necessary, divide into separate rows, and store the header with each row.

4.7.2 Code Cut on function or class boundaries. Use tree-sitter or LangChain.text_splitter.PythonCodeTextSplitter.

4.7.3 Code mixed with text In technical documents, code snippets appear within text. Keep the code block intact, even if it exceeds the size.

4.7.4 Markdown Cut on headings (#, ##(. Each section is a unit. Always keep the

heading with the content MarkdownHeaderTextSplitter).

4.8 Arabic chunking specifics 1. Arabic separators: add ،  ؛to the separator list. 2. Arabic full stop:  ۔is rare in modern text but may appear in Urdu or Pakistani texts.

)use 3. Tashkeel: increases character count by ~30%. If your size is in characters, account for that. 4. Mixed texts: Arabic + English + code. Each needs different chunking. If possible, separate them in the Ingest stage. 5. Numbered paragraphs: what defines a paragraph (does "1." start a new one?) needs custom regex.

4.9 Hands-on: comparing four strategies We will apply four strategies to the same text and measure Recall@5. File: chunk_compare.py """Compare 4 chunking strategies on Recall@5."""

import json, re, numpy as np from openai import OpenAI import chromadb

from dotenv import load_dotenv load_dotenv(( oa = OpenAI)(

# load text and golden Q-A with open("source.txt", "r", encoding="utf-8") as f text = f.read)( with open("golden.json", "r", encoding="utf-8"( as golden = json.load)f(

# golden]i[ = }"q": "...", "must_contain": "Sana'a"

def fixed)t, size=500, overlap=100(: chunks, i = ][, 0 while i < len)t(:

chunks.append)t]i:i+size[(; i += size-overl return chunks def recursive)t, size=500(: seps = ]"\n\n", "\n", ". ", "، ", " "[ if len)t( <= size: return ]t[

for s in seps: if s in t: parts = t.split)s( out, cur = ][, "" for p in parts: cand = cur + s + p if cur else p if len)cand( <= size: cur = cand else: if cur: out.append)cur( cur = p if cur: out.append)cur( return out

return ]t]i:i+size[ for i in range)0, len(t), s def sentence(t, size=500(: sents = re.split)r"(?<=].!\)[؟s+", t( out, cur = ][, "" for s in sents: if len)cur( + len)s( <= size: cur = cur + " " + s if cur else s else:

if cur: out.append)cur( cur = s if cur: out.append)cur( return out

def semantic)t, threshold=0.55(: sents = re.split)r"(?<=].!\)[؟s+", t( if len)sents( < 2: return ]t[

vs = ]np.array)d.embedding( for d in oa.embeddi model="text-embedding-3-small", input=sents out, cur = ][, ]sents]0[[ for i in range)1, len)sents)(: sim = float(vs]i[ @ vs]i-1[ / (

np.linalg.norm)vs]i[( * np.linalg.norm( if sim < threshold:

out.append(" ".join)cur)(; cur = ]sents else: cur.append(sents]i[( if cur: out.append)" ".join)cur)( return out

def evaluate(chunks, name): db = chromadb.Client)( col = db.create_collection(name( embs = oa.embeddings.create)

model="text-embedding-3-small", input=chunk col.add(ids=]f"c}i{" for i in range)len(chunks( documents=chunks,

embeddings=]e.embedding for e in embs[( hits = 0 for item in golden: q_vec = oa.embeddings.create)

model="text-embedding-3-small", input=] (.data]0[.embedding res = col.query)query_embeddings=]q_vec[, n retrieved = " ".join(res]"documents"[]0[) if item]"must_contain"[ in retrieved: hits += 1 return hits / len(golden(, len)chunks(

for name, fn in ])"fixed", fixed(, )"recursive", re ("sentence", sentence), ("semantic

chunks = fn(text) recall, n = evaluate(chunks, name) print)f"}name:10{

chunks=}n:4{ Recall@5=}reca Realistic run Sample result on an Arabic historical text with 30 golden questions: fixed

chunks= 142 Recall@5=63.33% recursive chunks= 138 Recall@5=80.00%

sentence chunks= 156 Recall@5=76.67% semantic chunks= Recall@5=83.33%

Analysis: 
- fixed worst, cuts mid-sentence. 
- recursive big jump by preserving paragraphs. 
- sentence close but its chunks are too short. 
- semantic wins despite the higher cost. Practical decision: start with recursive. If your evaluation calls for it, move to semantic.

4.10 Chunking-layer architecture ┌────────────────────────┐ │

Raw text │ └───────────┬────────────┘ │ ▼ ┌────────────────────────┐ │

Format detector │ │ (markdown? code? │ │ table? plain?)

│ └───────────┬────────────┘ │ ┌───────────────┼─────────────┐ ▼

▼ ▼ ┌────────────┐ ┌────────────┐ ┌────────────┐ │ Markdown │

│ Code │ │ Plain text │ │ splitter │ │ splitter │ │ recursive

│ └─────┬──────┘ └──────┬─────┘ └──────┬─────┘ │ │ │ └────────────────┼───────────────┘

▼ ┌────────────────────────┐ │ List of chunks │ │ + metadata (page,

│ │ file, type)

│ └────────────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الثالث
 تمرين  ٢٠ — )★( ١دقيقة

**الهدف:** فهم تأثير التطبيع على التضمين. المتطلبات :تشغيل .embed_compare.py

**المهمّة:** ضف خيارا ً  normalize=True/Falseللسكربت .شغّل نفس مرتين ،مع وبدون تطبيع .س ّجل الفرق. األزواج ّ الملفembed_compare_norm.py : اختبار النجاح: 
- جدول مقارنة من  4صفوف. 
- في زوج واحد على األقل ،التطبيع يحسّن التشابه بنسبة > .%5 تلميح :استخدم  normalize_arabicمن فقرة .٣.٩ المرجع :فقرات  ٣.٧و.٣.٩

تمرين  ٢٠ — )★( ٢دقيقة

**الهدف:** قياس تكلفة التضمين على ميزانية واقعية. المتطلبات :آلة حاسبة.

**المهمّة:** عميل عنده  5,000وثيقة ،متوسط الوثيقة  4صفحات ( 500توكن للصفحة) .احسب: مرة. .1التكلفة الكلية الستيعاب ّول ّ .2التكلفة الشهرية الستعالمات (افترض  1,000استعالم يومياً ،كل استعالم 50توكن). .3قارن بين  OpenAI smallو OpenAI largeوCohere .multilingual الملفnotes/ch03-ex2-cost.md : اختبار النجاح: 
- لكل نموذج ،رقم محدّد لالستيعاب ولالستعالم الشهري. 
- توصية مع تبرير اقتصادي.

تلميح :سعار ،OpenAI small: $0.02/1M، large: $0.13/1M — 2026 .Cohere: $0.10/1M المرجع :فقرة .٣.٤

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** بناء تقييم  Recall@5على بيانات حقيقية. المتطلبات rag_basic.py :من الفصل الثاني.

**المهمّة:**  .1اختر  PDFعربيا ً من  30صفحة (مقال ،فصل كتاب). .2اقر ه يدوياً ،وضع  15سؤاالً مع تحديد الفقرة الذهبية لكل سؤال. ابن فهرسين :حدهما بـ  ،OpenAI smallواآلخر بـ .Cohere ِ .3 .4لكل سؤال ،استرجع على  5مقاطع من كل فهرس ،احسب هل المقطع الذهبي ضمن الخمسة. .5اطبع  Recall@5لكل نموذج.

الملف-notes/ch03-ex3 + evaluate_recall.py : .results.md اختبار النجاح: 
- Recall@5لكل نموذج رقم واضح. 
- على األقل سؤاالن «صعبان» (فقرتان متشابهتان) ،تظهر فيهما فروق بين النموذجين. 
- فقرة ختامية « :وصي بـ ___ ألن ___». تلميحّ : بمعرف خزن األسئلة والفقرات الذهبية في  .JSONحدّد «المقطع الذهبي» ّ صه (لتقارن بدقة). chunk_idال بن ّ المرجع :فقرات  ٣.٧و.٣.٨

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء واجهة بحث داللي بصرية. المتطلبات.)pip install streamlit( Streamlit : ابن تطبيق  Streamlitبالخصائص: المهمةِ : .1حقل لرفع  5–3جمل عربية كقاعدة بيانات صغيرة.

.2حقل سؤال. .3زر «بحث». .4عرض المقاطع مرتّبة حسب التشابه ،مع رقم  cosineلكل واحدة. .5شريط جانبي يختار بين  OpenAIو .Cohere .6لوحة تشخيصية :كم استغرقت العملية ،كم توكنات استُأهلكت ،التكلفة بالدوالر. الملف+ streamlit_semantic.py : .requirements.txt اختبار النجاح: 
- التطبيق يفتح بـ streamlit run .streamlit_semantic.py 
- البحث يعمل فعليا ً على نموذجين. 
- الواجهة تعرض  cosineبثالث منازل عشرية. 
- التكلفة المعروضة دقيقة. تلميح :استخدم  ()time.perf_counterللقياس .للتكلفةcount : tokensبـ .tiktoken

المرجع :كامل الفصل.

التقييم الذاتي ☐ ستطيع شرح الـ  cosine similarityلزميل بصورة بصرية. ☐ عرف على األقل ثالثة نماذج تضمين و قصر مقارنة بينها. ☐ نفّذ تطبيعا ً عربيا ً قبل التضمين بشكل افتراضي. ☐ ستطيع حساب  Recall@5على بيانات صغيرة لتقييم نموذج. ☐ عرف لماذا « benchmarksالعامة» وحدها ال تكفي. وهللا الموفّق.

الفصل الرابع — استراتيجيات تقسيم النصوص علَ ٰى ُم ْك ٍ ث َون ََّز ْلنَاهُ ت َِنزي ً ﴾ — اإلسراء: علَى النَّ ِ اس َ ﴿وقُ ْرآنًا فَ َر ْقنَاهُ ِلت َ ْق َرأَهُ َ َ

٤.١ما الذي يحدث حين تخفق RAG؟ في  %٩٠من حاالت « RAGال يعطي إجابات جيدة» ،السبب ليس النموذج ،وال قاعدة البيانات ،وال حتى المو ّجه .السبب هو التقطيع. إن قطعت كثيراً ،فقدت السياق .إن قطعت قليالً ،حضرت ضوضاء كثيرة .إن قطعت بشكل خاطئ ،فصلتَ الفكرة عن دليلها .التقطيع ّ فن هندسي ،ال قاعدة حسابية. نص واحد ،ونعلن الفائزة. في هذا الفصل نتعلّم خمس استراتيجيات ،نختبرها على ّ

٤.٢االستراتيجية األولى — التقطيع الثابت ()Fixed-size بسط طريقة .تختار حجما ً (مثالً  500توكن) ،ومقدار تداخل (مثالً  100توكن)، وتقطع. ):def fixed_chunk(text, size=500, overlap=100 chunks, i = ][, 0 ):while i < len(text )[chunks.append(text]i:i+size i += size - overlap return chunks مزاياها :بسيطة ،سريعة ،حتمية. عيوبها :تقطع في منتصف الجمل ،تكسر الفقرات ،تفصل العنوان عن محتواه. متى تستخدمها؟ عندما تكون الوثائق متجانسة الشكل (مثالً تعليقات قصيرة) ،و كنقطة بداية للمقارنة.

المتدرج ٤.٣االستراتيجية الثانية — التقطيع ّ ()Recursive جرب فواصل بترتيب ولوية ،تستخدم هي ما تستخدمه  LangChainافتراضياً .ت ُأ ّ األعلى ولوية الذي يبقي المقطع تحت الحجم. ترتيب الفواصل النموذجي" ,"n\n", "\n\"[ :۔","." , "؟".]"" ," " ,"," ,"،" ,"!" ,"?" , الخوارزمية: النص بـ \( n\nفواصل الفقرات). .1حاول قطع ّ .2إن كان مقطع ناتج كبر من الحجم ،عد قطعه بـ \ nداخله. كرر حتى الفواصل األصغر. ّ .3 ,def recursive_chunk(text, size=500, overlap=100

" ,"n\n", "\n\")=seps۔"" ,"." , :if len(text) <= size [return ]text :for sep in seps :"" == if sep

[)i in range(0, len(text), size-overlap :if sep in text parts = text.split(sep) "" ,][ = chunks, current :for p in parts

current + sep + p if current else p :if len(candidate) <= size current = candidate :else :if current chunks.append(current) :if len(p) <= size current = p :else

nk(p, size, overlap, seps)) "" = current :if current chunks.append(current) return chunks return ]text[ . يحفظ الفقرات سليمة عادة،النص يحترم بنية:مزاياها ّ

عيوبها :بطأ قليالً .الكود عقد .ال يعرف المعنى ،فقد يض ّم فقرتين غير مرتبطتين. متى تستخدمها؟ الخيار االفتراضي لمعظم المشاريع .استخدم هذه ما لم يكن لديك سبب لغيرها.

٤.٤االستراتيجية الثالثة — Sentence-aware تقطع على حدود الجمل دائماً .تستخدم مكتبة معالجة لغة (مثل  nltkو النص إلى جمل ،ثم تجمعها في مقاطع تحت حجم محدّد. )pyarabicلتقسيم ّ import re

):def sentence_chunk(text, size=500 ! . :Arabic sentence enders #؟ ۔ !.[=>?)"r)sentences = re.split؟۔](\(s+", text "" ,][ = chunks, current :for s in sentences :if len(current) + len(s) + 1 <= size

t = current + " " + s if current else s :else :if current )chunks.append(current

current = s :if current )chunks.append(current return chunks مزاياها :كل مقطع جمل كاملة .ممتاز للقراءة اإلنسانية والتقييم. عيوبها :الجمل العربية الطويلة ( +300كلمة) تكسر القاعدة .ال يحفظ الفقرة كوحدة.

٤.٥االستراتيجية الرابعة — Semantic chunking تقطع بنا ًء على المعنى .تُأض ّمن كل جملة ،تحسب التشابه بين كل جملة والتي قبلها، فإذا انخفض التشابه فجأة (تغيّر موضوع) ،تقطع هناك. import numpy as np from openai import OpenAI

()oa = OpenAI ):def semantic_chunk(text, threshold=0.5 (s+", text\(]!؟۔.[=>?)"r)sentences = re.split :if len(sentences) < 2 return ]text[ )vecs = oa.embeddings.create

l="text-embedding-3-small", input=sentences data.( vecs = ]np.array(v.embedding) for v in vecs[ chunks, current = ][, ]sentences]0[[ :for i in range(1, len(sentences)) ) / sim = float(vecs]i[ @ vecs]i-1[

rm(vecs]i[) * np.linalg.norm(vecs]i-1[) (( :if sim < threshold chunks.append(" ".join(current)) current = ]sentences]i[[ :else current.append(sentences]i[) :if current chunks.append(" ".join(current)) return chunks

مزاياها :يقطع حيث يتغيّر الموضوع .مقاطع متماسكة داللياً. عيوبها :مكلف (يض ّمن كل جملة) .بطأ بكثير .يحتاج معايرة .threshold متنوعة المواضيع داخل الوثيقة الواحدة (كتاب متى تستخدمها؟ نصوص ّ موسوعي ،تقرير شامل).

٤.٦االستراتيجية الخامسة — Hierarchical ()parent-child ّ تخزن مقاطع صغيرة (للبحث) ومقاطع كبيرة (للسياق) .البحث في الصغيرة يجد مرر الكبيرة األم للنموذج لتعطيه سياقا ً وسع. دقّة ،ثم ت ُأ ّ كل مقطع صغير له  parent_idيشير لمقطع كبر. عند االسترجاع: .1تجد المقاطع الصغيرة األقرب للسؤال. .2تجمع  sparent_idالفريدة. .3ترسل المقاطع األم للنموذج. مزاياها :دقّة البحث  +سعة السياق .ممتاز للوثائق الهيكلية (كتب ،تقارير).

عيوبها :تخزين مضاعف ،تعقيد االستعالم.

صة ٤.٧تقطيع البيانات الخا ّ ٤.٧.١الجداول ال تقطع الجدولّ . خزنه مقطعا ً واحدا ً (حتى لو كبر) .لو ضروري ،قسّمه إلى ّ وخزن العنوان مع كل صف. صفوف منفصلة،

٤.٧.٢الكود ّ قطع على حدود الدوال و الكالسات .مكتبة  tree-sitterو .LangChain.text_splitter.PythonCodeTextSplitter

بالنص ٤.٧.٣األكواد المختلطة ّ نص .حافظ على المقطع الكودي كامالً، في وثائق تقنية ،تظهر مقاطع كود وسط ّ ولو خرج عن الحجم.

Markdown ٤.٧.٤ ّ قطع على العناوين ( .)## ،#كل قسم وحدة .حافظ على العنوان مع المحتوى دائما ً (استخدم .)MarkdownHeaderTextSplitter

٤.٨خصوصيات التقطيع العربي .1الفواصل العربية :ضف  ،؛ لقائمة الفواصل. النص الحديث ،لكن قد تظهر في .2عالمة الجملة العربية :۔ نادرة في ّ نصوص األردية و الباكستانية. .3التشكيل :يزيد عدد األحرف بنسبة  .%30لو حجمك بالحرف ،احتسب هذا. .4النصوص المختلطة :عربي  +إنجليزي  +كود .كل منها يحتاج تقطيعا ً مختلفاً .إن مكن ،افصلهم في مرحلة .Ingest .5الفقرات المرقّمة :تعريف الفقرة (هل  .١تبد فقرة جديدة؟) يحتاج regex صص. مخ ّ

٤.٩ورشة :مقارنة أربع استراتيجيات النص ،ونقيس .Recall@5 سنُأطبّق ربع استراتيجيات على نفس ّ

chunk_compare.py :ملف """.Compare 4 chunking strategies on Recall@5"""

import json, re, numpy as np from openai import OpenAI import chromadb from dotenv import load_dotenv

()load_dotenv ()oa = OpenAI load text and golden Q-A # with open("source.txt", "r", encoding="utf-8") as f ()text = f.read

ith open("golden.json", "r", encoding="utf-8") as f golden = json.load(f)

"اسم صنع:"q": "...", "must_contain"{ = golden]i[ # :def fixed(t, size=500, overlap=100) chunks, i = ][, 0

:while i < len(t)

unks.append(t]i:i+size[); i += size-overlap return chunks :def recursive(t, size=500) seps = ]"\n\n", "\n", ". ", "، ", " "[ if len(t) <= size: return ]t[ :for s in seps :if s in t parts = t.split(s) "" ,][ = out, cur :for p in parts cand = cur + s + p if cur else p if len(cand) <= size: cur = cand :else if cur: out.append(cur) cur = p if cur: out.append(cur) return out

n ]t]i:i+size[ for i in range(0, len(t), size)[ :def sentence(t, size=500) (s+", t\(]!؟.[=>?)"r)sents = re.split "" ,][ = out, cur :for s in sents :if len(cur) + len(s) <= size cur = cur + " " + s if cur else s :else if cur: out.append(cur) cur = s if cur: out.append(cur) return out

:def semantic(t, threshold=0.55) (s+", t\(]!؟.[=>?)"r)sents = re.split if len(sents) < 2: return ]t[

rray(d.embedding) for d in oa.embeddings.create "text-embedding-3-small", input=sents).data out, cur = ][, ]sents]0[[ :for i in range(1, len(sents)) ) / sim = float(vs]i[ @ vs]i-1[

g.norm(vs]i[) * np.linalg.norm(vs]i-1[)

:if sim < threshold append(" ".join(cur)); cur = ]sents]i[[ :else cur.append(sents]i[) if cur: out.append(" ".join(cur)) return out

:def evaluate(chunks, name) ()db = chromadb.Client col = db.create_collection(name) )embs = oa.embeddings.create

text-embedding-3-small", input=chunks).data l.add(ids=]f"c}i{" for i in range(len(chunks))[ ,documents=chunks

(embeddings=]e.embedding for e in embs[ hits = 0 :for item in golden )q_vec = oa.embeddings.create

t-embedding-3-small", input=]item]"q"[[ data]0[.embedding.(

uery(query_embeddings=]q_vec[, n_results=5)

retrieved = " ".join(res]"documents"[]0[) :if item]"must_contain"[ in retrieved hits += 1 return hits / len(golden), len(chunks)

, fn in ]("fixed", fixed), ("recursive", recursive)

semantic") ,(sentence", sentence")

name:10{ chunks = fn(text) recall, n = evaluate(chunks, name) chunks=}n:4{

Recall@5=}recall:.2%{")

تشغيل واقعي :ً سؤاالً ذهبيا30 نص تاريخي عربي بـ ّ نتيجة عيّنة على fixed

chunks= 142 Recall@5=63.33% recursive chunks= 138 Recall@5=80.00%

sentence chunks= 156 Recall@5=76.67% semantic chunks= Recall@5=83.33%

:التحليل . يقطع في منتصف الجمل،  سوfixed 
- 
- recursiveقفزة كبيرة بحفظ الفقرات. 
- sentenceقريب لكن مقاطعه قصيرة جداً. 
- semanticفاز رغم نه كثر تكلفة. القرار العملي :ابد بـ  .recursiveلو تقييمك يستدعي ،انتقل لـ .semantic

٤.١٠مخ ّ طط معماري لطبقة التقطيع ┌────────────────────────┐ Raw text

│ │ └───────────┬────────────┘ │ ▼ ┌────────────────────────┐ │

Format detector │ │ )?markdown? code │ │ (?table? plain │ └───────────┬────────────┘ │ ┌───────────────┼─────────────┐ ▼

▼ ▼ ┌────────────┐ ┌────────────┐ ┌────────────┐ │ │ Plain text

│ Code │ │ Markdown │ splitter │ │ │ │ recursive │ │ splitter

└─────┬──────┘ └──────┬─────┘ └──────┬─────┘ │ │ │ └────────────────┼───────────────┘ ▼ ┌────────────────────────┐ │

List of chunks │ │ ,metadata (page + │ │ (file, type │ └────────────────────────┘

</div>

---

[← Ch 2](chapter-02.md) · [Home](README.md) · [Ch 4 →](chapter-04.md)
{% endraw %}
