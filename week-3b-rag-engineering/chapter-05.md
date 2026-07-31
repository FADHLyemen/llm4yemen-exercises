# الفصل الخامس · Chapter 5

{% raw %}

**قواعد البيانات المتجهيّة**  
*Vector Databases*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 20 min

**Goal:**  deploy persistent Chroma and observe persistence.

**Requirements:**  code from 5.5.

**Task:**  run chroma_demo.py. Re-run it. Notice: does it reembed? Modify code to check collection.count)( and skip insertion when < 0. File: chroma_persistent.py Success test: 
- First run: "Indexed 4 docs". 
- Second: "Already indexed".

- Query works in both cases. Hint: collection.count)( returns int. Reference: sections 5.5 and 5.7.

### Exercise 2 (★) — 25 min

**Goal:**  connect Project 1 to pgvector.

**Requirements:**  Supabase account + ready project.

**Task:**  1. Create the chunks table in Supabase. 2. Convert rag_basic.py to use pgvector instead of Chroma. 3. Query. File: rag_pgvector.py Success test: 
- Ingestion works, actually inserts rows (verify in Supabase Table Editor(.

- Query returns answers of the same quality. Hint:

environment variable PG_URL of the form postgresql:// postgres:PASSWORD@HOST.supabase.co:5432/ postgres. Reference: section 5.6.

### Exercise 3 (★★) — 45 min

**Goal:**  build an abstraction layer that lets you swap databases with one line.

**Requirements:**  Chroma + pgvector working.

**Task:**  write a class VectorStore with a unified interface: class VectorStore: def add(self, ids, docs, embeddings(: ... def query(self, embedding, k=5): ... def count)self): ...

Then two implementations:

ChromaStore and PgvectorStore. Convert rag_basic.py to take a -store chroma|pgvector flag. File: vector_store.py + rag_basic_pluggable.py Success test: 
- The same code works with both DBs. 
- Switching with one flag. 
- Simple unit test: 3 docs, query, gives the same approximate ordering. Hint: put DB choice in __init__ only. Rest of the interface is unified. Reference: sections 5.5 and 5.6.

### Exercise 4 (★★★) — 90 min

**Goal:**  measure two databases' performance on a real budget.

**Requirements:**  Chroma + pgvector + 10K vectors (can be randomly generated).

**Task:**  build bench_vectors.py with: 1. Generate 10,000 random 1,536-d vectors. 2. Insert into both databases. 3. Run 100 random queries. 4. Measure: insertion time, p50/p95 query times, memory (psutil). 5. Print report and plot (matplotlib). File: bench_vectors.py + bench_report.png. Success test: 
- Report contains numerical values only. 
- Box-plot of query times. 
- Recommendation grounded in numbers. Hint:

numpy.random.randn(10_000, 1536).astype("float32"). time.perf_counter)).

Measure with Reference: section 5.8.

Self-assessment ☐ I know six vector databases and can recommend one for each scenario. ☐ I understand the conceptual difference between HNSW, IVF, and Flat. ☐ I can deploy persistent Chroma and migrate a project to it. ☐ I know how to enable pgvector on Supabase and write a cosine query. ☐ I can write an abstraction layer that lets me swap databases. And success is from God.

Chapter 6 — Building a Complete RAG System with LangChain "And We have sent down to you the Reminder so that you may make clear to the people what was sent down to them." — Quran 16:44

6.1 Do we even need a framework? In the previous four chapters, you built RAG without LangChain. Why introduce it now? The case for a framework: It binds RAG components (loaders, splitters, embeddings, stores, retrievers, LLMs( behind a unified interface. It manages failure cases, retries, and caching. It allows swapping models

and databases with one line. It integrates with production tooling (LangSmith for tracing, LangServe for deployment). The case against: Many abstraction layers, hiding what is happening. When things break, deep code is hard to read. Interfaces change rapidly )LangChain is famous for this). Practical rule: use the framework for production projects, write by hand for learning and research prototypes. This chapter was deliberately late: you now understand what happens under LangChain, so you use it consciously. In 2026, langchain has been split into langchain-core, langchain-community, langchain-openai, and so on, to reduce bloat. We'll use the separated packages.

6.2 Composition in LangChain Each step in RAG becomes a composable object:

Stage Ingest Chunk Embed Store LangChain object DocumentLoader (PyPDFLoader, DirectoryLoader, ...( TextSplitter (RecursiveCharacterTextSplitter, ...) Embeddings (OpenAIEmbeddings, CohereEmbeddings, ...) VectorStore )Chroma, Pinecone, PGVector, ...)

Retrieve Retriever )vectorstore.as_retriever)(, ...( LLM ChatModel (ChatOpenAI, ChatAnthropic, ...(

Compose Chain )LCEL: \| operator) LCEL — LangChain Expression Language — uses the | operator to build chains.

6.3 Project 1 — the LangChain edition Recall Project 1 from Chapter 2: Q&A on a folder of PDFs. We rebuild it using LangChain; the result is shorter and stronger.

Setup pip install langchain langchain-openai langchain-ch .env: OPENAI_API_KEY=sk-...

The complete code File: rag_langchain.py """Project 1, LangChain edition."""

from langchain_community.document_loaders import Di from langchain_text_splitters import RecursiveChara

from langchain_openai import OpenAIEmbeddings, Chat from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTempla from langchain_core.runnables import RunnablePassth

from langchain_core.output_parsers import StrOutput from dotenv import load_dotenv

load_dotenv((

# 1. Load loader = DirectoryLoader(

"./docs", glob="*.pdf", loader_cls=PyPDFLoader, ) docs = loader.load)( print(f"Loaded }len(docs){ pages."(

# 2. Split splitter = RecursiveCharacterTextSplitter) chunk_size=800, chunk_overlap=120,

separators=]"\n\n", "\n", " "؟,"." ,""۔, "?", " ( chunks = splitter.split_documents)docs( print)f"Split into }len(chunks){ chunks."(

# 3+4. Embed + Store emb = OpenAIEmbeddings)model="text-embedding-3-smal vs = Chroma.from_documents( chunks, emb, persist_directory="./chroma_lc",

)

# 5. Retrieve + 6. Generate retriever = vs.as_retriever(search_kwargs=}"k": 5{(

llm = ChatOpenAI)model="gpt-4o-mini", temperature=0 prompt = ChatPromptTemplate.from_template("""

Answer from the sources below only. If not present, Sources: }context{

Question: }question{ Answer )cite source number in brackets(:"""(

def format_docs)docs(: return "\n\n".join)

f"]}i+1{[ }d.page_content{" for i, d in enu (

chain = )

}"context": retriever | format_docs, "question" | prompt | llm | StrOutputParser)( (

while True: q = input)"\nQuestion: ").strip)( if q.lower)( in }"exit", "quit"{: break print("\n" + chain.invoke)q)( Run now. Notice how much cleaner the code is. Each stage is an object, and the chain is one connected line.

What is happening }"context": "question":

retriever | format_docs, RunnablePassthrough)){ — input dict. context is computed by passing the question through retriever then format_docs. question passes through unchanged.

| prompt — takes the dict and fills }context{ and }question{ in the template. | llm — takes the filled prompt and sends it to the model. |

StrOutputParser(( — extracts text from the ChatMessage. chain.invoke(q( — runs the chain.

6.4 Adding citations The previous version answers but doesn't show sources. Improvement: def format_with_meta)docs(: out = ][ for i, d in enumerate)docs(: src = d.metadata.get)"source", "?"( page = d.metadata.get)"page", "?"(

out.append)f"]}i+1{[ (source: }src{, page } return "\n\n".join)out(

# same chain but we save retrieved for display def answer_with_sources(q(: docs = retriever.invoke)q(

answer = )prompt | llm | StrOutputParser))(.inv "context": format_with_meta(docs), "questio {( return answer, docs

ans, docs = answer_with_sources)"What is the centra print(ans) print("\n--- Retrieved sources ---"( for i, d in enumerate)docs, 1(: print)f"]}i{[ }d.metadata.get('source','?'){ — Now we print the answer + a list of source filenames.

6.5 Memory management — follow-up questions In a chat app, the second question might depend on the first ("And what about the second author?"). Simple RAG forgets. LangChain offers ConversationalRetrievalChain, or memory can be built manually:

from langchain_core.messages import HumanMessage, A class History: def __init__(self, max_turns=4): self.msgs, self.max = ][, max_turns def add(self, role, content): self.msgs.append)(role, content)( self.msgs = self.msgs]-self.max*2:[ def for_prompt(self(:

return "\n".join)f"}r{: }c{" for r, c in se hist = History)(

prompt2 = ChatPromptTemplate.from_template("""

Answer from sources only. Remember earlier conversa Conversation context: }history{

Sources: }context{ Question: }question{ Answer:"""(

while True: q = input)"\nQuestion: ").strip)( if not q: break docs = retriever.invoke(q(

ans = )prompt2 | llm | StrOutputParser))(.invok "history": hist.for_prompt)(, "context": format_with_meta(docs), "question": q,

{( hist.add)"user", q( hist.add)"assistant", ans) print(ans) Note: long memory (thousands of questions) needs periodic summarization, but for a simple Project 1, 4 turns suffice.

6.6 Failure handling and retries APIs can fail (network, quota). LangChain handles this:

from langchain_core.runnables import ConfigurableFi llm = ChatOpenAI(

model="gpt-4o-mini", temperature=0, max_retries ) For fallback to another model: from langchain_anthropic import ChatAnthropic

primary = ChatOpenAI(model="gpt-4o-mini"(

fallback = ChatAnthropic)model="claude-haiku-4-5") llm = primary.with_fallbacks)]fallback[) If OpenAI fails, it switches to Claude automatically.

6.7 Quick wins Embedding caching from langchain.embeddings import CacheBackedEmbeddi from langchain.storage import LocalFileStore

store = LocalFileStore("./emb_cache"(

cached_emb = CacheBackedEmbeddings.from_bytes_store OpenAIEmbeddings)model="text-embedding-3-small" store, namespace="te3small", ) Each embedding is saved to disk. Later edits don't re-embed unchanged content.

Smart batching OpenAIEmbeddings does batching automatically. But for very large input, adjust chunk_size:

emb = OpenAIEmbeddings(model="text-embedding-3-smal Cost estimation before run import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o-mini"(

total = sum(len(enc.encode)c.page_content)( for c i cost = total / 1_000_000 * 0.02

# text-embedding- print)f"Estimate: }total{ tokens, ~$}cost:.2f{") Print this before starting ingestion — it protects you from a surprise bill.

6.8 Where does the simple version break? The current version works, but in reality you'll face: 
- A question that combines 3 documents: pure embedding may not assemble them all. 
- An ambiguous question: "Tell me about the topic", no keywords. 
- A question with rare words: a product name, a part code. Embeddings don't capture proper nouns well. 
- A question that requires reasoning: "Who is the highestranking person in the research department?" Chapter 7 solves these: hybrid search, reranking, query rewriting.

6.9 Checkpoint — Project 1 v2 You now have: 
- ✅ Project that reads a PDF folder.

- ✅ Chunks them with recursive splitter. 
- ✅ Stores them in persistent Chroma. 
- ✅ Answers with GPT-4o-mini and citations. 
- ✅ Manages a short conversation. 
- ✅ Handles failure with retry + fallback. Commit now: git add rag_langchain.py docs/ chroma_lc/.gitkeep

git commit -m "P1 v2: LangChain RAG with citations, 6.10 LCEL chain architecture user question (str) │ ▼ ┌──────────────────────────────┐ │

RunnableParallel / dict │ │ │ │ ┌────────────┐ ┌────────┐ │ │

│ retriever │ │passthr.│ │ │ └─────┬──────┘ └────┬───┘ │ │ │

│ │ │ ▼ │ │ │ ┌────────────┐ │ │ │ │format_docs │ │ │ │ └─────┬──────┘

│ │ └────────┼──────────────┼──────┘ │ │ ▼ ▼ }context: str, question: str{ │ ▼ ┌──────────────────┐ │

ChatPromptTemplate │ └────────┬─────────┘ │ ▼ ┌──────────────────┐ │

ChatModel │ └────────┬─────────┘ │ ▼ ┌──────────────────┐ │ StrOutputParser

│ └────────┬─────────┘ │ ▼ answer (str)

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الخامس
 تمرين  ٢٠ — )★( ١دقيقة

**الهدف:** نشر  Chroma persistentوتجربة االستمرارية. المتطلبات :كود .٥.٥

**المهمّة:** شغّل  .chroma_demo.pyعد تشغيله .الحظ هل يعيد تضمين ّ ويتخطى الوثائق؟ عدّل الكود ليتحقّق من ()collection.count اإلدراج إن كان > .0 الملفchroma_persistent.py : اختبار النجاح: 
- التشغيل األول.»Indexed 4 docs« : 
- الثاني.»Already indexed« : 
- االستعالم يعمل في كال الحالتين.

تلميح ()collection.count :يُأرجع .int المرجع :فقرة  ٥.٥و.٥.٧

تمرين  ٢٥ — )★( ٢دقيقة

**الهدف:** ربط مشروع  RAGاألول بـ .pgvector المتطلبات :حساب  + Supabaseمشروع جاهز.

**المهمّة:**  .1نشئ جدول  chunksفي .Supabase حول  rag_basic.pyليستخدم  pgvectorبدالً من .Chroma ّ .2 .3استعلم. الملفrag_pgvector.py : اختبار النجاح: 
- االستيعاب يعمل ،يدرج الصفوف فعالً (تحقّق في Supabase Table .)Editor 
- االستعالم يُأرجع نفس النوعية من اإلجابات.

//:postgresql : بشكلPG_URL  متغيّر بيئة:تلميح /postgres:PASSWORD@HOST.supabase.co:5432 .postgres .٥.٦  فقرة:المرجع

دقيقة٤٥ — )★★( ٣ تمرين . بناء طبقة تجريد تسمح بتبديل القواعد بسطر واحد:الهدف . يع َمالنChroma + pgvector :المتطلبات : بواجهة مو ّحدةVectorStore ً  اكتب صفّا:

**المهمّة:** class VectorStore ... :def add(self, ids, docs, embeddings) ... :def query(self, embedding, k=5) ... :def count(self) حول ّ .PgvectorStore  وChromaStore :ثم نسختين منه .store chroma|pgvector--  ليأخذrag_basic.py

الملف+ vector_store.py : rag_basic_pluggable.py اختبار النجاح: 
- نفس الكود يعمل بكال القاعدتين. 
- التبديل بـ  flagواحد. 
- اختبار وحدة بسيط 3 :وثائق ،استعالم ،يعطي نفس الترتيب التقريبي. تلميح :اجعل القاعدة المختارة في __ __initفقط .باقي الواجهة مو ّحد. المرجع :فقرات  ٥.٥و.٥.٦

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** قياس داء قاعدتين على ميزانية حقيقية. المتطلبات Chroma + pgvector + 10K :متجه (يمكن توليدها عشوائياً). ابن  bench_vectors.pyبالخصائص: المهمةِ : .1ولّد  10,000متجه عشوائي  1,536بعداً. .2درجها في كال القاعدتين.

.3شغّل  100استعالم عشوائي. ِ .4قس :زمن اإلدراج ،زمن  p50/p95لالستعالم ،الذاكرة (.)psutil .5اطبع تقريرا ً ومخططا ً (.)matplotlib الملف.bench_report.png + bench_vectors.py : اختبار النجاح: 
- التقرير يحوي رقاما ً عددية ال كثر. 
- مخطط  box-plotألزمنة االستعالم. 
- توصية مبنية على األرقام. تلميح,numpy.random.randn(10_000 : .astype("float32").(1536قِس بـ .()time.perf_counter المرجع :فقرة .٥.٨

التقييم الذاتي ☐ عرف ست قواعد بيانات متجهية و قدر ن وصي بواحدة لكل سيناريو.

☐ فهم الفرق بين  HNSWو IVFو Flatعلى المستوى المفاهيمي. ☐ ستطيع نشر  Chroma persistentونقل مشروع إليها. ☐ عرف كيف فعّل  pgvectorعلى  Supabaseو كتب استعالم .cosine ☐ ستطيع كتابة طبقة تجريد تسمح بتبديل القاعدة. وهللا الموفّق.

الفصل السادس — بناء نظام  RAGكامل بـ LangChain اس َما نُ ِ ّز َل ِإلَ ْي ِه ْم﴾ — النحل٤٤ : ﴿وأَنزَ ْلنَا ِإلَيْكَ ال ِذّ ْك َر ِلتُبَ ِيّنَ ِللنَّ ِ َ

٦.١هل نحتاج إطار عمل أصالً؟ في الفصول األربعة الماضية ،بنيت  RAGبدون  .LangChainلماذا نُأدخله اآلن؟ الح ّجة الستخدام إطار عمل: مكونات ،RAG )loaders، splitters، embeddings، stores 
- يربط ّ )retrievers، LLMsبواجهة مو ّحدة. 
- يدير حاالت الفشل ،إعادة المحاولة ،الـ .caching 
- يتيح التبديل بين النماذج والقواعد بسطر واحد. 
- يتكامل مع األدوات اإلنتاجية ( LangSmithللتتبّع LangServe ،للنشر).

الح ّجة ضدّ: 
- طبقات تجريد كثيرة ،تخفي ما يجري. 
- عند األعطال ،تصعب القراءة في األكواد العميقة. 
- تتغيّر الواجهات بسرعة ( LangChainشهير بهذا). القاعدة العملية :استخدم اإلطار للمشاريع اإلنتاجية ،اكتب يدويا ً للتعلّم والنماذج البحثية .هذا الفصل كان متع ّمدا ً متأخراً :نت اآلن تفهم ما يحدث تحت ،LangChainفتستخدمه بوعي. في  langchain ،2026انقسمت إلى  langchain-coreو langchain-communityو  langchain-openaiو ...لتقليل التض ّخم .سنستخدم الحزم المفصولة.

٦.٢التركيب البنائي في LangChain كل خطوة في  RAGتصبح كائنا ً قابالً للتركيب: المرحلة Ingest

الكائن في LangChain ,PyPDFLoader( DocumentLoader )... ,DirectoryLoader

Chunk LangChain الكائن في المرحلة TextSplitter )... ,RecursiveCharacterTextSplitter( ,OpenAIEmbeddings( Embeddings )... ,CohereEmbeddings )... ,Chroma, Pinecone, PGVector( VectorStore

Embed Store )... ,)(vectorstore.as_retriever( Retriever Retrieve )... ,ChatOpenAI, ChatAnthropic( ChatModel

LLM )operator |\ :LCEL( Chain Compose |  — هو استخدام عاملLCEL — LangChain Expression Language .)chains( لبناء سالسل

LangChain  — النسخة١  مشروع٦.٣ نُأعيد بناءه باستخدام.PDFs  على مجلدQ&A : من الفصل الثاني١ تذ ّكر مشروع . فيصبح قصر و قوى،LangChain

اإلعداد n-openai langchain-chroma langchain-community pypdf :env. ...-OPENAI_API_KEY=sk

الكود الكامل rag_langchain.py :ملف """.Project 1, LangChain edition"""

ocument_loaders import DirectoryLoader, PyPDFLoader ext_splitters import RecursiveCharacterTextSplitter

angchain_openai import OpenAIEmbeddings, ChatOpenAI from langchain_chroma import Chroma

om langchain_core.prompts import ChatPromptTemplate langchain_core.runnables import RunnablePassthrough

angchain_core.output_parsers import StrOutputParser from dotenv import load_dotenv

()load_dotenv Load .1 # )loader = DirectoryLoader ,docs", glob="*.pdf", loader_cls=PyPDFLoader/." ( ()docs = loader.load print(f"Loaded }len(docs){ pages.")

Split .2 # )splitter = RecursiveCharacterTextSplitter ,chunk_size=800, chunk_overlap=120

" ,"?" ," "؟,"." ," "۔,"n\n", "\n\"[=separators ( chunks = splitter.split_documents(docs) print(f"Split into }len(chunks){ chunks.")

Embed + Store .3+4 # = OpenAIEmbeddings(model="text-embedding-3-small") )vs = Chroma.from_documents ,"chunks, emb, persist_directory="./chroma_lc (

Retrieve + 6. Generate .5 # retriever = vs.as_retriever(search_kwargs=}"k": 5{)

lm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

""")prompt = ChatPromptTemplate.from_template ُل "غي ق، إن لم يوجد جواب.أجب من المصادر التالية فقط

:المصادر }context{ }question{ :السؤال (""":(اإلجابة )مع اإلشارة لرقم المصدر بين قوسين

:def format_docs(docs) )return "\n\n".join .page_content{" for i, d in enumerate(docs) (

) = chain format_docs, "question": RunnablePassthrough"{ ()prompt | llm | StrOutputParser |

(

:while True ()strip.(" :سؤالكn\")q = input break :}" "خروج,"exit", "quit"{ if q.lower() in print("\n" + chain.invoke(q)) ّ chain  السلسلة، كل مرحلة كائن. الحظ كم صبح الكود نظف.شغّل اآلن ً خطا .ًواحدا ً متّصال

شرح ما يحدث ,context": retriever | format_docs"{ )(} — قاموسquestion": RunnablePassthrough" ثمretriever  يُأحسب بمرور السؤال علىcontext .مدخالت .يمر كما هو ّ question .format_docs }question{} وcontext{  — يأخذ القاموس ويمألprompt | .في القالب . — يأخذ المو ّجه ال ُأمعبّأ ويُأرسله للنموذجllm | .ChatMessage النص من )( — يستخرجStrOutputParser | ّ

. — يُأشغّل السلسلةchain.invoke(q)

إضافة االستشهادات٦.٤ : التحسين.النسخة السابقة تجيب لكنها ال تُأظهر المصادر

from langchain_core.runnables import RunnableLambda :def format_with_meta(docs) ][ = out :for i, d in enumerate(docs) src = d.metadata.get("source", "?") page = d.metadata.get("page", "?")

ge{  صفحة,}src{ : )مصدرf"]}i+1{[)out.append return "\n\n".join(out) ّن المسترجع للعرض لكن نخزchain  نفس# :def answer_with_sources(q) docs = retriever.invoke(q)

wer = (prompt | llm | StrOutputParser()).invoke xt": format_with_meta(docs), "question": q"

(} return answer, docs )"ما الفكرة المركزيةans, docs = answer_with_sources print(ans) ("---  المصادر المسترجعة---n\")print :for i, d in enumerate(docs, 1)

— f"]}i{[ }d.metadata.get('source', '?'){)print . قائمة المصادر بأسمائها+ اآلن نطبع اإلجابة

— أسئلة المتابعةMemory  إدارة٦.٥ األول («وماذا عن المؤلف ّ  السؤال الثاني قد يعتمد على،في تطبيق دردشة . البسيط ينسىRAG .)»الثاني؟ وConversationalRetrievalChain  يقدّمLangChain :ً يدوياMemory يمكن بناء

gchain_core.messages import HumanMessage, AIMessage :class History

:def __init__(self, max_turns=4) self.msgs, self.max = ][, max_turns :def add(self, role, content) self.msgs.append((role, content)) self.msgs = self.msgs]-self.max*2:[ :def for_prompt(self)

\n".join(f"}r{: }c{" for r, c in self.msgs)

()hist = History """)prompt2 = ChatPromptTemplate.from_template .ّر سياق الحوار السابق تذك.أجب من المصادر فقط

:سياق الحوار }history{ :المصادر }context{ }question{ :السؤال (""":اإلجابة

:while True ()strip.(" :سؤالكn\")q = input if not q: break docs = retriever.invoke(q)

ns = (prompt2 | llm | StrOutputParser()).invoke ,()history": hist.for_prompt" ,context": format_with_meta(docs)" ,question": q" (} hist.add("user", q) hist.add("assistant", ans) print(ans) 1  لكن لمشروع،ً الذاكرة الطويلة (آالف األسئلة) تحتاج تلخيصا ً دوريا:مالحظة . جوالت تكفي4 ،بسيط

معالجة الفشل وإعادة المحاولة٦.٦ : يعالج هذاLangChain .)quota ، قد تفشل (شبكةAPI

m langchain_core.runnables import ConfigurableField )llm = ChatOpenAI

mini", temperature=0, max_retries=3, timeout=30 ( : لنموذج آخرfallback ولـ from langchain_anthropic import ChatAnthropic

primary = ChatOpenAI(model="gpt-4o-mini") fallback = ChatAnthropic(model="claude-haiku-4-5") llm = primary.with_fallbacks(]fallback[) .ً تلقائياClaude  ينتقل لـ، فشلOpenAI لو

التحسينات السريعة٦.٧ للتضميناتcaching m langchain.embeddings import CacheBackedEmbeddings from langchain.storage import LocalFileStore

store = LocalFileStore("./emb_cache")

cached_emb = CacheBackedEmbeddings.from_bytes_store penAIEmbeddings(model="text-embedding-3-small") ,"store, namespace="te3small ( . تعديالت الحقة ال تُأعيد الحساب لما لم يتغيّر.كل تضمين يُأحفظ على القرص

الذكيbatching لكن لو حجم اإلدخال كبير.ً تلقائياbatching  يفعلOpenAIEmbeddings :chunk_size  عدّل،ًجدا

ngs(model="text-embedding-3-small", chunk_size=500)

تقدير التكلفة قبل التشغيل import tiktoken enc = tiktoken.encoding_for_model("gpt-4o-mini")

um(len(enc.encode(c.page_content)) for c in chunks)

# text-embedding-3-small total / 1_000_000 * 0.02 )"{print(f"Estimate: }total{ tokens, ~$}cost:.2f اطبعها قبل بدء االستيعاب — تحمي نفسك من فاتورة مفاجئة.

٦.٨أين تكسر النسخة البسيطة؟ النسخة الحالية تعمل ،لكن في الواقع ستواجه: 
- سؤال يجمع  3وثائق :التضمين البحت قد ال يجمعها كلها. 
- سؤال غامض« :حدّثني عن الموضوع» ،ال توجد كلمات مفتاحية. 
- سؤال بكلمات نادرة :اسم منتج ،رمز قطعة .التضمين ال يلتقط سماء األعالم جيداً. 
- سؤال يحتاج استدالالً« :من هو المسؤول األعلى عن قسم البحث؟». الفصل السابع يح ّل هذه :البحث الهجين ،إعادة الترتيب.query rewriting ،

٦.٩نقطة تفتيش — Project 1 v2 لديك اآلن: 
- ✅ مشروع يقر مجلد .PDFs 
- ✅ ّ يقطعها بـ .recursive splitter

ّ ✅
- .Chroma persistent يخزنها في .citations  معGPT-4o-mini 
- ✅ يجيب بـ .ً
- ✅ يدير حوارا ً قصيرا .fallback + 
- ✅ يعالج الفشل بإعادة محاولة : اآلنCommit git add rag_langchain.py docs/ chroma_lc/.gitkeep v2: LangChain RAG with citations, memory, fallback

ّ  مخ٦.١٠ LCEL chain طط معماري لـ user question (str) │ ▼ ┐──────────────────────────────┌ │

RunnableParallel / dict │ │ │ │ ┐────────┌ ┐────────────┌ │ │.retriever │

│ │ │passthr │ │ │ ┘───┬────└ ┘──────┬─────└ │ │ │ │ │ │ ▼ │

│ │ ┐────────────┌ │ │ │ │ format_docs│ │ │ │ ┘──────┬─────└

│ ┘──────┼──────────────┼────────└ │ │ ▼ ▼ }context: str, question: str{ │ ▼ ┐──────────────────┌ │ ChatPromptTemplate

│ ┘─────────┬────────└ │ ▼ ┐──────────────────┌ │ ChatModel │

┘─────────┬────────└ │ ▼ ┐──────────────────┌ │ StrOutputParser

│ └────────┬─────────┘ │ ▼ )answer (str

</div>

---

[← Ch 4](chapter-04.md) · [Home](README.md) · [Ch 6 →](chapter-06.md)
{% endraw %}
