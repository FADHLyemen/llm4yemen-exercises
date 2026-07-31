# الفصل السادس · Chapter 6

{% raw %}

**بناء نظام RAG كامل بـ LangChain**  
*Building a Full RAG with LangChain*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 20 min

**Goal:**  run the LangChain version successfully.

**Requirements:**  setup from 6.3.

**Task:**  copy the code from 6.3, run it on a folder with 3 PDFs, ask 5 questions. Record answers. File: notes/ch06-ex1-runlog.md Success test: 
- 3 correct answers at minimum.

- The output shows source numbers in brackets. Hint:

if it gives OPENAI_API_KEY error, ensure to use load_dotenv(( runs before any object. Reference: section 6.3.

### Exercise 2 (★) — 25 min

**Goal:**  add fallback to a Claude model.

**Requirements:**  Anthropic API key.

**Task:** 

modify rag_langchain.py with_fallbacks to ChatAnthropic. Test by temporarily disabling OpenAI )invalid key). File: rag_langchain_fallback.py Success test: 
- With valid OpenAI key: primary model answers. 
- With invalid key: Claude answers.

Hint: pip install langchain-anthropic. Test fallback by setting OPENAI_API_KEY=invalid. Reference: section 6.6.

### Exercise 3 (★★) — 45 min

**Goal:**  add embedding caching and measure savings.

**Requirements:**  working chapter version.

**Task:**  1. Add CacheBackedEmbeddings. 2. Run ingestion on the same folder twice. Measure time and API request count each time. 3. Print savings report. File: rag_langchain_cached.py + notes/ch06ex3-savings.md. Success test: 
- Second run is at least 5× faster.

- Report contains before/after cost numbers. Hint: count API requests with a simple counter, or use LangSmith. Reference: section 6.7.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a Streamlit interface for Project 1.

**Requirements:**  Streamlit + the project.

**Task:**  build streamlit_app.py with: 1. A sidebar that uploads a single PDF or selects a folder. 2. A question field + "Ask" button. 3. Display answer + source list as an expander. 4. Session history (last 5 Q&As). 5. A bottom bar showing: time, cost, model used. File: streamlit_app.py + requirements.txt.

Success test: 
- Opens with streamlit run streamlit_app.py. 
- PDF upload triggers index build. 
- Answer appears in > 5 seconds. 
- Sources are expandable, each with file name and page number. Hint: st.session_state to retain the index across reruns. st.expander("Sources"). Reference: the full chapter.

Self-assessment ☐ I can build a complete RAG with LangChain in 30 lines. ☐ I understand LCEL and can explain it to a colleague in 5 minutes. ☐ I can add chat memory to a RAG.

☐ I know how to protect my app with a fallback to another model. ☐ I estimate cost before running and don't get surprised by the bill. And success is from God.

Chapter 7 — Advanced RAG: Hybrid Search and Reranking "And above every possessor of knowledge is one [more] knowing." — Quran 12:76

7.1 Where did simple RAG break? In the previous chapter we listed: 
- A question combining 3 documents. 
- An ambiguous question with few keywords. 
- A question with rare proper nouns. 
- A question requiring reasoning.

In this chapter, we fix each one. The tools: hybrid search, reranking, query rewriting, multi-query, HyDE, selfquerying. We'll apply each technique to Project 1, and the answer quality jumps. This is the difference between RAG that "barely works" and RAG that "wows the client."

7.2 The problem: the semantic-lexical gap Embedding understands meaning, but loses sometimes with: 
- Proper nouns: "Al-Khawarizmi Company" — the embedding treats it as generic text. 
- Part codes: "BG-2300X" — no semantic meaning. 
- Rare technical terms: "Mahalanobis distance" — narrow meaning. In these cases, lexical word matching outperforms. The word "BG-2300X" in the question needs a document containing

"BG-2300X", not "product number 2300" (the embedding may confuse them(.

7.3 The solution: hybrid search We combine two searches: 
- Vector search: understands meaning. 
- Keyword search (BM25): matches words. We take results from each and merge with a fusion function (Reciprocal Rank Fusion — RRF): score(d) = Σ over methods

1 / (k + rank_method)d)(

where k is constant )typically 60), and rank is the document's position in each list.

7.3.1 BM25 implementation pip install rank-bm25 File: hybrid_search.py

"""Hybrid search: BM25 + vector + RRF."""

from rank_bm25 import BM25Okapi import numpy as np from openai import OpenAI import chromadb

oa = OpenAI(( db = chromadb.PersistentClient(path="./chroma_lc"( col = db.get_collection)"langchain")

# BM25 needs the raw text and tokenized form all_docs = col.get)( texts = all_docs]"documents"[

def tokenize(t): return t.lower)(.split)(

bm25 = BM25Okapi(]tokenize(t) for t in texts[(

def hybrid_query)question, k=10, alpha=0.5(:

# vector q_v = oa.embeddings.create)

model="text-embedding-3-small", input=]ques (.data]0[.embedding

v_res = col.query)query_embeddings=]q_v[, n_res v_ids = v_res]"ids"[]0[

# bm25 scores = bm25.get_scores(tokenize)question)( bm_top = np.argsort(scores(]::-1[]:k[ bm_ids = ]all_docs]"ids"[]i[ for i in bm_top[

# RRF rrf = }{ for rank, did in enumerate)v_ids(:

rrf]did[ = rrf.get)did, 0( + 1.0 / )60 + ra for rank, did in enumerate(bm_ids):

rrf]did[ = rrf.get(did, 0( + 1.0 / )60 + ra # top by combined score

sorted_ids = sorted(rrf, key=rrf.get, reverse=T return ]texts]all_docs]"ids"[.index)d([ for d i

print(hybrid_query)"What is the BG-2300X product co Explanation: we take the top-k from each search, combine their ranks with RRF, sort by combined score, and pick the best. Practical result: the question "What is the BG-2300X product code?" may fail in pure vector search (no strong semantic meaning(, but BM25 finds it instantly, so hybrid gives the correct answer.

7.4 Reranking Initial search retrieves 20–50 candidates )precision-recall tradeoff). The reranker re-orders them with higher precision, so you take the best 5.

7.4.1 Why do we need it? Embedding trades speed for precision. It turns each document into a single vector. That loses information. A cross-encoder is a different model: it takes question + document together and gives a score. Slower, but much more precise. It cannot be used in initial search (expensive per document(, but it's excellent for 20–50 candidates.

7.4.2 Cohere Rerank pip install cohere import cohere co = cohere.Client(os.getenv)"COHERE_API_KEY")(

def rerank(question, candidates, top_n=5(: res = co.rerank) model="rerank-multilingual-v3.0", query=question, documents=candidates,

top_n=top_n, (

return ])r.document.text, r.relevance_score( fo # with hybrid candidates = hybrid_query)question, k=20( top5 = rerank)question, candidates, top_n=5) for text, score in top5: print)f"}score:.3f{

}text]:80[{...")

Practical result: Recall@5 jumps from 80% to 90%+ on most data. Cost: $1/1000 reranks. Per query: ~$0.001 = small fraction of the LLM cost.

7.4.3 Voyage Rerank A high-quality alternative, especially in English and code: from voyageai import Client vo = Client(( res = vo.rerank( query=question, documents=candidates,

model="rerank-2", top_k=5, )

7.4.4 Local cross-encoder (free) pip install sentence-transformers from sentence_transformers import CrossEncoder ce = CrossEncoder("BAAI/bge-reranker-v2-m3")

def local_rerank(question, candidates, top_n=5(: pairs = ])question, c( for c in candidates[ scores = ce.predict)pairs(

ranked = sorted)zip)candidates, scores), key=la return ranked]:top_n[ bge-reranker-v2-m3 supports Arabic well, runs on CPU with acceptable time for 20 documents.

7.5 Query rewriting The user question may be ambiguous. We ask LLM to "clean" it: from langchain_openai import ChatOpenAI

from langchain_core.prompts import ChatPromptTempla llm = ChatOpenAI(model="gpt-4o-mini", temperature=0

rewriter = ChatPromptTemplate.from_template("""

Rewrite the following question to be clearer and mo Do not answer it. Only rewrite.

Original question: }q{ Improved version:"""( | llm clean_q = rewriter.invoke)}"q": "tell me about prio

"Tell me about prior work" might become "What projects has the company completed before 2024 and what are their technical details?"

7.6 Multi-query retrieval We generate 3 question variants, retrieve for each, merge results. Covers multiple angles.

from langchain.retrievers.multi_query import MultiQ mq_retriever = MultiQueryRetriever.from_llm(

retriever=vs.as_retriever(search_kwargs=}"k": 5 llm=llm, (

docs = mq_retriever.invoke)"the central idea of the LangChain itself generates 3 alternative variants, combines results from all three, removes duplicates.

7.7 HyDE — Hypothetical Document Embeddings A clever idea: instead of embedding the question, we ask LLM to generate a hypothetical answer and embed that. Because the imagined answer is closer in meaning to the documents we're searching for. hyde_prompt = ChatPromptTemplate.from_template(

"Write a short paragraph attempting to answer t "If you don't know, guess. Don't verify.\n\nQue ( hyde_chain = hyde_prompt | llm

def hyde_search(question, k=5(:

fake = hyde_chain.invoke)}"q": question{(.conte fake_v = oa.embeddings.create)

model="text-embedding-3-small", input=]fake (.data]0[.embedding

res = col.query)query_embeddings=]fake_v[, n_re return res]"documents"[]0[ When it helps: very short questions, questions with common words that don't distinguish. When it hurts: very precise questions (the imagined answer may be invented and mislead the search).

7.8 Self-querying retrievers A question: "Give me the contracts signed after 2023." This has a data filter (date < 2023) + semantic search )contracts). SelfQueryRetriever parses the question and separates them automatically:

from langchain.retrievers.self_query.base import Se from langchain.chains.query_constructor.schema impo

metadata_field_info = ] AttributeInfo(name="date", description="signing type="string"(,

AttributeInfo(name="party", description="signin type="string"(, [

retriever = SelfQueryRetriever.from_llm)

llm, vs, "company contracts", metadata_field_in ) docs = retriever.invoke)"contracts with Al-Jawhari LangChain

converts where=}"date":

it to a }"$gt":

Chroma query like "2023-01-01"{, "party": "Al-Jawhari"{.

7.9 Project 1 — the advanced edition We integrate all improvements into one file: File: rag_advanced.py

"""Project 1 v3 — Hybrid + Rerank + Query Rewrite."

import os, numpy as np from rank_bm25 import BM25Okapi from openai import OpenAI import cohere

from langchain_openai import OpenAIEmbeddings, Chat from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTempla from langchain_core.output_parsers import StrOutput from dotenv import load_dotenv

load_dotenv(( oa = OpenAI)( co = cohere.Client(os.getenv)"COHERE_API_KEY")(

emb = OpenAIEmbeddings(model="text-embedding-3-smal vs = Chroma(persist_directory="./chroma_lc", embedding_function=emb, collection_name="langchain")

# preload all texts for BM25 all_data = vs._collection.get)( all_texts = all_data]"documents"[

bm25 = BM25Okapi(]t.lower)(.split)( for t in all_te llm = ChatOpenAI(model="gpt-4o-mini", temperature=0

rewriter = ChatPromptTemplate.from_template(

"Rewrite the question for clearer search.\nOrig ) | llm | StrOutputParser)(

def hybrid(question, k=20(: # rewrite first q_clean = rewriter.invoke)}"q": question{(.stri

# vector qv = oa.embeddings.create)

model="text-embedding-3-small", input=]q_cl (.data]0[.embedding

v_res = vs._collection.query)query_embeddings=] v_ids = v_res]"ids"[]0[

# bm25 scores = bm25.get_scores(q_clean.lower)(.split(

top_idx = np.argsort(scores)]::-1[]:k[ bm_ids = ]all_data]"ids"[]i[ for i in top_idx[

# RRF rrf = }{ for rank, d in enumerate(v_ids(: rrf]d[ = rrf.get)d, 0( + 1.0 / )60 + rank( for rank, d in enumerate)bm_ids(: rrf]d[ = rrf.get)d, 0( + 1.0 / )60 + rank(

fused = sorted)rrf, key=rrf.get, reverse=True(] return ]all_texts]all_data]"ids"[.index)x([ for

def rerank)question, candidates, top_n=5(: r = co.rerank) model="rerank-multilingual-v3.0",

query=question, documents=candidates, top_n ( return ]r.document.text for r in r.results[

prompt = ChatPromptTemplate.from_template)"""

Answer from the sources only. If absent, say "Not a Sources: }context{

Question: }question{ Answer (cite source number):""")

answerer = prompt | llm | StrOutputParser)(

def ask(question(: candidates = hybrid)question, k=20( top5 = rerank)question, candidates, top_n=5(

ctx = "\n\n".join)f"]}i+1{[ }t{" for i, t in en return answerer.invoke(}"context": ctx, "questi

while True: q = input)"\nQuestion: "(.strip)( if not q: break print(ask)q))

Run now. Compare with Chapter 6's version on the same questions. You'll notice clear improvement, especially on questions with proper nouns or codes.

7.10 Advanced RAG architecture User Question │ ▼ ┌──────────────────┐ │ │

Query Rewriter (LLM)

│ │ └─────────┬────────┘ │ ▼ ┌──────────────────────────┐ │ Hybrid Retriever

│ │ │ │ ┌──────┐ ┌──────┐ │ │ │vector│ │ BM25 │ │ │ │ │ k=20 │

│ k=20│ │ └──┬───┘ └───┬──┘ │ │ └──────┬─────┘ │ │ ▼ │ │ ┌──────────────┐

│ │ │ RRF │ │ │ │ fusion │ │ │ └──────┬───────┘ │ └──────────┼───────────────┘ │ top 20 ▼ ┌──────────────────┐ │

Reranker │ │ (cross-encoder)

│ │ │ top 5 └─────────┬────────┘ │ ▼ ┌──────────────────┐ │ Prompt + LLM

│ └─────────┬────────┘ │ ▼ Answer 7.11 Five common mistakes and their causes 1. "Results didn't improve" — make sure bm25 uses the same texts in the index. Common error: embedding processed text, BM25 on raw text. 2. "Rerank is slow" — Cohere rerank on 20 candidates is ~300ms. If slower, check network time. 3. "The rewriter loses meaning" — sometimes it complicates a simple question. Add if len(q) > 30: rewrite, or use it only for hard questions. 4. "HyDE invents" — this is expected, since the imagined answer isn't carefully asked. Don't pass HyDE to the final model, only for search.

5. "Self-query gives JSON error" — LLM sometimes produces invalid JSON. Use temperature=0 and a larger model.

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل السادس
 تمرين  ٢٠ — )★( ١دقيقة

**الهدف:** تشغيل النسخة  LangChainبنجاح. المتطلبات :اإلعداد في .٦.٣

**المهمّة:** انسخ كود  ،٦.٣شغّله على مجلد فيه  ،PDFs 3اطرح  5سئلة .س ّجل اإلجابات. الملفnotes/ch06-ex1-runlog.md : اختبار النجاح: 
- 3إجابات صحيحة على األقل. النص يعرض رقم المصدر بين قوسين. 
- ّ

تلميح :إن عطى خطأ  ،OPENAI_API_KEYتأ ّكد من ي كائن. ()load_dotenvقبل ّ المرجع :فقرة .٦.٣

تمرين  ٢٥ — )★( ٢دقيقة

**الهدف:** إضافة  fallbackلنموذج .Claude المتطلبات.Anthropic API key :

**المهمّة:** عدّل  rag_langchain.pyليستخدم with_fallbacks لـ  .ChatAnthropicاختبر بإيقاف اتصال  OpenAIمؤقّتا ً (مفتاح فاسد). الملفrag_langchain_fallback.py : اختبار النجاح: 
- بمفتاح  OpenAIصالح :النموذج األساسي يجيب. 
- بمفتاح فاسد Claude :يجيب. تلميح .pip install langchain-anthropic :اختبر الـ fallbackبتغيير المتغيّر إلى .OPENAI_API_KEY=invalid

المرجع :فقرة .٦.٦ تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** إضافة  cachingللتضمينات وقياس التوفير. المتطلبات :نسخة العمل من الفصل.

**المهمّة:**  .1ضف .CacheBackedEmbeddings مرتينِ .قس الزمن وعدد طلبات  APIفي .2شغّل االستيعاب على نفس المجلد ّ مرة. كل ّ .3اطبع تقرير التوفير. الملف-notes/ch06 + rag_langchain_cached.py : .ex3-savings.md اختبار النجاح: 
- التشغيل الثاني سرع  ×5على األقل. 
- التقرير يحوي رقم تكلفة قبل وبعد.

تلميح :عدّ طلبات  APIبـ  counterبسيط ،و استخدم .LangSmith المرجع :فقرة .٦.٧

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء واجهة  Streamlitلمشروع .١ المتطلبات + Streamlit :المشروع. ابن  streamlit_app.pyبالخصائص: المهمةِ : .1شريط جانبي يرفع ملف  PDFواحد ،و يختار مجلداً. .2حقل سؤال  +زر «اسأل». .3عرض اإلجابة  +قائمة المصادر بصيغة قابلة للتوسّع (.)expander .4تاريخ الجلسة (آخر  5سئلة و جوبتها). .5شريط سفل يعرض :الزمن ،التكلفة ،النموذج المستخدم. الملف.requirements.txt + streamlit_app.py :

اختبار النجاح: 
- يفتح بـ .streamlit run streamlit_app.py 
- رفع  PDFيبني الفهرس. ثوان. 
- اإلجابة تظهر في < 5 ٍ 
- المصادر قابلة للتوسّع ،ولكل مصدر اسم الملف ورقم الصفحة. تلميح st.session_state :للحفاظ على الفهرس بين اإلعادات. ")st.expanderالمصادر"(. المرجع :الفصل كامالً.

التقييم الذاتي ☐ ستطيع بناء  RAGكامل بـ  LangChainفي  30سطراً. ☐ فهم  LCELو شرحه لزميل في  5دقائق. ☐ ُأضيف ذاكرة حوار لـ .RAG ☐ عرف كيف حمي تطبيقي بـ  fallbackإلى نموذج آخر. ☐ ُأقدّر التكلفة قبل التشغيل وال تفاجأ بالفاتورة.

وهللا الموفّق.

الفصل السابع —  RAGالمتقدّم :البحث الهجين وإعادة الترتيب ع ِلي ٌم﴾ — يوسف٧٦ : ﴿وفَ ْوقَ ُك ِّل ذِي ِع ْل ٍم َ َ

٧.١أين كسر  RAGالبسيط؟ في الفصل السابق ،وضعنا قائمة: 
- سؤال يجمع  3وثائق. 
- سؤال غامض بكلمات قليلة. 
- سؤال بأسماء عالم نادرة. 
- سؤال يحتاج استدالالً. في هذا الفصل ،نُأصلحها واحدة واحدة .األدوات :البحث الهجين ،إعادة الترتيب ( ،)rerankingإعادة كتابة االستعالم-multi-query، HyDE، self ، .querying

سنُأطبّق كل تقنية على مشروع  ،١فيرتفع جودة اإلجابات قفزة كبيرة .هذا هو الفرق بين « RAGيعمل بالكاد» و « RAGيبهر العميل».

٧.٢المشكلة :ثغرة داللة-معجم التضمين يفهم المعنى ،لكنه يخسر حيانا ً مع: كنص عام. 
- أسماء األعالم« :شركة الخوارزمي» — التضمين يعالجها ّ 
- رموز قطع — »BG-2300X« :ال معنى داللي. 
- مصطلحات تقنية نادرة — »Mahalanobis distance« :معنى ضيق. تتفوق .كلمة في هذه الحاالت ،مطابقة الكلمات الحرفية (ّ )lexical match « »BG-2300Xفي السؤال تحتاج وثيقة تحوي « ،»BG-2300Xال «منتج رقم ( »2300التضمين قد يخلط).

٧.٣الح ّل :البحث الهجين ()Hybrid Search ندمج بحثَين: 
- بحث متجهي ( :)vector searchيفهم المعنى. 
- بحث كلمات مفتاحية ( :)BM25يطابق الكلمات.

— Reciprocal Rank Fusion(  ونمزجها بدالة دمج،نأخذ نتائج كل منهما :)RRF

score(d) = Σ over methods 1 / (k + rank_method(d))

. ورتبة الوثيقة في كل قائمة،)ً عادة60(  ثابتk حيث BM25  تطبيق٧.٣.١ pip install rank-bm25 hybrid_search.py :ملف """.Hybrid search: BM25 + vector + RRF"""

from rank_bm25 import BM25Okapi import numpy as np from openai import OpenAI import chromadb

()oa = OpenAI db = chromadb.PersistentClient(path="./chroma_lc") col = db.get_collection("langchain")

BM25 needs the raw text and tokenized form # ()all_docs = col.get texts = all_docs]"documents"[

:def tokenize(t) ()return t.lower().split bm25 = BM25Okapi(]tokenize(t) for t in texts[)

:def hybrid_query(question, k=10, alpha=0.5) vector # )q_v = oa.embeddings.create

="text-embedding-3-small", input=]question[ data]0[.embedding.( col.query(query_embeddings=]q_v[, n_results=k) v_ids = v_res]"ids"[]0[

bm25 # scores = bm25.get_scores(tokenize(question)) bm_top = np.argsort(scores)]::-1[]:k[

bm_ids = ]all_docs]"ids"[]i[ for i in bm_top[ RRF # }{ = rrf :for rank, did in enumerate(v_ids)

]did[ = rrf.get(did, 0) + 1.0 / (60 + rank) :for rank, did in enumerate(bm_ids)

]did[ = rrf.get(did, 0) + 1.0 / (60 + rank)

top by combined score # ds = sorted(rrf, key=rrf.get, reverse=True)]:k[

]all_docs]"ids"[.index(d)[ for d in sorted_ids[ (("؟BG-2300X )"ما رمز المنتجhybrid_query)print ، نُأرتّب حسب المجموع،RRF  نجمع رتبهما بـ، من كل بحثk  نأخذ فضل:شرح .نأخذ األفضل ؟» قد يفشل في البحثBG-2300X  السؤال «ما رمز المنتج:نتيجة عملية فالهجين،ً يجده فوراBM25  لكن،)ي ّ المتجهي البحت (ليس له معنى داللي قو .يعطي اإلجابة الصحيحة

٧.٤إعادة الترتيب ()Reranking األولي يجلب  50–20مر ّ شحا ً ( .)precision-recall trade-offالـ البحث ّ rerankerيعيد ترتيبهم بدقّة على ،فتأخذ فضل .5

٧.٤.١لماذا نحتاجه؟ يحول كل وثيقة لمتجه واحد .هذا فقد التضمين يوازن بين السرعة والدقّةّ . معلومات. Cross-encoderهو نموذج مختلف :يأخذ السؤال  +الوثيقة معاً ،ويعطي درجة. بطأ ،لكن ّ األولي (مكلف لك ّل وثيقة) ،لكنه دق بكثير .ال يمكن استخدامه في البحث ّ ممتاز لـ  50–20مر ّ شحاً.

Cohere Rerank ٧.٤.٢ pip install cohere import cohere ))"co = cohere.Client(os.getenv("COHERE_API_KEY

):def rerank(question, candidates, top_n=5 )res = co.rerank ,"model="rerank-multilingual-v3.0 ,query=question ,documents=candidates ,top_n=top_n (

.text, r.relevance_score) for r in res.results[ مع الهجين# candidates = hybrid_query(question, k=20) top5 = rerank(question, candidates, top_n=5) :for text, score in top5 print(f"}score:.3f{

}text]:80[{...")

: التكلفة. في معظم البيانات+%90  إلى%80  يقفز منRecall@5 :نتيجة عملية .LLM  = جزء بسيط من تكلفة0.001$~ : لك ّل سؤال.reranks $1/1000

Voyage Rerank ٧.٤.٣ :صة في اإلنجليزية والكود ّ  خا،بديل عالي الجودة

from voyageai import Client ()vo = Client )res = vo.rerank ,query=question, documents=candidates ,model="rerank-2", top_k=5 (

) محلي (مجانيCross-encoder ٧.٤.٤ pip install sentence-transformers from sentence_transformers import CrossEncoder ce = CrossEncoder("BAAI/bge-reranker-v2-m3")

:def local_rerank(question, candidates, top_n=5) pairs = ](question, c) for c in candidates[ scores = ce.predict(pairs)

d(zip(candidates, scores), key=lambda x: -x]1[) return ranked]:top_n[ CPU  يعمل على، يدعم العربية بشكل ممتازbge-reranker-v2-m3 . وثيقة20 بزمن مقبول لـ

٧.٥إعادة كتابة االستعالم ()Query Rewriting سؤال المستخدم قد يكون غامضاً .نطلب من « LLMتنظيفه»: from langchain_openai import ChatOpenAI

om langchain_core.prompts import ChatPromptTemplate )lm = ChatOpenAI(model="gpt-4o-mini", temperature=0

""")rewriter = ChatPromptTemplate.from_template ً للب أعد صياغة السؤال التالي ليكون أوضح وأكثر تحديدا ال ُ تجًٌٍَُِّب على السؤال .فقط أعد صياغته.

السؤال األصلي}q{ : ُحسَّنةllm | (""": الصيغة الم " :"q"{)clean_q = rewriter.invokeاحكي عن األعمال الس «احكي عن األعمال السابقة» قد تصبح «ما المشاريع التي نجزتها الشركة قبل 2024وما تفاصيلها التقنية؟».

Multi-query Retrieval ٧.٦ نولّد  3صياغات للسؤال ،نسترجع كالً منها ،نمزج النتائج .ي ّ ُأغطي زوايا متعدّدة.

n.retrievers.multi_query import MultiQueryRetriever )mq_retriever = MultiQueryRetriever.from_llm

){triever=vs.as_retriever(search_kwargs=}"k": 5 ,llm=llm (

")docs = mq_retriever.invokeالفكرة المركزية للكتاب" المكررات. LangChainيولّد بنفسه  3صياغات بديلة ،يجمع نتائج الثالث ،يحذف ّ

HyDE — Hypothetical Document ٧.٧ Embeddings فكرة ذكية :بدالً من تضمين السؤال ،نطلب من  LLMتوليد إجابة افتراضية ونض ّمنهاّ . ألن اإلجابة المفترضة قرب دالليا ً للوثائق التي نبحث عنها.

)hyde_prompt = ChatPromptTemplate.from_template "اكتب فقرة قصيرة تحاول اإلجابة على السؤال التالي

الفقn\}q{ :السؤالn\n\. ال تتحقق.ّن خم،"إن لم تعرف ( hyde_chain = hyde_prompt | llm

:def hyde_search(question, k=5)

ke = hyde_chain.invoke(}"q": question{).content )fake_v = oa.embeddings.create

odel="text-embedding-3-small", input=]fake[ data]0[.embedding.(

l.query(query_embeddings=]fake_v[, n_results=k) return res]"documents"[]0[ سئلة دقيقة:يضر متى. سئلة بكلمات شائعة ال تميّز،ً سئلة قصيرة جدا:متى يفيد ّ .) فتُأضلّل البحث،جدا ً (اإلجابة المفترضة قد تخترع

Self-querying retrievers ٧.٨ >  هذه فيها فلتر بيانات (تاريخ.»2023  « عطني العقود الموقّعة بعد:سؤال .) بحث داللي (عقود+ )2023

:ً يحلّل السؤال ويفصلهما تلقائياSelfQueryRetriever etrievers.self_query.base import SelfQueryRetriever

hains.query_constructor.schema import AttributeInfo [ = metadata_field_info

="تاريخ اAttributeInfo(name="date", description ,("type="string ="الطرفAttributeInfo(name="party", description ,("type="string ]

)retriever = SelfQueryRetriever.from_llm ,metadata_field_info ," "عقود الشركة,llm, vs (

3 )"عقود مع شركة الجوهري بعدdocs = retriever.invoke :"where=}"date  بـChroma يحولها الستعالم ّ LangChain .}" "الجوهري:"party" ,}"gt": "2023-01-01$"{

— النسخة المتقدّمة١  مشروع٧.٩ :ندمج كل التحسينات في ملف واحد rag_advanced.py :ملف

".Project 1 v3 — Hybrid + Rerank + Query Rewrite"""

import os, numpy as np from rank_bm25 import BM25Okapi from openai import OpenAI import cohere

angchain_openai import OpenAIEmbeddings, ChatOpenAI from langchain_chroma import Chroma

om langchain_core.prompts import ChatPromptTemplate angchain_core.output_parsers import StrOutputParser from dotenv import load_dotenv

()load_dotenv ()oa = OpenAI co = cohere.Client(os.getenv("COHERE_API_KEY"))

= OpenAIEmbeddings(model="text-embedding-3-small") ,"vs = Chroma(persist_directory="./chroma_lc ,embedding_function=emb ("collection_name="langchain

preload all texts for BM25 # ()all_data = vs._collection.get all_texts = all_data]"documents"[

= BM25Okapi(]t.lower().split() for t in all_texts[)

lm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

)rewriter = ChatPromptTemplate.from_template }q{ :األصليn\."أعد صياغة السؤال ليكون أوضح للبحث ()llm | StrOutputParser | (

:def hybrid(question, k=20) rewrite first # _clean = rewriter.invoke(}"q": question{).strip

vector # )qv = oa.embeddings.create l="text-embedding-3-small", input=]q_clean[ data]0[.embedding.(

ction.query(query_embeddings=]qv[, n_results=k) v_ids = v_res]"ids"[]0[

bm25 # ores = bm25.get_scores(q_clean.lower().split()) top_idx = np.argsort(scores)]::-1[]:k[ bm_ids = ]all_data]"ids"[]i[ for i in top_idx[

RRF # }{ = rrf :for rank, d in enumerate(v_ids) rrf]d[ = rrf.get(d, 0) + 1.0 / (60 + rank) :for rank, d in enumerate(bm_ids) rrf]d[ = rrf.get(d, 0) + 1.0 / (60 + rank)

ed = sorted(rrf, key=rrf.get, reverse=True)]:k[ texts]all_data]"ids"[.index(x)[ for x in fused[

:def rerank(question, candidates, top_n=5) )r = co.rerank ,"model="rerank-multilingual-v3.0

question, documents=candidates, top_n=top_n ( return ]r.document.text for r in r.results[

""")prompt = ChatPromptTemplate.from_template ."ّر ُل "غير متوف ق، إن لم يوجد.أجب من المصادر فقط :المصادر }context{

}question{ :السؤال (""":(اإلجابة )مع رقم المصدر ()answerer = prompt | llm | StrOutputParser

:def ask(question) candidates = hybrid(question, k=20) top5 = rerank(question, candidates, top_n=5)

oin(f"]}i+1{[ }t{" for i, t in enumerate(top5))

.invoke(}"context": ctx, "question": question{)

:while True ()strip.(" :سؤالn\")q = input if not q: break print(ask(q)) ،ً ستالحظ تحسّنا ً واضحا. قارن بنسخة الفصل السادس على نفس األسئلة.شغّل اآلن .صة في األسئلة بأسماء عالم و رموز ّ خا

ّ  مخ٧.١٠ Advanced RAG طط معماري لـ User Question │ ▼ ┐──────────────────┌ │ │

Query Rewriter (LLM)

│ │ ┘────────┬─────────└ │ ▼ ┐──────────────────────────┌ │ Hybrid Retriever

│ │ │ │ ┐──────┌ ┐──────┌ │ │ │ vector│ │ BM25│ │ │ │ k=20│ │ k=20

│ │ │ ┘──┬───└ ┘───┬──└ │ │ ┘─────┬──────└ │ │ ▼ │ │ ┐──────────────┌

│ │ │ RRF │ │ │ │ fusion │ │ │ ┘───────┬──────└ │ ┘───────────────┼──────────└ top 20 │ ▼ ┐──────────────────┌ │

Reranker │ (cross-encoder) │ │ top 5 │ │ └─────────┬────────┘ │ ▼ ┌──────────────────┐ │

Prompt + LLM │ └─────────┬────────┘ │ ▼ Answer ٧.١١خمسة أخطاء شائعة وأسبابها سن» — تأ ّكد ن  bm25يستخدم نفس النصوص « .1النتائج لم تتح ّ النص المعالج و BM25على الموجودة في الفهرس .خطأ شائع :تضمين ّ النص الخام. ّ rerank« .2بطيء» —  Cohere rerankعلى  20مر ّ شحا ً ~.300ms لو كان بطأ ،تحقّق من زمن الشبكة. « .3الـ  rewriterيضيع المعنى» — حيانا ً يُأعقّد السؤال البسيط .ضع if len(q) > 30: rewriteو استخدمه فقط لألسئلة الصعبة.

HyDE« .4يخترع» — هذا متوقّعّ ، ألن اإلجابة المفترضة ال تُأسأل بدقّة .ال مرر  HyDEللنموذج النهائي ،فقط للبحث. ت ُأ ّ Self-query« .5يُعطي خطأ  LLM — »JSONحيانا ً يُأنتج  JSONغير صالح .استخدم  temperature=0و  modelكبر.

</div>

---

[← Ch 5](chapter-05.md) · [Home](README.md) · [Ch 7 →](chapter-07.md)
{% endraw %}
