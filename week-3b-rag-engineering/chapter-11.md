# الفصل الحادي عشر · Chapter 11

{% raw %}

**RAG للمستندات الأكاديميّة**  
*RAG for Arabic Academic Documents*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 25 min

**Goal:**  diagnose PDFs.

**Requirements:**  5 academic PDFs (can be from Google Scholar).

**Task:**  run diagnose_pdf on each. Classify )text/encoding/ scanned). File: notes/ch11-ex1-diag.md Success test: 
- 5-row table.

- Recommendation per type: which loader/OCR. Hint: look for papers from different sources to get variety. Reference: section 11.2.

### Exercise 2 (★) — 30 min

**Goal:**  OCR for an Arabic scanned page.

**Requirements:**  Tesseract or PaddleOCR + page image.

**Task:**  OCR 3 scanned pages with Tesseract, compare results to actual text. File: ocr_test.py + notes/ch11-ex2-quality.md Success test: 
- Approximate correct-word percentage published. 
- Notes on common mistakes. Hint: dpi=300 is best. Less loses precision. Reference: section 11.3.

### Exercise 3 (★★) — 45 min

**Goal:**  an APA-Arabic citation extractor.

**Requirements:**  paper text containing citations.

**Task:**  write extract_citations)text) that returns:

]}"author": "...", "year": "...", "context": "...se Test on a paper containing 10+ citations. File:

cite_extractor.py + tests.md Success test: 
- Detects APA and Arabic forms. 
- Precision ≤ 80% on test sample. Hint: multiple regexes, one per type. Reference: section 11.5.

notes/ch11-ex3- 

### Exercise 4 (★★★) — 90 min

**Goal:**  build a complete research assistant for Project 2.

**Requirements:**  Basic Project 2 + 5 varied papers.

**Task:**  integrate in project2_full.py: 1. Full preprocessor )Tesseract fallback). 2. Rich metadata. 3. At least 5 tools. 4. Filtering by source/type/year. Then test with 5 complex research questions. Log agent behavior. File:

project2_full.py + notes/ch11-ex4- runlog.md Success test: 
- 4 of 5 answers contain correct citations with sources. 
- The agent uses tools effectively (≥ 3 calls on average(.

- An OCR failure doesn't crash the system )graceful failure). Hint: start with clean papers, add scanned ones later. Log each stage's performance. Reference: the full chapter.

Self-assessment ☐ I diagnose a PDF and choose the right tool. ☐ I run Arabic OCR with one of the tools. ☐ I extract references and link them to citations. ☐ I know how to sell this service (price, scope). ☐ My Project 2 becomes deployable as a product. And success is from God.

Chapter 12 — Deployment and Production "And say: Work, for Allah will see your deeds, and [so will] His Messenger and the believers." — Quran 9:105

12.1 From prototype to production Most RAG engineers build a working prototype, then stop there. He who ships, earns. Public deployment — where a client uses your system with one click — is the difference between "I know RAG" and "I sell RAG." In this chapter: deployment options, interfaces, authentication, monitoring, cost analysis, then the capstone.

12.2 Deployment platforms for the Yemeni developer 12.2.1 Vercel 
- Free for prototypes. 
- Excellent for Next.js / React. 
- Doesn't easily support long-running Python. 
- Ideal for frontends that connect to a separate API.

12.2.2 Hugging Face Spaces 
- Free for Streamlit/Gradio. 
- Python-first. 
- Memory limit (16GB on free), no GPU usually. 
- Excellent for public-facing demos.

12.2.3 Railway 
- $5/month to start, free credit. 
- Deploy with git push.

- Supports FastAPI, Postgres, Redis. 
- An excellent option for serious production on a small budget.

12.2.4 Self-hosted VPS (DigitalOcean / Linode( 
- $4–10/month. 
- Full control, Docker, anything. 
- Requires sysadmin knowledge )nginx, SSL certs, systemd). 
- For those who want deep knowledge.

12.2.5 Quick comparison Platform Vercel HF Spaces Starting price

Ease Freedom Recommendation Free ★★★★★ ★★ For frontend Free ★★★★

★★★ For demos ★★★★ ★★★★ Railway $5 Best for most RAG Platform VPS

Starting price $4 Ease Freedom Recommendation ★★ ★★★★★ For control

Recommendation: start with Railway. Move later to a VPS if you need more control.

12.3 Production architecture ┌────────────────────────────────────────────────── │

Frontend │ (Streamlit on HF Spaces(

│ or Next.js on Vercel └─────────────────────┬──────────────────────────── │ HTTPS ▼

┌────────────────────────────────────────────────── │ │ │ Backend API (FastAPI on Railway( authentication, rate limiting

└──────────┬───────────────────┬─────────────────── │ │ ▼ ▼ ┌───────────────────┐

┌──────────────────┐ │ Vector Database │ │ LLM Providers │ │ )pgvector or

│ │ (OpenAI, │ │ │ │ Anthropic)

│ Qdrant cloud)

└───────────────────┘ └──────────────────┘ │ ▼ ┌───────────────────┐ │ Monitoring

│ │ )LangSmith/Phoenix)│ └───────────────────┘ 12.4 FastAPI backend 12.4.1 Simple structure File: app.py

"""Production RAG API with FastAPI."""

import os from fastapi import FastAPI, HTTPException, Depends from pydantic import BaseModel from typing import Optional

from langchain_openai import OpenAIEmbeddings, Chat from langchain_chroma import Chroma from dotenv import load_dotenv

load_dotenv(( app = FastAPI(title="RAG API", version="1.0"(

# preload at startup emb = OpenAIEmbeddings)model="text-embedding-3-smal

vs = Chroma(persist_directory="/data/chroma", embed collection_name="prod")

retriever = vs.as_retriever(search_kwargs=}"k": 5{(

llm = ChatOpenAI)model="gpt-4o-mini", temperature=0 class AskRequest(BaseModel):

question: str k: Optional]int[ = 5 class AskResponse(BaseModel(: answer: str sources: list]dict[

API_KEYS = set)os.getenv("API_KEYS", "").split(","(

def auth)x_api_key: str = Header)...)(: if x_api_key not in API_KEYS:

raise HTTPException(401, "Invalid API key"(

@app.post)"/ask", response_model=AskResponse, depen def ask(req: AskRequest): docs = retriever.invoke(req.question(

ctx = "\n\n".join)d.page_content for d in docs( prompt = f"""Answer from sources only.

Sources: }ctx{ Question: }req.question{ Answer:""" answer = llm.invoke)prompt(.content sources = ] }"source": d.metadata.get)"source", "?"(, "page": d.metadata.get)"page", "?"({ for d in docs [

return AskResponse)answer=answer, sources=sourc @app.get("/health") def health)(:

return }"status": "ok", "indexed": vs._collecti 12.4.2 Rate limiting pip install slowapi from slowapi import Limiter from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address( app.state.limiter = limiter

@app.post)"/ask"( @limiter.limit)"10/minute") def ask)req, request): ...

12.4.3 Deploying to Railway # Procfile web: uvicorn app:app --host 0.0.0.0 --port $PORT # requirements.txt fastapi uvicorn langchain langchain-openai langchain-chroma slowapi python-dotenv

railway init railway up railway variables set OPENAI_API_KEY=sk-... railway variables set API_KEYS=key1,key2

12.5 Streamlit frontend """Streamlit frontend that calls the RAG API."""

import os, requests, streamlit as st st.set_page_config(page_title="Research Assistant", st.title("📚 Academic Research Assistant"(

API_URL = os.getenv("API_URL", "http://localhost:80 API_KEY = st.secrets.get("API_KEY")

if "history" not in st.session_state: st.session_state.history = ][

with st.sidebar:

st.markdown("### Settings"( k = st.slider)"Number of sources", 3, 10, 5(

q = st.text_input)"Question:"( if st.button)"Ask"( and q: with st.spinner)"Searching..."(: r = requests.post)f"}API_URL{/ask",

headers=}"X-API-Key": API json=}"question": q, "k": if r.ok: data = r.json)(

st.session_state.history.append)(q, dat st.markdown(data]"answer"[( with st.expander("Sources"(: for s in data]"sources"[:

st.markdown)f"- }s]'source'[{ — else: st.error(f"Error: }r.status_code{")

# history for q, data in reversed(st.session_state.history]-5

with st.expander(f"Q: }q{"): st.markdown)data]"answer"[) Deploy to Hugging Face Spaces: # in a new repo git init git add .

git remote add space https://huggingface.co/spaces/ git push space main

12.6 Serious authentication API key per client:

Supabase Auth pip install supabase from supabase import create_client

sb = create_client(os.getenv("SUPABASE_URL"(, os.ge def verify_token(token): user = sb.auth.get_user)token) return user is not None

Clerk Cleaner for full web apps. Follow clerk.dev for setup.

12.7 Monitoring 12.7.1 LangSmith import os os.environ]"LANGCHAIN_TRACING_V2"[ = "true" os.environ]"LANGCHAIN_API_KEY"[ = "lsv2_..." os.environ]"LANGCHAIN_PROJECT"[ = "rag-prod" From this moment, every LangChain call is logged: time, tokens, call tree. Dashboard at smith.langchain.com.

12.7.2 Phoenix (Arize( pip install arize-phoenix langchain-phoenix import phoenix as px session = px.launch_app)(

# local interface Open source, runs locally, excellent for debugging.

12.7.3 What you monitor 
- Latency )p50, p95, p99): has it exceeded SLA? 
- Error rate: rising? 
- Per-query cost: under cap? 
- Faithfulness on samples: dropping? System problem.

12.8 Cost analysis 12.8.1 Cost components 1. Embedding at ingestion: once (approximately(. 2. Embedding per question: each query (~50 tokens × $0.02/M = $0.000001).

3. LLM for answering: context + answer (~5K tokens × $5/ M + 500 tokens × $15/M ≈ $0.033). 4. Reranking (optional): ~$0.001. 5. Hosting: Railway $5/month + DB. Total per query: ~$0.035 = approximately 13 Yemeni rials.

12.8.2 Client pricing Price = cost × 5–10 )to cover management, updates, support). Monthly volume Cost

Client price 1,000 queries $35 $200–300 10,000 queries $350 $1,500–2,500

100,000 queries $3,500 $10,000+ 12.8.3 Cost optimizations 1. Caching for repeated queries: Redis, automatic LLM reduction. 2. Smaller model for simple questions: gpt-4o-mini works for 80% of cases.

3. Smaller embedding (512-d): savings in memory and search. 4. Batch processing for ingestion: price reduction.

12.9 Selling RAG as a service 12.9.1 Pricing SaaS: 
- Starter: $29/month, 500 queries. 
- Pro: $99/month, 5,000 queries. 
- Enterprise: custom. One-off project: 
- Simple (50 docs(: $500–1,500. 
- Medium (500 docs + UI): $2,000–3,500. 
- Advanced (5K+ docs, agentic, multilingual): $5,000+. Consulting: $50–150/hour (start at $50, raise with experience).

12.9.2 SLA (Service Level Agreement) Your contract with the client specifies: 
- Uptime: 99% or 99.9%. 
- Response time: > 5 seconds p95. 
- Accuracy (if measurable): faithfulness ≤ 0.85. 
- Support hours: 9 am - 5 pm, response within 24 hours.

12.9.3 The legal contract Points to remember: 
- Data ownership (to the client). 
- Code ownership (depends). 
- Confidentiality clauses. 
- Termination terms )30 days, say). 
- Limited liability. Consult a lawyer who knows tech contracts. On Fiverr or Upwork, template contracts cost $50.

12.10 The capstone — Week 3 This is the Track B Week 3 deliverable for LLM4Yemen. Estimated 5 days.

Day 1 — Domain and sources 
- Choose a domain that matters to you (law, medicine, literature, tech, Islamic). 
- Gather 20–50 high-quality documents. 
- Document the domain in domain.md. 
- Start a GitHub repo: your-rag-capstone.

Day 2 — Ingestion 
- Implement the ingestion pipeline. 
- Choose chunking strategy (with justification(. 
- Choose embedding model (with justification). 
- Choose vector database )with justification). 
- Document in architecture.md.

Day 3 — Retrieval 
- Implement hybrid search + reranking. 
- Test on 30 golden questions. 
- Measure Recall@5. 
- Improve until ≤ 80%.

Day 4 — Interface 
- Build Streamlit or Gradio UI. 
- Add simple authentication. 
- Polish (RTL if Arabic, Amiri font). 
- Test with 3 trial users.

Day 5 — Deploy and submit 
- Deploy on HF Spaces or Railway. 
- Write a comprehensive README. 
- Run RAGAS, produce a report. 
- Compute cost per 1K, 10K, 100K users. 
- Write an ADR (Architecture Decision Record(: why your choices.

Final submission to LMS 
- Public GitHub link. 
- Live demo URL. 
- ADR (1 page). 
- RAGAS score on 20-question set. 
- Cost analysis )3 scenarios).

12.11 After the capstone Invest in: 1. LinkedIn: post your project with explanation. Tags: #RAG #LLM #Yemen. 2. Upwork/Fiverr: create a profile with your project as a portfolio item. 3. Local community: help two other students, teach. 4. Next project: each project earns continues 2-3 months, your portfolio grows.

Closing diagram You graduate this book │ ┌─────────────┼─────────────┐ ▼

▼ ▼ ┌─────────┐ ┌─────────┐ ┌──────────┐ │ Capstone│ │ Profile │

│ Network │ │ deployed│ │ updated │ │ engaged │ └────┬────┘ └────┬────┘

└─────┬────┘ │ │ │ └─────────────┼──────────────┘ ▼ ┌────────────────┐ │ First client

│ │ │ (1-3 months)

└────────┬───────┘ │ ▼ ┌────────────────┐ │ $500-$5K project│

└────────┬────────┘ │ ▼ ┌────────────────┐ │ Second...

│ │ Third...

│ │ Steady income │ └────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الحادي
 عشر تمرين  ٢٥ — )★( ١دقيقة

**الهدف:** تشخيص .PDFs المتطلبات PDFs ٥ :كاديمية (يمكن من .)Google Scholar

**المهمّة:** نفّذ  diagnose_pdfعلى ك ّل منها .صنّفها (/text/encoding .)scanned الملفnotes/ch11-ex1-diag.md : اختبار النجاح: 
- جدول من  5صفوف. ي .loader/OCR 
- توصية لك ّل نوعّ : تنوع. تلميح :ابحث عن وراق مختلفة المصدر لتحصل على ّ المرجع :فقرة .١١.٢

تمرين  ٣٠ — )★( ٢دقيقة الهدف OCR :لصفحة عربية ممسوحة. المتطلبات Tesseract :و  + PaddleOCRصورة صفحة. بالنص الفعلي. المهمة OCR :لـ  3صفحات ممسوحة بـ  ،Tesseractقارن النتائج ّ الملفnotes/ch11-ex2-quality.md + ocr_test.py : اختبار النجاح: 
- نسبة الكلمات الصحيحة منشورة (تقريبية). 
- مالحظات عن األخطاء الشائعة. تلميح dpi=300 :األفضل .ق ّل منه يفقد الدقة. المرجع :فقرة .١١.٣

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** كاتب اقتباسات -APAعربي. نص ورقة فيه اقتباسات. المتطلباتّ :

**المهمّة:** اكتب ) extract_citations(textيعيد قائمة:

[{"..." :"author": "...", "year": "...", "contextجم اختبره على ورقة فيها  +10اقتباسات. الملف-notes/ch11-ex3 + cite_extractor.py : tests.md اختبار النجاح: 
- يكتشف الصيغ  APAوالعربية. 
- precision ≤ 80%على عينة اختبار. تلميح regex :متعدّدة ،تتحقّق إحداها لك ّل نوع. المرجع :فقرة .١١.٥

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء مساعد بحث كامل لمشروع .٢ متنوعة. المتطلبات Project 2 :األساسي  5 +وراق ّ

**المهمّة:** ادمج في :project2_full.py preprocessor .1كامل (.)Tesseract fallback metadata .2غنية. 5 .3دوات على األقل. .4فلترة بـ .source/type/year ثم اختبر بـ  5سئلة بحثية معقّدة .س ّجل سلوك الوكيل. الملف-notes/ch11-ex4 + project2_full.py : runlog.md اختبار النجاح: 
- 4من  5إجابات تحوي اقتباسات صحيحة بمصادرها. 
- الوكيل يستخدم األدوات بفعالية (≤  3استدعاءات بمعدّل). 
- خطأ  OCRال يكسر النظام (.)graceful failure تلميح :ابد بأوراق نظيفة ،ضف ممسوحة الحقاً .س ّجل داء ك ّل مرحلة. المرجع :الفصل كامالً.

التقييم الذاتي ☐ ُأش ّخص  PDFو ختار األداة المناسبة. ☐ نفّذ  OCRعربيا ً بإحدى األدوات. ☐ ستخرج المراجع و ربطها باالقتباسات. ☐ عرف كيف بيع هذه الخدمة (سعر ،نطاق). ☐ مشروعي  ٢يصبح منتجا ً قابالً للنشر. وهللا الموفّق.

الفصل الثاني عشر — النشر واإلنتاج سولُهُ َو ْال ُم ْ ِمنُونَ ﴾ — التوبة١٠٥ : ع َملَ ُك ْم َو َر ُ سيَ َرى َّ ُ َ ﴿وقُ ِل ا ْع َملُوا فَ َ َ

األولي إلى اإلنتاج ١٢.١من النموذج ّ كثر مهندس  RAGيبني نموذجا ً يعمل ،ثم يقف عند هذا الحدّ. سب .النشر العمومي — حيث عميل بضغطة على رابط يستخدم من يُأنتج ،يُأك َ نظامك — هو الفرق بين « عرف  »RAGو« بيع .»RAG في هذا الفصل :خيارات النشر ،الواجهات ،المصادقة ،المراقبة ،تحليل التكلفة ،ثم الكابستون.

للمطور اليمني صات النشر ١٢.٢من ّ ّ Vercel ١٢.٢.١ 
- مجاني للنماذج األولية. 
- ممتاز لـ .Next.js / React 
- ال يدعم  Pythonطويل-التشغيل بسهولة. 
- مثالي لواجهات مامية تتصل بـ  APIمنفصل.

Hugging Face Spaces ١٢.٢.٢ 
- مجاني للـ .Streamlit/Gradio 
- يدعم .Python-first 
- محدوديّة الذاكرة ( 16GBفي المجاني) ،ال  GPUعادةً. عرضة للجمهور. 
- ممتاز للنماذج التجريبية ال ُأم َ

Railway ١٢.٢.٣ 
- /$5شهر للبدء ،كرديت مجاني. 
- نشر بـ .git push 
- يدعم .FastAPI، Postgres، Redis 
- خيار ممتاز لإلنتاج الجادّ بميزانية صغيرة.

VPS ١٢.٢.٤مستضاف ذاتيا ً ()DigitalOcean / Linode 
- /10–$4شهر. ي شيء. 
- تح ّكم كاملّ ،Docker ، 
- تحتاج معرفة نظمة (إعداد  ،nginxشهادات .)SSL، systemd 
- اختيار من يريد المعرفة العميقة.

١٢.٢.٥مقارنة سريعة صة المن ّ Vercel HF السعر للبدء مجاني الحرية

السهولة ★★★★★ ★★ التوصية للواجهة األمامية مجاني ★★★★ ★★★ Railway

$5 ★★★★ ★★★★ VPS $4 ★★ ★★★★★ لمن يريد التحكم Spaces للنماذج التجريبية األنسب لمعظم RAG

توصية :ابد بـ  .Railwayانقل الحقا ً لـ  VPSلو احتجت تح ّكما ً كبر.

بنية اإلنتاج١٢.٣ ──────────────────────────────────────────────────┌ Frontend

│ (Streamlit on HF Spaces)

│ Vercel  علىNext.js أو │ ────────────────────────────┬─────────────────────└ HTTPS │ ▼

──────────────────────────────────────────────────┌ Backend API

│ (FastAPI on Railway)

│ authentication, rate limiting │ ───────────────────┬───────────────────┬──────────└ │

│ ▼ ▼ ┐──────────────────┌ ┐───────────────────┌ │ │ Vector Database

│ ,pgvector or │ (Qdrant cloud)

┘──────────────────└ │ LLM Providers │ │ │ │ │ (OpenAI) │ Anthropic

│ ┘───────────────────└ │ ▼ ┐───────────────────┌ │ Monitoring │

│(LangSmith/Phoenix) │ ┘───────────────────└ Backend FastAPI ١٢.٤ هيكل بسيط١٢.٤.١ app.py :ملف """.Production RAG API with FastAPI"""

import os tapi import FastAPI, HTTPException, Depends, Header from pydantic import BaseModel from typing import Optional

angchain_openai import OpenAIEmbeddings, ChatOpenAI from langchain_chroma import Chroma

from dotenv import load_dotenv ()load_dotenv app = FastAPI(title="RAG API", version="1.0")

preload at startup # = OpenAIEmbeddings(model="text-embedding-3-small")

st_directory="/data/chroma", embedding_function=emb ("collection_name="prod

retriever = vs.as_retriever(search_kwargs=}"k": 5{)

lm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

:class AskRequest(BaseModel) question: str k: Optional]int[ = 5

:class AskResponse(BaseModel) answer: str sources: list]dict[

PI_KEYS = set(os.getenv("API_KEYS", "").split(","))

:def auth(x_api_key: str = Header(...)) :if x_api_key not in API_KEYS

raise HTTPException(401, "Invalid API key")

e_model=AskResponse, dependencies=]Depends(auth)[)@ :def ask(req: AskRequest) docs = retriever.invoke(req.question)

ctx = "\n\n".join(d.page_content for d in docs) .prompt = f"""Answer from sources only

:Sources }ctx{ Question: }req.question{ """:Answer answer = llm.invoke(prompt).content [ = sources ,source": d.metadata.get("source", "?")"{ }page": d.metadata.get("page", "?")" for d in docs

] urn AskResponse(answer=answer, sources=sources)

app.get("/health")@ :()def health atus": "ok", "indexed": vs._collection.count(){

rate limiting ١٢.٤.٢ pip install slowapi from slowapi import Limiter from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address) app.state.limiter = limiter

app.post("/ask")@ limiter.limit("10/minute")@ :def ask(req, request) ...

Railway  النشر على١٢.٤.٣ Procfile # web: uvicorn app:app --host 0.0.0.0 --port $PORT requirements.txt # fastapi uvicorn langchain langchain-openai langchain-chroma slowapi python-dotenv railway init railway up ...-railway variables set OPENAI_API_KEY=sk railway variables set API_KEYS=key1,key2

Streamlit  الواجهة األمامية بـ١٢.٥ """.Streamlit frontend that calls the RAG API"""

import os, requests, streamlit as st t="wide ,"="مساعد بحثيpage_title)st.set_page_config (")"📚 مساعد البحث األكاديميst.title

URL = os.getenv("API_URL", "http://localhost:8000") API_KEY = st.secrets.get("API_KEY")

:if "history" not in st.session_state ][ = st.session_state.history

:with st.sidebar (" اإلعدادات###")st.markdown (5 ,10 ,3 ,")"عدد المصادرk = st.slider

(":)"سؤالكq = st.text_input :and q (")"اسألif st.button :("...)"جار البحثwith st.spinner ,"r = requests.post(f"}API_URL{/ask

rs=}"X-API-Key": API_KEY{ n=}"question": q, "k": k{ :if r.ok ()data = r.json

session_state.history.append((q, data)) st.markdown(data]"answer"[) :(")"المصادرwith st.expander :for s in data]"sources"[

— f"- }s]'source'[{)st.markdown :else ("}r.status_code{ :"خطأf)st.error

تاريخ# q, data in reversed(st.session_state.history]-5:[) :("}q{ :"سf)with st.expander st.markdown(data]"answer"[) :Hugging Face Spaces نشره على

في مستودع جديد# git init . git add d space https://huggingface.co/spaces/YOUR/your-app git push space main

المصادقة الجدّية١٢.٦ : خاصة بكل عميلAPI key Supabase Auth pip install supabase from supabase import create_client

.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

:def verify_token(token) user = sb.auth.get_user(token) return user is not None

Clerk . للتركيبclerk.dev  اتباع.نظف لتطبيقات الويب الكاملة المراقبة١٢.٧ LangSmith ١٢.٧.١ import os "os.environ]"LANGCHAIN_TRACING_V2"[ = "true "..._os.environ]"LANGCHAIN_API_KEY"[ = "lsv2 "os.environ]"LANGCHAIN_PROJECT"[ = "rag-prod شجرة، توكنات، زمن: يُأس َّجلLangChain  كل استدعاء،من اللحظة .smith.langchain.com  لوحة تح ّكم على.االستدعاءات

Phoenix )Arize( ١٢.٧.٢ pip install arize-phoenix langchain-phoenix import phoenix as px واجهة محلية#

()session = px.launch_app مفتوح المصدر ،يعمل محلياً ،ممتاز للتشخيص.

١٢.٧.٣ما تراقبه 
- زمن االستجابة ( — )p50, p95, p99هل تجاوز SLA؟ 
- معدّل الخطأ — هل ترتفع؟ 
- التكلفة لك ّل استعالم — تحت السقف؟ 
- faithfulnessعلى عيّنات — تنخفض؟ خلل في النظام.

١٢.٨تحليل التكلفة مكونات التكلفة ّ ١٢.٨.١ .1التضمين عند االستيعاب :مرة (تقريباً). .2التضمين للسؤال :في كل استعالم (~ 50توكن × = M/0.02$ .)$0.000001 LLM .3لإلجابة :السياق  +اإلجابة (~ 5Kتوكن ×  M + 500/5$توكن × .)M ≈ $0.033/$15 ( Reranking .4اختياري).0.001$~ :

.5استضافة/Railway $5 :شهر .DB + إجمالي لك ّل استعالم ١٣ = $0.035~ :رياالً يمنيّا ً تقريباً.

١٢.٨.٢السعر للعميل السعر = التكلفة × ( 10–5لتغطية اإلدارة ،التحديث ،الدعم). الحجم الشهري

تكلفة سعر للعميل 1,000استعالم $35 300–$200 10,000استعالم 2,500–$1,500 $350 100,000استعالم +$10,000 $3,500

١٢.٨.٣تحسينات التكلفة المتكررة ،Redis :تخفيض  LLMتلقائياً. caching .1لالستعالمات ّ .2نموذج أصغر لألسئلة البسيطة gpt-4o-mini :يعمل لـ  %80من الحاالت. embedding .3أصغر ( 512بعداً) :توفير في الذاكرة والبحث. batch processing .4لالستيعاب :تخفيض السعر.

١٢.٩بيع  RAGكخدمة ١٢.٩.١التسعير :SaaS 
- /Starter: $29شهر 500 ،استعالم. 
- /Pro: $99شهر 5,000 ،استعالم. 
- .Enterprise: custom لمرة: مشروع ّ 
- بسيط ( 50وثيقة).1,500–500$ : 
- متوسّط ( 500وثيقة .$2,000–3,500 :)UI + 
- متقدّم ( +5Kوثيقة.+$5,000 :)agentic، multilingual ، استشارة/150–$50 :ساعة (ابد بـ  ،50$ارفع مع الخبرة).

SLA )Service Level Agreement( ١٢.٩.٢ عقدك مع العميل يحدّد: 
- التوافر ( 99% :)uptimeو .%99.9

ثوان .p95 
- زمن االستجابة5 < : ٍ 
- دقّة (إن أمكن قياسها).faithfulness ≤ 0.85 : 
- أوقات الدعم 9 :صباحا ً  5 -مسا ًء ،استجابة خالل  24ساعة.

١٢.٩.٣العقد القانوني نقاط تذ ّكرها: 
- ملكية البيانات (للعميل). 
- ملكية الكود (يعتمد). السرية. 
- بنود ّ 
- شروط اإلنهاء ( 30يوما ً مثالً). 
- المسؤولية المحدودة. استشر محاميا ً يعرف العقود التقنية .على  fiverrو  ،upworkعقود نموذجية بـ .$50

١٢.١٠الكابستون — األسبوع الثالث هذا هو تسليم  Track Bفي األسبوع الثالث من  .LLM4Yemenتقدير  5يام.

األول — المجال والمصادر اليوم ّ 
- اختر مجاالً يه ّمك (قانون ،طب ،دب ،تقنية ،إسالمي). 
- اجمع  50–20وثيقة عالية الجودة. 
- وثّق المجال في .domain.md 
- ابد مستودع .your-rag-capstone :GitHub

اليوم الثاني — االستيعاب 
- نفّذ  pipelineاالستيعاب. 
- اختر استراتيجية تقطيع (مع تبرير). 
- اختر نموذج التضمين (مع تبرير). 
- اختر قاعدة بيانات (مع تبرير). 
- وثّق في .architecture.md

اليوم الثالث — االسترجاع 
- نفّذ .hybrid search + reranking 
- اختبر على  30سؤاالً ذهبياً. 
- قِس .Recall@5 
- حسّن حتى ≥ .%80

اليوم الرابع — الواجهة ابن  Streamlitو .Gradio UI 
- ِ 
- ضف  authenticationبسيطاً. 
- زيّنها ( RTLإن كان عربياً ،فونت .)Amiri 
- اختبر مع  3مستخدمين تجريبيين.

اليوم الخامس — النشر والتسليم 
- انشر على  HF Spacesو .Railway 
- اكتب  READMEشامل. 
- شغّل  ،RAGASنشئ تقريراً. 
- احسب التكلفة لك ّل  1K، 10K، 100Kمستخدم. 
- اكتب ( :ADR )Architecture Decision Recordلماذا اختياراتك.

تسليم نهائي إلى LMS 
- رابط  GitHubالعام. ي. 
- رابط  Demoح ّ 
- 1( ADRصفحة). 
- درجة  RAGASعلى -20سؤال. 
- تحليل تكلفة ( 3سيناريوهات).

١٢.١١بعد الكابستون استثمر في: .1اللينكدإن :انشر مشروعك مع شرح .عالماتكRAG #LLM# : .Yemen# :Upwork/Fiverr .2نشئ ملفك بمشروعك كـ .portfolio item .3مجتمع محلّي :ساعد طالبين آخرين ،علّم. .4مشروع تا ٍل :كل مشروع تكسب فيه يمتد  ٣-٢شهر ،سيرتك تنمو.

مخطط ختامي You graduate this book │ ┌─────────────┼─────────────┐ ▼

▼ ▼ ┌─────────┐ ┌─────────┐ ┌──────────┐ │ │ Network │ │ Profile

│Capstone │ │ │ engaged │ │ updated │deployed │ └────┬────┘ └────┬────┘

└─────┬────┘ │ │ │ ┘──────────────┼─────────────└ ▼ ┐────────────────┌ │

First client │ │ (months 1-3)

│ ┘───────┬────────└ │ ▼ ┐────────────────┌ │$5K project-$500 │ ┘────────┬────────└ │ ▼ ┐────────────────┌ │

...Second │ │ ...Third │ │ Steady income │ ┘────────────────└

</div>

---

[← Ch 10](chapter-10.md) · [Home](README.md) · [Ch 12 →](chapter-12.md)
{% endraw %}
