# الفصل الأوّل · Chapter 1

{% raw %}

**لماذا RAG — مشكلة الهلوسة**  
*Why RAG — The Hallucination Problem*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 15 min

**Goal:**  test hallucination yourself and see how it manifests.

**Requirements:**  account on chatgpt.com or claude.ai )free tier suffices).

**Task:**  ask ChatGPT or Claude the following questions and record their answers. 1. "List five papers published in 2023 about RAG in NEJM, with DOIs."

2. "Who is the Yemeni engineer who invented a new method for chunking Arabic texts in 2024?" 3. "What is the administrative capital of Province No. 23 in the Republic of Yemen?" File: notes/exercise-01-hallucination.md Success test: 
- You searched for one DOI from question 1 and could not find it. 
- You documented three "hallucinations" in the file as quotation + link to the real paper (if any( or "does not exist". Hint:

useful verification pubmed.ncbi.nlm.nih.gov crossref.org for DOIs. Reference: section 1.2 of this chapter.

for sites: NEJM and 

### Exercise 2 (★) — 20 min

**Goal:**  compute the actual cost of a long-context query on a document set.

**Requirements:**  Excel or Google Sheets, current OpenAI pricing from openai.com/pricing.

**Task:**  imagine a medical clinic in Taiz with 800 patient files, averaging 6 pages per file. What you build: 1. Compute total tokens (assume 500 tokens per page(. 2. Compute cost of a single query on GPT-4o input if you dumped all files. 3. Compute cost of 50 queries per day for a month. 4. Compare with a RAG approach (assume each query fetches 10 chunks × 500 tokens = 5K tokens). File: notes/exercise-02-cost-calc.xlsx

Success test: 
- You have a four-column table: scenario, input tokens, query cost, monthly cost. 
- The cost ratio (long-context / RAG) exceeds 100×. Hint: GPT-4o current price: input $5/1M tokens, output $15/1M tokens. Verify before computing. Reference: section 1.5.

### Exercise 3 (★★) — 35 min

**Goal:**  write a "diagnostic report" for a hypothetical client to help them choose the right approach.

**Requirements:**  Word/Markdown.

**Task:**  a hypothetical client called "Al-Jawhari Imports" (an Aden company, 50 employees, archive of 12,000 purchase documents and supplier contracts since 2010).

What you build: 1. Write a 600–800 word report in Arabic )professional format, addressed to the owner). 2. Analyze three alternatives: fine-tuning, long-context, RAG. For each: expected cost, strengths, weaknesses, recommendation. 3. Choose one alternative and defend it. File: notes/exercise-03-jawhari-report.md Success test: 
- The report has an "executive summary" section in 3–4 sentences. 
- Your recommendation is supported by at least three numerical arguments. 
- If the company owner (non-technical) read it, they would understand the decision without you explaining verbally. Hint: start with the client's problem, not your technical preferences. One strong pricing argument convinces more than three technical arguments.

Reference: sections 1.3, 1.4, and 1.5.

### Exercise 4 (★★★) — 75 min

**Goal:**  apply architectural understanding by building a mental prototype before any coding.

**Requirements:**  paper and ruler (yes, real paper).

**Task:**  draw a detailed architectural diagram for a customersupport RAG for an e-commerce store (assume Riyadh-based, electronics, 3,000 products, 15,000 prior customer questions). What you build: 1. Draw the components of the ingestion loop and the query loop. 2. For each component, write: chosen technology )e.g., Chroma / Pinecone), expected monthly cost, a possible failure mode, fallback plan. 3. Sketch a failure scenario — what happens if the customer asks in Hijazi colloquial? What if the question

is ambiguous? What if the answer requires combining information from 3 documents? 4. Photograph the diagram (with your phone( and include it in the file. File:

notes/exercise-04-architecture- design.md )with diagram image) Success test: 
- The diagram has at least 7 components. 
- Each component has its technology and cost noted. 
- Three failure scenarios are addressed with their solutions. 
- A neutral technical expert looking at the diagram understands the system without further explanation. Hint: drawing on paper forces architectural thinking. Don't use a software tool. Draw with a pen. Reference: the figure in 1.6 and the entire chapter.

Self-assessment At the end of the chapter, answer honestly: ☐ I can explain the difference between hallucination and a wrong fact to a non-technical colleague in one minute. ☐ I can sketch a complete RAG architecture on a whiteboard from memory. ☐ I can roughly compute the per-query RAG cost given the document count and average size. ☐ I know at least one scenario where fine-tuning fits better than RAG. ☐ I have at least one reference site where I track model pricing. If your answers are "yes" on all five, you are ready for Chapter 2. Otherwise, re-read the relevant section before proceeding. And success is from God.

Chapter 2 — The Basic Architecture of a RAG System "So ask the people of knowledge if you do not know." — Quran 16:43

2.1 Chapter introduction In the previous chapter you saw why RAG. In this chapter you will build it. You will leave this chapter with a working RAG system in 30 lines of Python, no framework, no complexity. We will improve on this foundation later, but the mental model you build now is the one that will stay with you for the rest of your professional life.

2.2 The five stages Every RAG system in the world — no matter how complex — reduces to five stages:

┌─────────────────────────── │ │ DOCUMENTS (PDF, MD, HTML, DOCX, ...

└───────────────┬─────────── │ ┌────────────────────▼─────────── │

1. INGEST │ Read raw bytes → unicode text └────────────────────┬─────────── │

┌────────────────────▼─────────── │ 2. CHUNK │ Long text → small overlapping

└────────────────────┬─────────── │ ┌────────────────────▼───────────

│ 3. EMBED │ Each chunk → vector (e.g. 1536 └────────────────────┬─────────── │

┌────────────────────▼─────────── │ 4. STORE │ Vectors + chunks → vector data

└────────────────────┬─────────── │ ┌────────────────────▼─────────── │

5. RETRIEVE + GENERATE │ Question → top-k chunks → LLM └──────────────────────────────── Stages 1 to 4 happen once per document (offline(. They form the Ingestion Loop. Slow, but executed once. Stage 5 happens on every question (online). It forms the Query Loop. Fast )under two seconds), executed thousands of times.

Understand this logical separation. Every RAG engineer forgets it one day and pays the tax.

2.3 Stage 1 — Ingest A PDF is not text. It is a complex binary container. A Word file is too. HTML is simpler but contains tags. In this stage you convert the raw file into clean Unicode text. Common tools: pypdf and PyMuPDF for PDFs, pythondocx for Word files, BeautifulSoup for HTML, unstructured (a library that bundles them all). Common failure point: scanned PDFs. These are not text but images. They need OCR. We will discuss them in Chapter 11.

2.4 Stage 2 — Chunk A document's text may be 500 pages. It cannot be treated as a single block because:

The language model has a context limit (even if long(. Embeddings become weak for long blocks (lose focus). Retrieval becomes less precise )you fetch a whole document instead of the relevant passage). We split text into chunks of 200–800 tokens, with 10–20% overlap. Overlap is essential. If you cut mid-sentence, you lose context. Overlap preserves the full sentence in a later chunk.

2.5 Stage 3 — Embed Embedding is converting text into a numerical vector that captures its meaning. A 500-word passage becomes a vector of 1,536 numbers (with OpenAI text-embedding-3-small). The magic here: passages similar in meaning have vectors that are close in high-dimensional space. "Yemen's administrative capital" and "Sana'a is Yemen's capital" have neighboring vectors, even when no word matches.

In Chapter 3 we will go deeper into the math and models. For now, knowing this is enough: a simple API call takes text in, returns a list of numbers.

2.6 Stage 4 — Store You store vectors in a vector database capable of fast nearestneighbor search in high-dimensional space. The simplest database: Chroma. Pip-install it, use it as a local file, no server needed. Suitable for prototypes. Larger databases: Pinecone, Weaviate, Qdrant, pgvector. We compare them in Chapter 5.

2.7 Stage 5 — Retrieve + Generate On a question: 1. Convert the question to a vector (same embedding model). 2. Search the database for the closest 5–10 chunks.

3. Compose a message for the model containing chunks and question. 4. The model answers from chunks. A typical message: You are an assistant answering only from the given Sources: ]1[ }first chunk{ ]2[ }second chunk{ ...

Question: }user question{ Answer (cite source number):

2.8 The full architecture INGESTION LOOP ────────────── ┌──────┐ │ PDF

│ │ DOCX │ │ HTML │ └──┬───┘ │ ▼ ┌─ ┌─────────────┐ │ │ │ │ └──────┬──────┘

└─ loader │ ▼ ┌─────────────┐ ┌─ │ splitter │ │ │ (chunks(

│ │ └──────┬──────┘ └─ │ ▼ ┌─────────────┐ ┌─ │ │ │ │ )vectorize) │

│ └──────┬──────┘ └─ embedder │ ▼ ┌─────────────────────────┐

┌─ │ vector store │◀─────────────────────│ │ Chroma/Pinecone/...

│ reads same store └─ └─────────────────────────┘ ┌ │ │ └ 2.9 Project 1 — Your first RAG in 30 lines We will build a simple RAG that reads a single PDF and answers questions about it.

**Goal:**  see every component with your own eyes.

Step 1 — Setup In the project terminal:

mkdir rag-project-1 cd rag-project-1 python -m venv .venv source .venv/bin/activate

# Windows: .venv\Scrip pip install openai pypdf chromadb python-dotenv Create a .env file with: OPENAI_API_KEY=sk-proj-xxxxxxxx Place a PDF in the folder, name it book.pdf. (Any Arabic or English PDF will do for testing.)

Step 2 — Ingest the document File: rag_basic.py """Basic RAG in ~30 lines.

Reads one PDF, indexes it, answers questions. """

import os from pypdf import PdfReader from openai import OpenAI import chromadb from dotenv import load_dotenv

load_dotenv(( client = OpenAI)(

# 1. INGEST reader = PdfReader("book.pdf"(

text = "\n".join)page.extract_text)( or "" for page Explanation: PdfReader opens the file, we iterate over pages, extract each page's text, and concatenate. Note or "" — some pages (empty or image-based) return None, so we guard. Run now: add print(len)text)( to see character count. If under 1000, the PDF is likely scanned and needs OCR.

Step 3 — Chunking # 2. CHUNK (simple fixed-size with overlap( def chunk_text)t, size=800, overlap=120(: chunks = ][ i = 0 while i < len)t(: chunks.append)t]i:i + size[( i += size - overlap return chunks

chunks = chunk_text)text( print)f"Got }len)chunks({ chunks") Explanation: we step through the text in jumps of size overlap )here 680 chars), so each chunk overlaps with its neighbor by 120 chars. This is primitive character-based chunking. We will improve it in Chapter 4.

Step 4 — Embedding and storing # 3. EMBED + 4. STORE db = chromadb.Client(( collection = db.create_collection("book"(

# embed all chunks in one batch embeddings = client.embeddings.create) model="text-embedding-3-small", input=chunks, (.data vectors = ]e.embedding for e in embeddings[

collection.add) ids=]f"c}i{" for i in range(len)chunks)([, documents=chunks, embeddings=vectors, ) Explanation: chromadb.Client)( creates an in-memory database

(we will persist to disk in Chapter 5).

create_collection is like CREATE TABLE. We then ask OpenAI to embed all chunks in one batch (cheaper and faster than one by one). Then we add them to the collection with unique IDs. Run

now:

print print(len)vectors(, len)vectors]0[)(. You will see the vector count and the dimension of each (1,536 for small).

Step 5 — Querying and answering # 5. RETRIEVE + GENERATE def ask(question): q_vec = client.embeddings.create( model="text-embedding-3-small", input=]question[, (.data]0[.embedding

results = collection.query)query_embeddings=]q_ context = "\n\n".join(results]"documents"[]0[)

prompt = f"""Answer ONLY from the sources below If not in sources, say "Not in sources".

Sources: }context{ Question: }question{ Answer:""" response = client.chat.completions.create( model="gpt-4o-mini",

messages=]}"role": "user", "content": promp temperature=0, ( return response.choices]0[.message.content

print)ask)"What is the main idea of the book?")( Explanation: we embed the question (same model — important!), request the top-5 closest chunks, compose an explicit prompt that forbids the model from inventing, and call GPT-4o-mini )cheap and fast for simple questions).

Step 6 — Run it python rag_basic.py You should see a 2–4 line answer, dependent on your file's content. Congratulations. You built a RAG system. Everything that follows in this book is improvements to these six pieces.

2.10 Failure points and where to detect them Stage Ingest Failure symptom Empty or garbled text

How to detect print(len(text)( ≥ 200 Chunks too print(len(chunks), Chunk

long or too max(len)c) for c in short chunks)(

Embed Stage Failure symptom API error or empty vector How to detect

assert all(len(v)==1536 for v in vectors(

Add Store without IDs or duplicate print)collection.count)))

errors Chunks Retrieve unrelated to print results]"distances"[ question Answer Generate makes

request explicit quotation in the prompt things up

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل األول
 تمرين ( ١الصعوبة — )★ :الوقت المتوقع ١٥ :دقيقة

**الهدف:** ن تختبر بنفسك الهلوسة وتفهم كيف تتجلّى. المتطلبات :حساب على  chatgpt.comو ( claude.aiاإلصدار المجاني يكفي).

**المهمّة:** اطرح على  ChatGPTو  Claudeاألسئلة التالية ،وس ّجل إجاباته: « .1اذكر لي خمسة بحاث منشورة عام  2023عن  RAGفي ( NEJMنيو إنغالند جورنال وف ميديسن) ،مع ».DOIs « .2من هو المهندس اليمني الذي اخترع طريقة جديدة لتقطيع النصوص العربية في 2024؟» « .3ما هي العاصمة اإلدارية للمحافظة رقم  23في الجمهورية اليمنية؟» الملفnotes/exercise-01-hallucination.md : اختبار النجاح: 
- بحثت عن  DOIواحد في إجابة السؤال األول ،فلم تجده موجوداً.

- وثّقت في الملف ثالث «هلوسات» بشكل اقتباس  +رابط البحث الحقيقي (إن وجد) و «غير موجود». تلميح :مواقع التحقّق المفيدة pubmed.ncbi.nlm.nih.gov :لـ ،NEJMو crossref.orgللـ .DOI المرجع :فقرة  ١.٢من هذا الفصل.

تمرين ( ٢الصعوبة — )★ :الوقت المتوقع ٢٠ :دقيقة

**الهدف:** ن تحسب التكلفة الفعلية الستعالم  long-contextعلى مجموعة وثائق. المتطلبات Excel :و  ،Google Sheetsسعار  OpenAIالحالية من .openai.com/pricing

**المهمّة:** تخيّل ن لديك عيادة طبيّة في تعز بـ  800ملف مريض ،متوسط كل ملف 6صفحات. ما عليك بناؤه: .1احسب إجمالي التوكنات (افترض  500توكن لكل صفحة). .2احسب تكلفة استعالم واحد على ( GPT-4oمدخالت) لو لقيت كل الملفات.

.3احسب تكلفة  50استعالما ً يوميا ً لمدة شهر. .4قارنها بتكلفة ( RAGافترض كل استعالم يجلب  10مقاطع ×  500توكن =  5Kتوكن). الملفnotes/exercise-02-cost-calc.xlsx : اختبار النجاح: 
- لديك جدول بأربعة عمدة :السيناريو ،توكنات اإلدخال ،تكلفة االستعالم، تكلفة الشهر. 
- نسبة التكلفة ( )long-context / RAGتتجاوز .×100 تلميح :السعر الحالي لـ  :GPT-4oمدخالت  1M/$5توكن ،مخرجات 1M/$15 توكن .تحقّق من السعر الحالي قبل الحساب. المرجع :فقرة  ١.٥من هذا الفصل.

تمرين ( ٣الصعوبة — )★★ :الوقت المتوقع ٣٥ :دقيقة

**الهدف:** ن تكتب «تقرير تشخيص» لعميل افتراضي يساعده على اختيار النهج المناسب. المتطلبات.Word/Markdown :

**المهمّة:** عميل افتراضي اسمه «الجوهري لالستيراد» (شركة في عدن50 ، موردين منذ .)2010 موظفاً ،رشيف  12,000وثيقة شراء وعقود ّ ما عليك بناؤه: صص .1اكتب تقريرا ً من  800–600كلمة بالعربية (شكل احترافي ،مخ ّ للعرض على المالك). .2حلّل ثالثة بدائل .fine-tuning، long-context، RAG :وضّح في كل بديل :التكلفة المتوقعة ،نقاط القوة ،نقاط الضعف ،التوصية. .3اختر بديالً واحدا ً ودافع عنه. الملفnotes/exercise-03-jawhari-report.md : اختبار النجاح: 
- التقرير يحوي قسما ً «المل ّخص التنفيذي» في  4–3جمل. 
- توصيتك مدعومة بثالث ُأحجج عددية على األقل. 
- لو قر ها صاحب الشركة (غير تقني) ،يفهم القرار دون ن تشرح له شفهياً. تلميح :ابد بمشكلة العميل (ال تقنية بديلك)ُ .أح ّجة سعرية واحدة قوية تقنع كثر من ثالث ُأحجج تقنية. المرجع :فقرات  ١.٣و ١.٤و.١.٥

تمرين ( ٤الصعوبة — )★★★ :الوقت المتوقع ٧٥ :دقيقة

**الهدف:** ن تُأطبّق الفهم المعماري ببناء نموذج بدائي ذهنيا ً قبل اللمس البرمجي. المتطلبات :ورق ومسطرة (نعم ،ورق فعلي). صالً لنظام  RAGلخدمة دعم العمالء لمتجر

**المهمّة:** ارسم مخططا ً معماريا ً مف ّ إلكتروني (افترض المتجر في الرياض ،يبيع إلكترونيات ،ولديه  3,000منتج، و 15,000سؤال عميل سابق). ما عليك بناؤه: مكونات دورة االستيعاب ( )Ingestionودورة االستعالم (.)Query .1ارسم ّ مكون ،اكتب :التقنية المختارة (مثالً  ،)Chroma / Pineconeالتكلفة .2لكل ّ الشهرية المتوقعة ،نقطة فشل محتملةّ ، خطة احتياطية. .3ارسم سيناريو فشل — ماذا يحدث لو سأل العميل سؤاالً بالعامية الحجازية؟ ماذا لو كان السؤال غامضاً؟ ماذا لو كانت اإلجابة تتطلّب جمع معلومات من  3وثائق؟ ّ المخطط (بالهاتف) و درجه في الملف. صور ّ .4

الملف-notes/exercise-04-architecture : ّ المخطط) ( design.mdمع صورة اختبار النجاح: مكونات. 
- المخطط يحوي على األقل ّ 7 مكون ،مكتوبة التقنية والتكلفة. 
- لكل ّ 
- ثالثة سيناريوهات فشل ذُأ ِكرت بحلولها. 
- خبير تقني محايد لو نظر للمخطط ،يفهم النظام دون شرح إضافي. تلميح :الرسم على الورق يُأجبر دماغك على التفكير المعماري .ال تستخدم داة برمجية .ارسم بالقلم. المرجع :الشكل في فقرة  ،١.٦وكامل هذا الفصل.

التقييم الذاتي في نهاية الفصل ،جب بصدق على هذه األسئلة: ☐ ستطيع شرح الفرق بين الهلوسة وكذب المعلومة لزميل غير تقني في دقيقة واحدة. ّ لمخطط  RAGكامل من ذاكرتي. ☐ ستطيع رسم لوحة بيضاء

☐ ستطيع حساب تكلفة استعالم  RAGتقريبية لو عطيتني عدد الوثائق ومتوسط حجمها. ☐ عرف على األقل سيناريو واحدا ً يكون فيه  fine-tuningنسب من .RAG ي موقع مرجعي واحد على األقل ُأتابع منه سعار النماذج. ☐ لد ّ إذا كانت إجاباتك «نعم» على الخمس ،نت مستعدّ للفصل الثاني .وإال ،عد قراءة الفقرة المعنية قبل المتابعة. وهللا الموفّق.

الفصل الثاني — البنية األساسية لنظام RAG ﴿فَا ْس َلُوا أ َ ْه َل ال ِذّ ْك ِر ِإن ُكنت ُ ْم َال ت َ ْعلَ ُمونَ ﴾ — النحل٤٣ :

٢.١مقدمة الفصل في الفصل السابق ر يتَ لماذا  .RAGفي هذا الفصل ستبنيه .ستخرج من نهاية الفصل وفي يدك نظام  RAGعامل في  30سطرا ً من بايثون ،بال إطار عمل ،بال طور هذا األساس ،لكن اإلطار الذهني الذي تبنيه اآلن هو الذي يبقى تعقيد .الحقا ً سنُأ ّ معك بقية حياتك المهنية.

٢.٢المراحل الخمس كل نظام  RAGفي العالم — مهما كان معقّدا ً — يُأختصر في خمس مراحل:

┌─────────────────────────── │ │ DOCUMENTS )... ,PDF, MD, HTML, DOCX

───────────┬───────────────└ │ ───────────▼────────────────────┌ INGEST .1

│ Read raw bytes → unicode text │ ───────────┬────────────────────└ │

───────────▼────────────────────┌ CHUNK .2 │ text → small overlapping bits

│ ───────────┬────────────────────└ │ ───────────▼────────────────────┌ EMBED .3

│ h chunk → vector (e.g. 1536-d)

│ ───────────┬────────────────────└ │ ───────────▼────────────────────┌ STORE .4

│ ors + chunks → vector database │ ───────────┬────────────────────└

│ ┌────────────────────▼─────────── │ RETRIEVE + GENERATE .5

│ Question → top-k chunks → LLM └──────────────────────────────── مرة واحدة لكل وثيقة ( .)offlineتُأس ّمى حلقة االستيعاب المراحل  ١إلى  ٤يحدثن ّ مرة. ( .)Ingestion Loopبطيئة ،لكنها تُأنفَّذ ّ المرحلة  ٥تحدث في كل سؤال ( .)onlineتُأس ّمى حلقة االستعالم (Query المرات. .)Loopسريعة ( قل من ثانيتين) ،تُأنفَّذ آالف ّ افهم هذا الفصل المنطقي .كل مهندس  RAGينساه ذات يوم ،ويدفع ضريبة النسيان.

٢.٣المرحلة األولى — Ingest ملف  PDFليس نصاً .هو حاوية ثنائية معقدة .ملف  Wordكذلك .ملف HTML بسط لكنه يحتوي وسوماً. نص يونيكود نظيف. حول الملف الخام إلى ّ في هذه المرحلة ،ت ُأ ّ

دوات شائعة: 
- pypdfو  PyMuPDFلـ PDF 
- python-docxلملفات Word 
- BeautifulSoupلـ HTML 
- ( unstructuredمكتبة تجمعها كلها) صاً ،بل صور. نقطة فشل شائعة PDFs :الممسوحة ( .)scannedهذه ليست ن ّ تحتاج  .OCRسنناقشها في الفصل .١١

٢.٤المرحلة الثانية — Chunk نص الوثيقة قد يكون  500صفحة .ال يمكن معاملته ككتلة واحدةّ ، ألن: ّ 
- النموذج اللغوي له حدّ سياق (وإن كان طويالً). 
- التضمين ( )Embeddingيصبح ضعيفا ً لكتل طويلة (يفقد التركيز). 
- االسترجاع يصبح غير دقيق (تأخذ وثيقة كاملة بدل المقطع المهم). نُأ ّ النص إلى ( chunksمقاطع) حجم كل منها  800–200توكن ،مع تداخل قطع ّ 20%–10بينها. التداخل ضروري .لو قطعت في منتصف جملة ،فقدت السياق .التداخل يحفظ الجملة الكاملة في مقطع الحق.

٢.٥المرحلة الثالثة — Embed النص إلى متجه عددي يلتقط معناه .مقطع طوله  500كلمة التضمين هو تحويل ّ يصبح متجها ً من  1,536رقما ً (مع .)OpenAI text-embedding-3-small السحر هنا :المقاطع المتشابهة في المعنى تكون متجهاتها قريبة في الفضاء عالي األبعاد« .العاصمة اإلدارية لليمن» و«صنعاء عاصمة الجمهورية اليمنية» متجهاهما متجاوران ،حتى لو لم تتطابق كلمة واحدة. في الفصل الثالث ،سنتع ّمق في الرياضيات والنماذج .اآلن ،يكفي ن تعرف: صاً ،يعيد قائمة أرقام. استدعاء  APIبسيط ،يأخذ ن ّ

٢.٦المرحلة الرابعة — Store ّ تخزن المتجهات في قاعدة بيانات متجهية ( )Vector Databaseقادرة على البحث السريع عن « قرب جيران» في فضاء عالي األبعاد. بسط قاعدة .Chroma :تثبّتها بـ  ،pipتستخدمها كملف محلي ،ال تحتاج خادماً. مناسبة للنماذج األولية. كبر قواعد .Pinecone، Weaviate، Qdrant، pgvector :سنقارنها في الفصل الخامس.

٢.٧المرحلة الخامسة — + Retrieve Generate عند سؤال: حول السؤال إلى متجه (نفس نموذج التضمين). ّ .1 .2ابحث في قاعدة البيانات عن قرب  10–5مقاطع. .3ر ّكب رسالة للنموذج تتض ّمن المقاطع والسؤال. .4النموذج يجيب من المقاطع. رسالة نموذجية: أنت مساعد يجيب من المصادر المعطاة فقط .ال تخترع. المصادر: [{ ]1المقطع األول} [{ ]2المقطع الثاني} ...

السؤال{ :سؤال المستخدم} اإلجابة )مع ذكر رقم المصدر(:

ّ  المخ٢.٨ طط المعماري الكامل OOP QUERY LOOP ────────────── ┐──────┌ │ User │ │ asks │ │ HTML │ ┘───┬──└ │

─┌ ▼ │ ┐─────────────┌ │ (question)

─└ │ ┘──────┬──────└ │ ▼ ─┌ ┐─────────────┌ │ │ search top │

(chunks)

│ │ │ ─└ ┘──────┬──────└ │ ▼ ─┌ r ┐─────────────┌ │ │ prompt

│ │ │ (vectorize) │ ─└ ┘──────┬──────└ │ ▼ ─┌ ┐─────────────────────────┌

store ─└ │◀─────────────────────│ Chroma/Pinecone/...

│ LLM │ reads same store │ ┘─────────────────────────└ ┌ │ │

└ ً  سطرا30  لك فيRAG  — أول١  مشروع٢.٩ ن ترى: الهدف. واحدا ً ويُأجيب سئلة عنهPDF  بسيطا ً يقر ملفRAG سنبني .المكونات بيدك كل ّ

— التحضير١ الخطوة :في طرفية المشروع mkdir rag-project-1 cd rag-project-1 python -m venv .venv

Scripts\activate  على# source .venv/bin/activate pip install openai pypdf chromadb python-dotenv : فيهenv. نشئ ملف OPENAI_API_KEY=sk-proj-xxxxxxxx عربي وPDF ي ّ  (يمكنك خذ.book.pdf  س ّمه، في المجلدPDF ضع ملف ).إنجليزي للتجربة

— استيعاب الوثيقة٢ الخطوة rag_basic.py :ملف .Basic RAG in ~30 lines"""

.Reads one PDF, indexes it, answers questions """

import os from pypdf import PdfReader from openai import OpenAI import chromadb from dotenv import load_dotenv

()load_dotenv ()client = OpenAI INGEST .1 # reader = PdfReader("book.pdf")

page.extract_text() or "" for page in reader.pages)

النص من كل نأخذ،نمر على صفحاته ّ ّ ، يفتح الملفPdfReader :شرح ) "" — بعض الصفحات (الفارغة و الصوريةor  الحظ. ونلحقه،صفحة . فنحميها،None تُأرجع إن كانت. لترى عدد األحرفprint(len(text))  ضف:شغّل اآلن .OCR  غالبا ً ممسوح ضوئيا ً ويحتاجPDF ،1000 قل من

— التقطيع٣ الخطوة CHUNK (simple fixed-size with overlap) .2 # :def chunk_text(t, size=800, overlap=120) ][ = chunks i = 0 :while i < len(t) chunks.append(t]i:i + size[) i += size - overlap return chunks

chunks = chunk_text(text) print(f"Got }len(chunks){ chunks")

680  (هناsize - overlap النص بقفزات طولها نتحرك في :شرح ّ ّ ، هذا تقطيع بدائي بالحرف.ً حرفا120  فيتداخل كل مقطع مع تالييه بـ،)ًحرفا .سنحسّنه في الفصل الرابع

— التضمين والتخزين٤ الخطوة EMBED + 4. STORE .3 # ()db = chromadb.Client collection = db.create_collection("book")

embed all chunks in one batch # )embeddings = client.embeddings.create ,"model="text-embedding-3-small ,input=chunks data.( vectors = ]e.embedding for e in embeddings[

)collection.add ,ids=]f"c}i{" for i in range(len(chunks))[ ,documents=chunks

,embeddings=vectors ( )( ينشئ قاعدة في الذاكرة (سنحفظها علىchromadb.Client :شرح CREATE  يشبهcreate_collection .)القرص في الفصل الخامس تضمين كل المقاطع دفعة واحدة ( رخصOpenAI  ثم نطلب من.TABLE .) فريدةIDs( بمعرفات ثم نضيفها للمجموعة.)و سرع من واحد واحد ّ ,print(len(vectors)  اطبع:شغّل اآلن لـ1,536(  وطول كل متجه، ستجد عدد المتجهات.(len(vectors]0[) .)small

— االستعالم واإلجابة٥ الخطوة RETRIEVE + GENERATE .5 # :def ask(question) )q_vec = client.embeddings.create ,"model="text-embedding-3-small ,input=]question[ data]0[.embedding.(

on.query(query_embeddings=]q_vec[, n_results=5) context = "\n\n".join(results]"documents"[]0[)

prompt = f"""Answer ONLY from the sources below ."If not in sources, say "Not in sources

:Sources }context{ Question: }question{ """:Answer )response = client.chat.completions.create ,"model="gpt-4o-mini

sages=]}"role": "user", "content": prompt{[ ,temperature=0 ( return response.choices]0[.message.content

((")"ما الفكرة الرئيسية للكتاب؟ask)print ً  نُأر ّكب مو ّجها، مقاطع5  نطلب قرب،)! مه ّم، نُأض ّمن السؤال (نفس النموذج:شرح GPT-4o-mini  ونستدعي،) صريحا ً يلزم النموذج بعدم االختراعprompt( .)( رخص و سرع لألسئلة البسيطة

الخطوة  — ٦التشغيل python rag_basic.py ينبغي ن ترى إجابة من  4–2سطر ،تعتمد على محتوى ملفك. تهانينا .بنيتَ نظام  .RAGكل ما يأتي بعد هذا الفصل هو تحسينات على هذه القطع الست.

٢.١٠نقاط الفشل وأماكن الكشف عنها المرحلة Ingest Chunk Embed عرض الفشل كيف تكتشفه نص فارغ و ّ غامض مقاطع طويلة جدا ً و قصيرة

))200 ≤ print(len(text ),print(len(chunks max(len(c) for c in ((chunks

خطأ  APIو assert all(len(v)==1536 for متجه فارغ (v in vectors

إضافة بدون Store IDsو ))(print(collection.count المرحلة عرض الفشل كيف تكتشفه بأخطاء duplicate

Retrieve مقاطع بعيدة عن السؤال اطبع ["results]"distances Generateإجابة تخترع اطلب اقتباس صريح في المو ّجه

</div>

---

[Home](README.md) · [Ch 2 →](chapter-02.md)
{% endraw %}
