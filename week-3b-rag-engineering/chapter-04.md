# الفصل الرابع · Chapter 4

{% raw %}

**استراتيجيّات تقسيم النصوص**  
*Text Chunking Strategies*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 20 min

**Goal:**  try the strategies and observe the visual differences.

**Requirements:**  a long Arabic text )5–10 pages).

**Task:**  run fixed, recursive, and sentence on the same text. Print for each: chunk count, longest chunk, shortest chunk, first two chunks. File: notes/ch04-ex1-visual.md

Success test: 
- Four-column table per strategy. 
- Personal note: "Which strategy's chunks seem more readable to a human?" Hint: copy the first ten chunks of each strategy and paste to compare. Reference: sections 4.2 — 4.4.

### Exercise 2 (★) — 20 min

**Goal:**  tune recursive parameters for Arabic.

**Requirements:**  chapter recursive code.

**Task:**  modify recursive_chunk to use additional Arabic separators: ، )( ؛ ۔. Run it on a text with Arabic numbered lists. Compare the result with the default version. File: recursive_arabic.py + notes/ch04-ex2result.md

Success test: 
- Code preserves numbered lists as units. 
- A test on a 5-item list — it doesn't break. Hint: separator order matters. Put \n\n first, then \n, then sentence enders. Reference: sections 4.3 and 4.8.

### Exercise 3 (★★) — 45 min

**Goal:**  build a semantic chunker and measure its cost.

**Requirements:**  OpenAI API key.

**Task:**  1. Implement full semantic_chunk. 2. Run it on a 5,000-token text. Record: chunk count, time, cost (in dollars). 3. Run recursive on the same text. Compare.

4. Write a paragraph: "When does semantic deserve its added cost?" File: semantic_chunker.py + notes/ch04-ex3tradeoff.md. Success test: 
- Semantic produces fewer chunks (typically(. 
- Cost computed to three decimals. 
- Clear recommendation. Hint:

time.perf_counter)(

for time.

Cost = (token_count / 1M) * 0.02. Reference: section 4.5.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a "chunking benchmark" that automatically picks the best strategy per document.

**Requirements:**  all four strategies working + golden Q-A for the document.

**Task:**  build chunk_optimizer.py with: 1. Takes path to a PDF + JSON file with golden questions. 2. Tries all four strategies. 3. For each strategy, tries 3 different parameters (size 300/500/800, threshold 0.4/0.55/0.7(. 4. Computes Recall@5 for each combination. 5. Writes a report with the best combination + full table. File: chunk_optimizer.py + report.md. Success test: 
- Produces 12 rows in the results table )4 × 3). 
- Highlights the winning combination with a star. 
- Print elapsed time per combination. Hint: loop with nested for. Store results in DataFrame. Print as markdown. Reference: entire chapter, especially 4.9.

Self-assessment ☐ I know five chunking strategies and can briefly compare them. ☐ I can write recursive_chunk from memory. ☐ I know when semantic is worth its cost. ☐ I treat Arabic data with custom separators. ☐ I evaluate a chunking strategy with Recall@5 numerically, not by guess. And success is from God.

Chapter 5 — Vector Databases "And He has enumerated all things in number." — Quran 72:28

5.1 What does a vector database do? Recall the map analogy from Chapter 3: each text is a point in high-dimensional space. When you arrive with a question, you turn it into a point and ask: "What are my N closest points?" The question seems simple. But with 10 million points in 1,536 dimensions, naive computation (comparing every two points) takes seconds, not fractions of a second. A vector database is a database designed to solve this question quickly via clever indexes that shortcut the search.

5.2 What should you choose by? Three real criteria: a. Data size: 
- > 100,000 vectors → anything works, even a JSON file. 
- 100K — 1M → Chroma, Qdrant, pgvector. 
- 1M — 100M → Pinecone, Weaviate, Qdrant cluster. 
- 100M+ → Milvus, Vespa, or large-scale Pinecone. b. Deployment constraints: 
- Fully managed → Pinecone. 
- Open and self-managed → Weaviate, Qdrant, Milvus. 
- Fully local (no server( → Chroma, LanceDB. 
- Integrated with Postgres → pgvector. c. Budget: 
- Zero → Chroma locally, pgvector on Supabase free tier. 
- Small budget )$10–50/month) → Qdrant cloud, Pinecone starter.

- Open budget → choose by need.

5.3 Major contenders in 2026 5.3.1 Chroma Pros: as simple as it gets. pip install chromadb, write 5 lines, it works. Ideal for prototypes and learning. Cons: unsuitable above 1M vectors. Operational performance under heavy load is limited. Use it for: Project 1 in Chapter 6, any prototype.

5.3.2 Pinecone Pros: fully managed. No server to deploy, no outages to fix. Excellent scalability. Quick start. Cons: pricey ($70+/month for production tiers(. Closed source. Vendor lock-in.

Use it when: the client has 100K — 10M documents, a workable budget, and wants fast deployment.

5.3.3 Weaviate Pros: open source. Supports hybrid search )vector + keyword) out of the box. Available locally and in the cloud. Built-in modules for OpenAI/Cohere. Cons: higher learning curve than Chroma. Requires Docker for local deployment. Use it for: medium-production projects when you want hybrid search without complexity.

5.3.4 Qdrant Pros: written in Rust, very fast. Open source, with reasonably priced managed cloud. Clean Python interface. Cons: smaller community than Pinecone. Good docs but not exhaustive.

Use it when: you need high performance with a reasonable budget.

5.3.5 pgvector on PostgreSQL Pros: the Postgres your client already uses becomes a vector database with CREATE EXTENSION vector. No extra server. Direct integration with other data. Full SQL. Cons: performance below specialized DBs above 5M vectors. Use it when: Postgres is already in the stack, or you need JOINs with traditional data.

5.3.6 Milvus Pros: designed for billions of vectors. Distributed architecture, withstands industrial load. Cons: complex deployment (Kubernetes, deep ops(. Overkill for medium projects.

Use it for: serious large-scale projects )10M+ users, 100M+ documents).

5.4 Index types: HNSW, IVF, Flat Inside any vector database, there is a choice of index. The index is the data structure that shortcuts search.

5.4.1 Flat No index. Brute-force comparison. 100% accuracy, slow. Suitable only up to ~50K vectors.

5.4.2 IVF (Inverted File( Groups close vectors into "cells." Search is restricted to a few of the closest cells. Fast, 95–98% accuracy.

5.4.3 HNSW )Hierarchical Navigable Small World) Builds a multi-layer graph: top layer few nodes, bottom layer all nodes. Search starts at the top and descends. Very fast, 97– 99% accuracy. Default in most databases. Practical rule: choose HNSW unless you have > 10K data (Flat is simpler( or < 100M data )IVF is more memoryefficient).

5.5 Hands-on 1 — Chroma locally in 5 minutes Setup pip install chromadb

Code File: chroma_demo.py """Persistent Chroma store: build once, query forev

import chromadb from openai import OpenAI oa = OpenAI((

# 1. Persistent client (saves to disk( db = chromadb.PersistentClient)path="./chroma_db") col = db.get_or_create_collection) name="my_docs", metadata=}"hnsw:space": "cosine"{, )

# 2. Add some documents docs = ] "Sana'a is the capital of the Republic of Yemen "Taiz is Yemen's second-largest city.", "Yemeni coffee is among the world's finest.",

"Artificial intelligence is reshaping freelance [ embs = oa.embeddings.create( model="text-embedding-3-small", input=docs (.data col.add( ids=]f"d}i{" for i in range(len)docs)([, documents=docs, embeddings=]e.embedding for e in embs[, (

# 3. Query q = "What is the capital of Yemen?" q_emb = oa.embeddings.create) model="text-embedding-3-small", input=]q[ (.data]0[.embedding

res = col.query)query_embeddings=]q_emb[, n_results print)res]"documents"[]0[) Result:

]'Sana'a is the capital of the Republic of Yemen.', 'Taiz is Yemen's second-largest city.'[

Run now. After running, you'll see a chroma_db/ directory. Re-run; it doesn't need to re-ingest documents — storage is persistent.

5.6 Hands-on 2 — pgvector on Supabase free tier Supabase is a free hosted Postgres service up to 500MB. It comes with pgvector ready.

Step 1 — create account Go to supabase.com, sign in, create a project. Save: URL, Anon Key, Service Role Key.

Step 2 — enable pgvector In the SQL Editor: CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE chunks (

id BIGSERIAL PRIMARY KEY, content TEXT, embedding VECTOR(1536(, metadata JSONB );

CREATE INDEX ON chunks USING hnsw )embedding vector_cosine_ops);

Step 3 — insert from Python pip install psycopg2-binary File: pgvector_demo.py """Insert and query pgvector via Supabase."""

import os, psycopg2 from openai import OpenAI from dotenv import load_dotenv

load_dotenv((

oa = OpenAI)( conn = psycopg2.connect(os.getenv)"PG_URL")( cur = conn.cursor)(

docs = ] "Software engineering depends on clean architec "AI helps engineers write code.",

"Data science benefits from machine learning.", [ embs = oa.embeddings.create( model="text-embedding-3-small", input=docs (.data for d, e in zip)docs, embs(: cur.execute)

"INSERT INTO chunks (content, embedding) VA (d, e.embedding), ) conn.commit)(

# Query q = "How does AI relate to programming?"

q_e = oa.embeddings.create( model="text-embedding-3-small", input=]q[ (.data]0[.embedding cur.execute)

"SELECT content, 1 - (embedding <=> %s::vector) "FROM chunks ORDER BY embedding <=> %s::vector (q_e, q_e), ) for row in cur.fetchall)(: print(f"}row]1[:.3f{

}row]0[{")

Explanation: the <=> operator in pgvector is cosine distance. We subtract from 1 to get cosine similarity. We sort ascending (closest first).

5.7 Convert rag_basic.py to persistent Chroma In Chapter 2 we used in-memory Chroma. Now we update Project 1 to persist:

Change two lines # before db = chromadb.Client)( collection = db.create_collection("book"(

# after db = chromadb.PersistentClient)path="./chroma_db"( collection = db.get_or_create_collection)"book") And to avoid re-ingestion on every run: if collection.count)( == 0: # ... ingest pipeline here ... collection.add(...) These updates take the project from "experimental prototype" to "daily-usable tool."

5.8 Performance comparison We tested three databases on 100K vectors (1,536-d), 100 queries. Query

Database Setup Insert Chroma 0s 8s 35ms 12s 42ms 10s (Docker) 5s

18ms 800MB 25ms n/a pgvector Qdrant 30s (Supabase)

Pinecone 60s (signup)

(p95)

20s (network)

Memory 1.2GB serverside Conclusion: for prototypes, Chroma. For mid production, pgvector or Qdrant. For scale, Pinecone or Qdrant cluster.

5.9 Architecture diagram RAG Application Layer (Python / Node) │

┌─────────────┴─────────────┐ │ Vector DB Client │ │ (chroma / pinecone /

│ │ qdrant / pgvector ...(

│ └─────────────┬─────────────┘ │ ▼ ┌─────────────────────────────┐ │

Vector Database │ │ │ │ ┌─────────────────────┐ │ │ │ HNSW Index

│ │ │ │ )multi-layer │ │ │ │ skip-graph(

│ │ │ └─────────────────────┘ │ │ ┌─────────────────────┐ │ │

│ Document Store │ │ │ │ )raw text, IDs, │ │ │ │ metadata, JSONB) │

│ │ └─────────────────────┘ │ │ ┌─────────────────────┐ │ │ │

Filter Engine │ │ │ │ )metadata-aware)

│ │ │ └─────────────────────┘ │ └─────────────────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الرابع
 تمرين  ٢٠ — )★( ١دقيقة

**الهدف:** تجربة استراتيجيات التقطيع ومالحظة الفروق البصرية. نص عربي طويل (مقال  10–5صفحات). المتطلباتّ :

النص.

**المهمّة:** نفّذ  fixedو recursiveو sentenceعلى نفس ّ اطبع لكل استراتيجية :عدد المقاطع ،طول مقطع ،قصر مقطعّ ،ول مقطعين. الملفnotes/ch04-ex1-visual.md : اختبار النجاح: 
- جدول بأربعة عمدة لكل استراتيجية. ي استراتيجية يبدو ن مقاطعها مفهومة كثر للقارئ 
- مالحظة شخصيةّ « : البشري؟» تلميح :انسخ المقاطع العشرة األولى لكل استراتيجية والصقها لتقارن. المرجع :فقرات .٤.٤ — ٤.٢

تمرين  ٢٠ — )★( ٢دقيقة للنص العربي.

**الهدف:** ضبط معايير recursive ّ المتطلبات :كود  recursiveمن الفصل.

**المهمّة:** عدّل  recursive_chunkليستخدم فواصل عربية نص يحوي قوائم مرقّمة عربية .قارن النتيجة إضافية ، :؛ ۔ )( .شغّله على ّ مع النسخة االفتراضية.

الملف-notes/ch04-ex2 + recursive_arabic.py : result.md اختبار النجاح: 
- كود يحفظ القوائم المرقّمة كوحدات. نص بقائمة من  5عناصر — ال تنكسر. 
- اختبار على ّ تلميح :ترتيب الفواصل مه ّم .ضع \ n\nوالً ،ثم \ ،nثم عالمات الجمل. المرجع :فقرة  ٤.٣و.٤.٨

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** بناء  semantic chunkerوقياس تكلفته. المتطلبات.OpenAI API key :

**المهمّة:**  .1نفّذ  semantic_chunkكامالً. نص  5,000توكن .س ّجل :عدد المقاطع ،الزمن ،التكلفة .2شغّله على ّ (بالدوالر).

النص .قارن. .3شغّل  recursiveعلى نفس ّ ّ يستحق  semanticتكلفته اإلضافية؟». .4اكتب فقرة« :متى الملف-notes/ch04-ex3 + semantic_chunker.py : .tradeoff.md اختبار النجاح: 
- semanticينتج عددا ً قل من المقاطع (عادةً). 
- التكلفة محسوبة بثالث منازل عشرية. 
- توصية واضحة. تلميح ()time.perf_counter :للزمن .التكلفة = )عدد التوكنات .1M) * 0.02 / المرجع :فقرة .٤.٥

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء «مقايس تقطيع» يختار تلقائيا ً األفضل لكل وثيقة. المتطلبات :كل االستراتيجيات األربع تعمل  golden Q-A +للوثيقة.

ابن  chunk_optimizer.pyبالخصائص: المهمةِ : .1يأخذ مسارا ً لـ  + PDFملف  JSONبأسئلة ذهبية. يجرب ربع استراتيجيات. ّ .2 يجرب  3معايير مختلفة (،size 300/500/800 .3لكل استراتيجيةّ ، .)threshold 0.4/0.55/0.7 .4يحسب  Recall@5لكل توليفة. .5يكتب تقريرا ً بأفضل توليفة  +جدول كامل. الملف.report.md + chunk_optimizer.py : اختبار النجاح: 
- ينتج  12صفا ً في جدول النتائج (.)3 × 4 
- يبرز التوليفة الفائزة بنجمة. 
- زمن اإلنجاز يُأطبع لكل توليفة. كرر ضمن  forمتداخلينّ . خزن النتائج في  .DataFrameاطبع بـ تلميحّ : .markdown المرجع :كامل الفصل ،خاصة .٤.٩

التقييم الذاتي ☐ عرف خمس استراتيجيات تقطيع و قصر مقارنة بينها. ☐ ستطيع كتابة دالة  recursive_chunkمن ذاكرتي. ّ تستحق تكلفتها. ☐ عرف متى semantic صصة. ☐ عالج بياناتي العربية بفواصل مخ ّ ☐ قيّم استراتيجية تقطيع بـ  Recall@5رقمياً ،ال تخميناً. وهللا الموفّق.

الفصل الخامس — قواعد البيانات المتجهية عدَدًا﴾ — الجن٢٨ : ص ٰى ُك َّل َ ش ْيءٍ َ ﴿وأَحْ َ َ

٥.١ما الذي تفعله قاعدة البيانات المتجهية؟ نص نقطة في فضاء عالي األبعاد .حين تذ ّكر مثال الخريطة من الفصل الثالث :كل ّ حوله إلى نقطة ،وتسأل« :ما قرب  Nنقاط لي؟». تأتي بسؤال ،ت ُأ ّ السؤال يبدو سهالً .لكن مع  10ماليين نقطة في  1,536بعداً ،الحساب الساذج (مقارنة كل نقطتين) يستغرق ثواني ،ال جزاء من الثانية. قاعدة البيانات المتجهية هي قاعدة بيانات مص ّممة لح ّل هذا السؤال بسرعة ،عبر فهارس ذكية تختصر البحث.

٥.٢ما الذي يجب أن تختار به القاعدة؟ ثالثة معايير حقيقية:

: حجم البيانات.أ .JSON  حتى ملف،ي شيء يعمل ّ →  متجه100,000 < 
- .100K — 1M → Chroma، Qdrant، pgvector 
- .1M — 100M → Pinecone، Weaviate، Qdrant cluster 
- . عالي الحجمPinecone  و،100M+ → Milvus، Vespa 
- : قيود النشر.ب .Pinecone → )managed( 
- ُأمدار بالكامل .Weaviate، Qdrant، Milvus → ً 
- مفتوح و ُأمدار ذاتيا .Chroma، LanceDB → )
- محلي تماما ً (ال خادم .Postgres → pgvector 
- مدمج مع : الميزانية.ج .Supabase free tier  علىpgvector ،ً محلياChroma → 
- صفر Qdrant cloud، Pinecone → )شهر/$50–10( 
- ميزانية صغيرة .starter .
- ميزانية مفتوحة → اختر بحسب الحاجة

٥.٣المنافسون الرئيسيون في 2026 Chroma ٥.٣.١ اإليجابيات :بسط ما يكون ،pip install chromadb .اكتب 5 سطر ،تعمل .مثالية للنماذج األولية والتعلّم. السلبيات :غير مناسبة فوق  1Mمتجه .األداء التشغيلي تحت الحمل العالي محدود. ي نموذج ّولي. عند استخدامها Project 1 :في الفصل السادسّ ،

Pinecone ٥.٣.٢ اإليجابياتُ :أمدارة بالكامل .ال تنشر خادماً ،ال تُأصلح عطاالً .مقياسية ممتازة. تنطلق بسرعة. السلبيات :مكلفة (/+70$شهر للمستويات اإلنتاجية) .إغالق المصدر .تربط نفسك بمزود. ّ عند استخدامها :عميل عنده  100K — 10Mوثيقة ،ميزانية مقبولة ،يريد نشرا ً سريعاً.

Weaviate ٥.٣.٣ اإليجابيات :مفتوحة المصدر .تدعم البحث الهجين (متجهي  +كلمات مفتاحية) خارج الصندوق .متاحة محليا ً وسحابياً .وحدات مدمجة لـ .OpenAI/Cohere السلبيات :منحنى تعلّم على من  .Chromaتحتاج  Dockerللنشر المحلي. عند استخدامها :مشاريع متوسطة-إنتاجية ،حين تريد البحث الهجين دون تعقيد.

Qdrant ٥.٣.٤ اإليجابيات :مكتوبة بـ  ،Rustسريعة جداً .مفتوحة المصدر ،سحابة ُأمدارة بسعر معقول .واجهة  Pythonنظيفة. السلبيات :مجتمع صغر من  .Pineconeوثائق جيّدة لكن ليست شاملة. عند استخدامها :عندما تحتاج دا ًء عاليا ً ولكن بميزانية معقولة.

pgvector ٥.٣.٥على PostgreSQL اإليجابيات Postgres :الذي يستخدمه عميلك صالً يصبح قاعدة بيانات متجهية بإضافة  .CREATE EXTENSION vectorال خادم إضافي .تكامل مباشر مع البيانات األخرى SQL .كامل.

صصة فوق  5Mمتجه. السلبيات :األداء ق ّل من القواعد المتخ ّ عند استخدامها :كل الحاالت التي يكون فيها  Postgresموجوداً ،و تحتاج JOINsعلى بيانات تقليدية.

Milvus ٥.٣.٦ اإليجابياتُ :أمص َّممة لـ مليارات المتجهات .بنية ّ موزعة ،تتح ّمل حمالً صناعياً. السلبيات :نشر معقّد ( ،Kubernetesإدارة عميقة) overkill .للمشاريع المتوسطة. عند استخدامها :مشاريع جدية واسعة ( +10Mمستخدم +100M ،وثيقة).

٥.٤أنواع الفهارسHNSW، IVF، Flat : ي قاعدة بيانات متجهية ،هناك خيار للفهرس المستخدم .الفهرس هو هيكل داخل ّ البيانات الذي يختصر البحث.

Flat ٥.٤.١ ال فهرس .مقارنة شاملة .دقّة  ،%100بطيء .مناسب فقط حتى ~ 50Kمتجه.

IVF )Inverted File( ٥.٤.٢ يج ّمع المتجهات المتقاربة في «خاليا» .البحث يقتصر على عدد محدّد من الخاليا األقرب .سريع ،دقّة .%98–95

HNSW )Hierarchical Navigable Small ٥.٤.٣ )World يبني رسما ً بيانيا ً متعدّد الطبقات :الطبقة العليا قليلة العقد ،الطبقة الدنيا كل العقد. البحث يبد من األعلى ثم ينزل .سريع جداً ،دقّة  .%99–97الخيار االفتراضي في معظم القواعد. القاعدة العملية :اختر  HNSWما لم تكن لديك بيانات <  Flat( 10Kبسط) و >  IVF( 100Mحكم في استهالك الذاكرة).

٥.٥ورشة  Chroma — ١محليا ً في  5دقائق اإلعداد pip install chromadb

الكود chroma_demo.py :ملف rsistent Chroma store: build once, query forever"""

import chromadb from openai import OpenAI ()oa = OpenAI Persistent client (saves to disk) .1 # db = chromadb.PersistentClient(path="./chroma_db") )col = db.get_or_create_collection ,"name="my_docs ,metadata=}"hnsw:space": "cosine"{ (

Add some documents .2 # [ = docs ,"."صنعاء عاصمة الجمهورية اليمنية

,"."تعز ثاني أكبر مدن اليمن ,"."البن اليمني من أجود أنواع البن في العالم ,".ّ ّر مستقبل العمل الحر "الذكاء االصطناعي يغي ] )embs = oa.embeddings.create model="text-embedding-3-small", input=docs data.( )col.add ,ids=]f"d}i{" for i in range(len(docs))[ ,documents=docs ,embeddings=]e.embedding for e in embs[ (

Query .3 # " = "ما عاصمة اليمن؟q )q_emb = oa.embeddings.create model="text-embedding-3-small", input=]q[ data]0[.embedding.( = col.query(query_embeddings=]q_emb[, n_results=2) print(res]"documents"[]0[)

النتيجة:

['صنعاء عاصمة الجمهورية اليمنية' ,'.تعز ثاني أكبر م شغّل اآلن .بعد التشغيل ،سيظهر مجلد  ./chroma_dbعد التشغيل ،لن يحتاج إعادة استيعاب الوثائق — التخزين دائم.

٥.٦ورشة  pgvector — ٢على Supabase free tier Supabaseخدمة استضافة  Postgresمجانية حتى  .500MBتأتي بـ pgvectorجاهزة.

الخطوة  — ١إنشاء الحساب اذهب إلى  ،supabase.comس ّجل دخول ،نشئ مشروعاً .س ّجل،URL : .Anon Key، Service Role Key

الخطوة  — ٢تفعيل pgvector في :SQL Editor ;CREATE EXTENSION IF NOT EXISTS vector

) CREATE TABLE chunks ,id BIGSERIAL PRIMARY KEY ,content TEXT ,embedding VECTOR(1536) metadata JSONB ;(

CREATE INDEX ON chunks ;USING hnsw (embedding vector_cosine_ops)

— اإلدراج من بايثون٣ الخطوة pip install psycopg2-binary pgvector_demo.py :ملف """.Insert and query pgvector via Supabase"""

import os, psycopg2 from openai import OpenAI from dotenv import load_dotenv

()load_dotenv ()oa = OpenAI conn = psycopg2.connect(os.getenv("PG_URL")) ()cur = conn.cursor

[ = docs ,"."هندسة البرمجيات تعتمد على البنية النظيفة "الذكاء االصطناعي يساعد المهندسين في كتابة الكود ّ ,".تعلم اآللة "علم البيانات يستفيد من ] )embs = oa.embeddings.create model="text-embedding-3-small", input=docs data.( :for d, e in zip(docs, embs) )cur.execute

hunks (content, embedding) VALUES (%s, %s)" ,(d, e.embedding) ( ()conn.commit

Query # " = "ما عالقة الذكاء االصطناعي بالبرمجة؟q )q_e = oa.embeddings.create model="text-embedding-3-small", input=]q[ data]0[.embedding.( )cur.execute

, 1 - (embedding <=> %s::vector) AS similarity"

unks ORDER BY embedding <=> %s::vector LIMIT 3" ,(q_e, q_e) ( :()for row in cur.fetchall print(f"}row]1[:.3f{

}row]0[{")

لنحصل1  نطرح من.cosine distance  هوpgvector  عامل >=< في:شرح .)ً نرتّب تصاعديا ً (األقرب ّوال.cosine similarity على

Chroma  إلىrag_basic.py  تحويل٥.٧ persistent اآلن نُأحدّث المشروع األول. في الذاكرةChroma  استخدمنا،في الفصل الثاني :ليحفظ

تغيير سطرين فقط قبل# ()db = chromadb.Client collection = db.create_collection("book")

بعد# db = chromadb.PersistentClient(path="./chroma_db") collection = db.get_or_create_collection("book") :و لمنع إعادة االستيعاب في كل تشغيل :if collection.count() == 0 ... ingest pipeline here ... # (...)collection.add

هذه التحديثات تنقل المشروع من «نموذج تجريبي» إلى أداة قابلة لالستخدام اليومي.

٥.٨مقارنة األداء اختبرنا ثالث قواعد على  100Kمتجه ( 1,536بعداً) 100 ،استعالم. القاعدة

إدراج إعداد 0 Chromaثانية استعالم ( )p95الذاكرة 8s 35ms 1.2GB

12s 30s )Supabase( pgvector 42ms على الخادم 5s 18ms 800MB Qdrant

(10s )Docker 60s )signup( Pinecone ( 20sشبكة) 25ms ال تدفع الخالصة :للنماذج األولية .Chroma ،لإلنتاج المتوسّط pgvector ،و .Qdrant للنطاق الكبير Pinecone ،و .Qdrant cluster

٥.٩المخ ّ طط المعماري )RAG Application Layer (Python / Node │ ┌─────────────┴─────────────┐

│ Vector DB Client │ │ / chroma / pinecone)

│ │ (... qdrant / pgvector │ ┘─────────────┬─────────────└ │ ▼ ┐─────────────────────────────┌ │

Vector Database │ │ │ │ ┐─────────────────────┌ │ │ │ HNSW Index

│ │ │ │ multi-layer)

│ │ │ │ (skip-graph │ │ │ ┘─────────────────────└ │ │ ┐─────────────────────┌

│ │ │ Document Store │ │ │ │ ,raw text, IDs)

│ │ │ │ (metadata, JSONB │ │ │ ┘─────────────────────└ │ │ ┐─────────────────────┌

│ │ │ │ Filter Engine │ │ │ │ │ )(metadata-aware │ └─────────────────────┘

│ └─────────────────────────────┘

</div>

---

[← Ch 3](chapter-03.md) · [Home](README.md) · [Ch 5 →](chapter-05.md)
{% endraw %}
