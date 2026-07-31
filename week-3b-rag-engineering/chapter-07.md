# الفصل السابع · Chapter 7

{% raw %}

**RAG المتقدّم — البحث الهجين**  
*Advanced RAG — Hybrid Search & Reranking*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 25 min

**Goal:**  add BM25 to old rag_basic.

**Requirements:**  rag_basic working + rank-bm25.

**Task:**  modify rag_basic.py to add BM25 alongside vector search. Merge with RRF. Test on 5 questions. File: rag_basic_hybrid.py Success test: 
- A question containing a specific proper noun now returns the correct answer if it didn't before. 
- Recall doesn't drop below the pure version on any question.

Hint: keep the built BM25 in memory. Rebuild only when the index changes. Reference: section 7.3.

### Exercise 2 (★) — 20 min

**Goal:**  measure improvement from rerank.

**Requirements:**  golden Q-A from Chapter 3 Exercise 3.

**Task:**  measure Recall@5 before and after rerank on the same questions. File:

rerank_eval.py + notes/ch07-ex2- result.md. Success test: 
- Three-row table: vector only, vector+rerank, the difference. 
- Percentage improvement. Hint: use Cohere rerank-multilingual-v3.0.

Reference: section 7.4.

### Exercise 3 (★★) — 45 min

**Goal:**  build manual multi-query retrieval (without LangChain).

**Requirements:**  OpenAI API.

**Task:**  1. Write multi_query)question, n=3) that asks LLM to generate 3 variants. 2. For each variant, retrieve 5 documents. 3. Merge results, deduplicate by ID. 4. Test on 3 general questions and 3 specific ones. Compare with pure vector. File: multi_query_manual.py + notes/ch07-ex3compare.md.

Success test: 
- For general questions, multi-query retrieves more diverse docs. 
- For specific questions, pure vector may sometimes win (with comment(. Hint: ask LLM for JSON output: }"queries": ]"...", "...", "..."[{. Reference: section 7.6.

### Exercise 4 (★★★) — 90 min

**Goal:**  build the full advanced version and evaluate it.

**Requirements:**  all techniques work standalone.

**Task:**  integrate in rag_advanced.py: 
- Query rewriting 
- Hybrid )vector + BM25 + RRF) 
- Rerank with Cohere

- Conversation memory Then measure on a 30-question golden set: 1. Chapter 6's basic version. 2. Your advanced version. Print comparison table + bar chart. File: rag_advanced.py + eval_advanced.py + notes/ch07-ex4-results.md. Success test: 
- The advanced version outperforms by ≤10% Recall@5. 
- Query latency stays under 4 seconds. 
- Report contains an analysis of which technique contributed most. Hint: use ablation study: disable one technique and observe the impact. Reference: the full chapter, especially 7.9.

Self-assessment ☐ I understand when pure vector search fails and why BM25 complements it. ☐ I implement RRF from memory. ☐ I know when rerank is too costly (in real-time at thousands of queries). ☐ I understand HyDE and know when it helps and hurts. ☐ I can diagnose why "RAG isn't working well" by trying one of these techniques. And success is from God.

Chapter 8 — GraphRAG and Agentic RAG "And, [moreover], this is My path, which is straight, so follow it; and do not follow [other] ways." — Quran 6:153

8.1 The problem: relationships Imagine a question: "Who are Sheikh Ibn Baz's students who became judges in the Kingdom?" This question requires: 1. Identifying Ibn Baz. 2. Listing his students. 3. Filtering for judges among them.

4. Confirming employment in the Kingdom. Vector search retrieves documents containing "Ibn Baz", "students", and "judges" together. But this may not exist in a single document. The information is scattered, connected by relationships. In this case, a knowledge graph wins.

8.2 What is a Knowledge Graph? A network of nodes (entities( and edges (relations): ]Ibn Baz[ ─ taught ─▶ ]Sheikh A[ ]Ibn Baz[ ─ taught ─▶ ]Sheikh B[ ]Sheikh A[ ─ profession ─▶ ]judge[ ]Sheikh A[ ─ resides in ─▶ ]Riyadh[ The earlier question becomes: "Find X where (Ibn Baz ─ taught ─▶ X), (X ─ profession ─▶ judge), )X ─ resides in ─▶ Kingdom)." A graph query, answered with 100% precision.

8.3 When do you need a graph? 
- Complex relations: isnād chains, lineages, social networks, parent companies. 
- Multi-step traversal: "Who contributed to the product that company X launched in 2022?" 
- Counting questions: "How many scholars studied at AlAzhar between 1900–1950?" When don't you need it? 
- Most commercial RAG (customer support, document Q&A). 
- Data with no meaningful relationships.

8.4 Building a KG from text You extract relationships from text automatically via LLM:

from langchain_core.prompts import ChatPromptTempla from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0 extractor = ChatPromptTemplate.from_template(""" Extract triples (subject — relation — object( from

Return JSON only: }}"triples": ]]"S", "R", "O"[, ..

Text: }text{ """( | llm import json def extract_triples)text(: out = extractor.invoke)}"text": text{(.content return json.loads)out(]"triples"[

text = "Imam Al-Dhahabi studied under Ibn Taymiyyah print)extract_triples)text)) Expected result: ]

]"Al-Dhahabi", "studied_under", "Ibn Taymiyyah"[, ]"Al-Dhahabi", "studied_in", "Damascus"[, ]"relation", "time", "early 8th century"[ [

8.5 Storing the KG: Neo4j or NetworkX? Neo4j: professional graph database, Cypher query language, disk storage. For serious use cases. NetworkX: Python library, in-memory graph. Excellent for prototypes up to 100K nodes. pip install networkx import networkx as nx

G = nx.DiGraph((

G.add_edge("Al-Dhahabi", "Ibn Taymiyyah", relation= G.add_edge("Al-Dhahabi", "Damascus", relation="stud

# query: who studied under Ibn Taymiyyah? students = ]u for u, v, d in G.in_edges)"Ibn Taymiy

if d.get("relation"( == "studied_under" print(students)

# ]'Al-Dhahabi'[ 8.6 GraphRAG: combining vector and graph Microsoft GraphRAG (open, 2024) does: 1. Extracts a KG from documents. 2. Groups nodes into "communities" (community detection). 3. Summarizes each community. 4. On a query, searches relevant summaries and nodes. In LangChain, a simpler approach:

from langchain_community.graphs import NetworkxEnti graph = NetworkxEntityGraph)(

# add edges for s, r, o in all_triples: graph.add_node(s(; graph.add_node)o( graph._graph.add_edge)s, o, relation=r)

# query def graph_query(question): # 1. extract entities from question

entities_prompt = ChatPromptTemplate.from_templ "Extract entities from the question as JSON ( | llm ents = json.loads)entities_prompt.invoke(}"q":

# 2. expand: get all neighbors related = set)( for e in ents: if e in graph._graph:

related.update(graph._graph.neighbors(e # 3. send context + question to LLM context = "\n".join) f"}u{ — }d]'relation'[{ — }v{"

for u, v, d in graph._graph.edges(data=True if u in related or v in related ( answer = llm.invoke)

f"Information:\n}context{\n\nQuestion: }que ).content return answer

8.7 Agentic RAG: when the agent decides In normal RAG, retrieval is part of the production line. Each question = one retrieval. In Agentic RAG, the model decides: 
- Do I need retrieval at all? 
- What do I search? 
- Is what I found enough? Should I search again with different phrasing? 
- When do I stop?

This means tool calling. The model issues operational decisions.

8.7.1 Building a simple Agentic RAG from langchain_openai import ChatOpenAI

from langchain.agents import tool, AgentExecutor, c from langchain_core.prompts import ChatPromptTempla

@tool def search_docs(query: str( -> str:

"""Search company documents for information. Pa docs = retriever.invoke(query(

return "\n\n".join)d.page_content for d in docs @tool def calculator(expression: str) -> str:

"""Evaluate a math expression. Example: '2 * (3 try: return str(eval)expression, }"__builtins__ except: return "Expression error"

tools = ]search_docs, calculator[ llm = ChatOpenAI(model="gpt-4o", temperature=0(

prompt = ChatPromptTemplate.from_messages(] ("system", "You are an assistant answering ques "Use search_docs to search. " "Use calculator for math. "

"Search multiple times if needed."), ("human", "}input{"), ("placeholder", "}agent_scratchpad{"), [(

agent = create_openai_tools_agent)llm, tools, promp executor = AgentExecutor(agent=agent, tools=tools,

result = executor.invoke)}"input":

"What were total sales last quarter, and what w {( What happens )verbose=True shows it):

> Entering AgentExecutor chain...

Invoking: `search_docs` with `}'query': 'sales last ]results: sales 850,000 SAR[

Invoking: `search_docs` with `}'query': 'sales prio ]results: sales 720,000 SAR[

Invoking: `calculator` with `}'expression': '(85000 ]18.05[ > Finished chain.

Answer: Last quarter's sales were 850,000 SAR, grow 8.8 Multi-hop retrieval Question: "What book was written by the sheikh who taught Ibn Qudamah?" This is two hops: 1. Ibn Qudamah studied under ___ (Ibn al-Munna, say). 2. Ibn al-Munna wrote ___ . Agentic RAG builds this automatically:

Hop 1: search "teachers of Ibn Qudamah" → "Ibn al-M Hop 2: search "books by Ibn al-Munna" → "Kitab al-F Answer: "Kitab al-Furu"

8.9 Project 2 — beginnings In this chapter we begin building Project 2: an Arabic academic research assistant. The design: 
- Inputs: a folder of Arabic academic PDFs (theses, papers). 
- Output: a Streamlit interface answering research questions, extracting citations, linking concepts. 
- Architecture: Agentic RAG with GraphRAG for the citation network. In this chapter we build the agentic part. Subsequent chapters add: RAGAS evaluation (9(, Arabic academic processing (11), deployment )12).

Core code File: project2_agent.py """Project 2 — Agentic Research Assistant for Arabi

import os from langchain_community.document_loaders import Di

from langchain_text_splitters import RecursiveChara from langchain_openai import OpenAIEmbeddings, Chat from langchain_chroma import Chroma

from langchain.agents import tool, AgentExecutor, c from langchain_core.prompts import ChatPromptTempla from dotenv import load_dotenv

load_dotenv((

# -------- INDEX -------loader = DirectoryLoader("./papers", glob="*.pdf", loader_cls=PyPDFLoader) docs = loader.load)(

splitter = RecursiveCharacterTextSplitter( chunk_size=900, chunk_overlap=150,

separators=]"\n\n", "\n", " "؟,"." ,""۔, "?", " ( chunks = splitter.split_documents)docs(

emb = OpenAIEmbeddings)model="text-embedding-3-smal vs = Chroma.from_documents( chunks, emb, persist_directory="./p2_chroma", )

retriever = vs.as_retriever(search_kwargs=}"k": 5{(

# -------- TOOLS -------@tool def search_papers)query: str( -> str: """Search the academic papers. Pass a specific docs = retriever.invoke)query( out = ][ for d in docs: src = d.metadata.get)"source", "?"( page = d.metadata.get)"page", "?"(

out.append)f"]}src{ p.}page{[ }d.page_conte return "\n\n".join(out)

@tool def list_papers)( -> str: """List the available papers.""" files = set(d.metadata.get("source", "") for d return "\n".join(sorted)files)(

@tool def find_citations(paper_filename: str( -> str:

"""Extract citations and references from a spec matching = ]d for d in docs

if paper_filename in d.metadata.get text = "\n".join)d.page_content for d in matchi

cite_prompt = ChatPromptTemplate.from_template(

"Extract references from this text as a lis )

return (cite_prompt | ChatOpenAI(model="gpt-4o}"t": text]:8000[{ ).content

tools = ]search_papers, list_papers, find_citations # -------- AGENT -------prompt = ChatPromptTemplate.from_messages(] )"system", "You are an academic research assistant. When "1. Use search_papers for searching.\n"

"2. Provide literal quotations with their sour "3. Don't invent. If not found, say so.\n"

"4. Use find_citations to extract references o ("human", "}input{"(, ("placeholder", "}agent_scratchpad{"), [( llm = ChatOpenAI)model="gpt-4o", temperature=0(

agent = create_openai_tools_agent)llm, tools, promp executor = AgentExecutor(agent=agent, tools=tools,

# -------- RUN -------if __name__ == "__main__": while True: q = input)"\nResearch question: "(.strip)(

if not q: break print(executor.invoke)}"input": q{)]"output Run now. Place 3-5 Arabic papers in ./papers, ask questions, watch the agent search then answer.

8.10 When to use Agentic and when not? Use it when: 
- You need multiple search hops. 
- The user may request varied operations (search, calculation, filtering(. 
- Answers require gathering information from several sources. Don't use it when: 
- Most questions are simple (regular RAG suffices and is faster).

- Cost is sensitive (the agent may invoke LLM 5–10 times per question). 
- Latency is critical (> 2 seconds). Cost approximately: Agentic RAG costs 3–7× regular RAG. A real trade-off.

8.11 Agentic architecture User Query │ ▼ ┌────────────────┐ │

LLM Agent │ │ )gpt-4o)

│ └───────┬────────┘ │ ┌─────────────┼─────────────┐ ▼ ▼ ▼ ┌──────────┐

┌──────────┐ ┌──────────┐ │ search │ │ │ list │ find │ │ papers

│ │ papers │ │ citations│ └─────┬────┘ └─────┬────┘ └─────┬────┘

│ │ │ └─────────────┼─────────────┘ │ ▼ ┌────────────────┐ │ Tool result

│ │ → back to Agent│ └────────┬───────┘ │ │ (loop until done)

▼ ┌────────────────┐ │ Final answer │ └────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل السابع
 تمرين  ٢٥ — )★( ١دقيقة

**الهدف:** إضافة  BM25لـ  rag_basicالقديم. المتطلبات rag_basic :يعمل .rank-bm25 +

**المهمّة:** عدّل  rag_basic.pyليُأضيف  BM25إلى جانب البحث المتجهي. ادمج بـ  .RRFاختبر على  5سئلة. الملفrag_basic_hybrid.py : اختبار النجاح: 
- سؤال يحوي اسم علم محدّد يعطي اإلجابة الصحيحة اآلن لو لم يكن يعطيها قبالً. ي سؤال. 
- ال يق ّل  Recallعن النسخة البحتة في ّ

تلميحّ : خزن  BM25المبني في الذاكرة .عد بناءه فقط عند تغيير الفهرس. المرجع :فقرة .٧.٣

تمرين  ٢٠ — )★( ٢دقيقة

**الهدف:** قياس التحسّن بـ .rerank المتطلبات golden Q-A :من تمرين  ٣في الفصل الثالث.

**المهمّة:** قِس  Recall@5قبل  rerankوبعده على نفس األسئلة. الملف-notes/ch07-ex2 + rerank_eval.py : .result.md اختبار النجاح: 
- جدول من  3صفوف vector :فقط ،vector+rerank ،الفرق. 
- النسبة المئوية للتحسّن. تلميح :استخدم .Cohere rerank-multilingual-v3.0 المرجع :فقرة .٧.٤

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** بناء  multi-query retrievalيدويا ً (دون .)LangChain المتطلبات.OpenAI API :

**المهمّة:**  .1اكتب دالة ) multi_query(question, n=3تطلب من LLMتوليد  3صياغات. .2لك ّل صياغة ،استرجع  5وثائق. المكررات بـ .ID .3ادمج النتائج ،زل ّ .4اختبر على  3سئلة عامة و  3محدّدة .قارن بـ  vectorبحت. الملف-notes/ch07-ex3 + multi_query_manual.py : .compare.md اختبار النجاح: تنوعاً. 
- في األسئلة العامة multi-query ،يجلب وثائق كثر ّ 
- في األسئلة المحدّدة vector ،البحت قد يفوز حيانا ً (مع تعليق).

تلميح :اطلب من  LLMإخراج ,"..."[ :"queries"{ :JSON ".}]"..." ,"... المرجع :فقرة .٧.٦

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء النسخة الكاملة المتقدّمة وتقييمها. المتطلبات :جميع التقنيات تعمل بمفردها.

**المهمّة:** ادمج في :rag_advanced.py 
- Query rewriting 
- (Hybrid )vector + BM25 + RRF 
- Rerankبـ Cohere 
- Memoryللحوار ثم قِس على :golden 30-Q .1نسخة الفصل السادس البسيطة. .2نسختك المتقدّمة. ي. اطبع جدول مقارنة  +رسم بيانـ ّ

الملف+ eval_advanced.py + rag_advanced.py : .notes/ch07-ex4-results.md اختبار النجاح: تتفوق بـ ≥.Recall@5 %10 
- النسخة المتقدّمة ّ ثوان. 
- زمن االستعالم لم يتجاوز 4 ٍ ي تقنية ساهمت كثر. 
- التقرير يحوي تحليل ّ تلميح :استخدم ّ :Ablation study عطل تقنية واحدة وانظر التأثير. المرجع :كامل الفصل ،خاصة .٧.٩

التقييم الذاتي ☐ فهم متى يفشل البحث المتجهي البحت ولماذا  BM25يكمله. ☐ نفّذ  RRFمن ذاكرتي. ☐ عرف متى يكون  rerankمكلفا ً جدا ً (في  Real-timeعند آالف االستعالمات). يضر. ☐ فهم  HyDEو عرف متى يساعد ومتى ّ

☐ ستطيع تشخيص لماذا « RAGال يعمل بشكل جيد» عبر تجربة واحدة من هذه التقنيات. وهللا الموفّق.

الفصل الثامن —  GraphRAGو Agentic RAG سبُلَ﴾ — ا نعام١٥٣ : اطي ُم ْست َ ِقي ًما فَات َّ ِبعُوهُ ۖ َو َال تَت َّ ِبعُوا ال ُّ ص َر ِ ﴿وأ َ َّن ٰ َهذَا ِ َ

٨.١المشكلة :العالقات تخيّل سؤاالً« :من هم تالمذة شيخ ابن باز الذين صبحوا قضاة في المملكة؟». هذا السؤال يحتاج: .1تحديد ابن باز. .2قائمة تالمذته. .3تصفية القضاة منهم. .4تأكيد العمل في المملكة. البحث المتجهي يجلب وثائق فيها «ابن باز» و«تالمذة» و«قضاة» معاً .لكن هذا قد متفرقة ،مرتبطة عبر عالقات. ال يوجد في وثيقة واحدة .المعلومات ّ

في هذه الحالة ،الرسم البياني المعرفي ( )Knowledge Graphيفوز.

٨.٢ما هو Knowledge Graph؟ شبكة من عقد ( )entitiesوحواف (:)relations [ابن باز] ─ ّ علم ─▶ [الشيخ فالن] [ابن باز] ─ ّ علم ─▶ [الشيخ عالّن] [الشيخ فالن] ─ مهنته ─▶ [قاض] [الشيخ فالن] ─ يقيم في ─▶ [الرياض] السؤال السابق يصبح« :اعثر على  Xحيث (ابن باز ─ علّم ─▶ ─ X( ،)X قاض) ─ X( ،يقيم في ─▶ المملكة)» .استعالم بياني ،يُأجاب بدقّة مهنته ─▶ ٍ .100%

٨.٣متى تحتاج Graph؟ 
- العالقات المركبة :سالسل األسانيد ،نساب ،شبكات اجتماعية ،شركات تابعة. 
- التتبّع متعدد الخطوات« :من ساهم في تطوير المنتج الذي طلقته شركة X في 2022؟».

«كم عدد العلماء الذين درسوا في األزهر بين:
- األسئلة العدّية .»؟1900-1950 متى ال تحتاجها؟ .) سئلة وثائق، التجاري (دعم عمالءRAG 
- معظم .
- بيانات بال عالقات ذات معنى

من النصوصKG  بناء٨.٤ :LLM النص تلقائيا ً عبر تستخرج العالقات من ّ

om langchain_core.prompts import ChatPromptTemplate from langchain_openai import ChatOpenAI

lm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

""")extractor = ChatPromptTemplate.from_template subject — relation — object) استخرج العالقات الثالثية

}triples": ]]"S", "R", "O"[, ...["{{ : فقطJSON أرجع }text{ :ّالنص

llm | ("""

import json :def extract_triples(text) out = extractor.invoke(}"text": text{).content return json.loads(out)]"triples"[

= "درس اإلمام الذهبي على يد ابن تيمية في دمشق فtext print(extract_triples(text)) :نتيجة متوقّعة [ ,]" "ابن تيمية," "درس_عند,"["الذهبي ,]" "دمشق," "درس_في,"["الذهبي ]" "أوائل القرن الثامن," "زمن,"["العالقة ]

٨.٥تخزين  KG: Neo4jأو NetworkX؟ :Neo4jقاعدة بيانات بيانية احترافية ،استعالم  ،Cypherتخزين قرص .للحاالت الجدّية. :NetworkXمكتبة بايثون ،رسم في الذاكرة .ممتازة للنماذج التجريبية حتى 100Kعقدة. pip install networkx import networkx as nx

()G = nx.DiGraph ")G.add_edgeالذهبي"" ,ابن تيمية""=relation ,درس_عند ")G.add_edgeالذهبي"" ,دمشق""=relation ,درس_في"(

#استعالم :من درس عند ابن تيمية؟

")students = ]u for u, v, d in G.in_edgesابن تيمية" )"" == if d.get("relationدرس_عند"] )print(students

'[ #الذهبي'] وVector  المزج بين:GraphRAG ٨.٦ Graph :) يفعل2024 ، (مفتوحMicrosoft GraphRAG . من الوثائقKG  يستخرج.1 .)community detection( » يج ّمع العقد في «مجتمعات.2 . يل ّخص كل مجتمع.3 . يبحث في المل ّخصات والعقد ذات الصلة، عند سؤال.4 : طريقة بسط،LangChain في

ngchain_community.graphs import NetworkxEntityGraph ()graph = NetworkxEntityGraph

add edges # :for s, r, o in all_triples graph.add_node(s); graph.add_node(o) graph._graph.add_edge(s, o, relation=r)

query # :def graph_query(question) extract entities from question .1 #

ities_prompt = ChatPromptTemplate.from_template JSON: }q{ "استخرج الكيانات من السؤال كقائمة llm | (

ntities_prompt.invoke(}"q": question{).content)

expand: get all neighbors .2 # ()related = set :for e in ents :if e in graph._graph

lated.update(graph._graph.neighbors(e))

send context + question to LLM .3 # )context = "\n".join "f"}u{ — }d]'relation'[{ — }v{

or u, v, d in graph._graph.edges(data=True) if u in related or v in related ( )answer = llm.invoke

"fالمعلوماتn}context{\n\n\:السؤالuestion{ : (content. return answer

يقرر الوكيل :Agentic RAG ٨.٧حين ّ في  RAGالعادي ،االسترجاع جزء من خط اإلنتاج .كل سؤال = استرجاع واحد. يقرر: في  ،Agentic RAGالنموذج هو من ّ 
- هل حتاج لالسترجاع صالً؟ 
- ماذا بحث؟ 
- هل ما وجدته كافٍ ؟ هل بحث ثانية بصياغة مختلفة؟ 
- متى توقّف؟ هذا يعني استدعاء أدوات ( .)tool callingالنموذج يصدر قرارات تشغيلية.

٨.٧.١بناء  Agentic RAGبسيط from langchain_openai import ChatOpenAI

port tool, AgentExecutor, create_openai_tools_agent om langchain_core.prompts import ChatPromptTemplate

tool@ :def search_docs(query: str) -> str ّر استفسار مر."""ابحث في وثائق الشركة عن معلومات docs = retriever.invoke(query)

n "\n\n".join(d.page_content for d in docs]:3[)

tool@ :def calculator(expression: str) -> str """.'(4 + 3) * 2' : مثال.ً ً رياضيا """احسب تعبيرا

urn str(eval(expression, }"__builtins__": }{{)) " "خطأ في التعبيرexcept: return

tools = ]search_docs, calculator[ llm = ChatOpenAI(model="gpt-4o", temperature=0)

[)prompt = ChatPromptTemplate.from_messages "أنت مساعد تجيب على أسئلة عن وثائق ا,"system") " . للبحثsearch_docs "استخدم " . للحساباتcalculator "استخدم ّ"ابحث ع ,(".ّات إن لزم دة مر ,("human", "}input{")

,("placeholder", "}agent_scratchpad{") (] ent = create_openai_tools_agent(llm, tools, prompt)

entExecutor(agent=agent, tools=tools, verbose=True)

:"result = executor.invoke(}"input ّه عن وكم نسبة نمو،"ما إجمالي مبيعات الربع األخير (} :) يعرضهverbose=True( ما يحدث ...Entering AgentExecutor chain <

'مبيعات الر:'query'{` Invoking: `search_docs` with ] لاير850,000  المبيعات:[نتائج

'مبيعات الر:'query'{` Invoking: `search_docs` with ] لاير720,000  المبيعات:[نتائج

`}'expression': '(850000 - 720000) / 720000 * 100'{ ]18.05[ .Finished chain <

ع%18.05 ّ بنمو، لاير850,000  مبيعات الربع األخير:اإلجابة Multi-hop Retrieval ٨.٨ درس ابن قدامة؟». سؤال« :ما الكتاب الذي لّفه الشيخ الذي ّ هذه قفزتان: .1ابن قدامة درس عند ___ (ابن المنّى مثالً). .2ابن المنّى لّف ___ . Agentic RAGيبني هذا تلقائياً: ّى" " Hop 1: searchأساتذة ابن قدامة" → "ابن المن ّى" → "كتاب الفروع" " Hop 2: searchكتب ابن المن " :Answerكتاب الفروع"

٨.٩مشروع  — ٢البداية نبد في هذا الفصل بناء مشروع  :٢مساعد بحث لألكاديميين العرب. التصميم: 
- مدخالت :مجلد  PDFsكاديمية عربية ( طروحات ،بحاث).

، تستخرج اقتباسات، تجيب على سئلة بحثية،Streamlit  واجهة:
- خرج .تربط مفاهيم . لشبكة االقتباساتGraphRAG  معAgentic RAG :
- بنية ،)٩( RAGAS  تقييم: الفصول التالية تُأضيف.في هذا الفصل نبني الجزء الوكيلي .)١٢(  نشر،)١١( معالجة عربية كاديمية

الكود األساسي project2_agent.py :ملف t 2 — Agentic Research Assistant for Arabic PDFs"""

import os ocument_loaders import DirectoryLoader, PyPDFLoader

ext_splitters import RecursiveCharacterTextSplitter angchain_openai import OpenAIEmbeddings, ChatOpenAI from langchain_chroma import Chroma

port tool, AgentExecutor, create_openai_tools_agent om langchain_core.prompts import ChatPromptTemplate from dotenv import load_dotenv

()load_dotenv -------- INDEX -------- # ,"loader = DirectoryLoader("./papers", glob="*.pdf (loader_cls=PyPDFLoader ()docs = loader.load )splitter = RecursiveCharacterTextSplitter ,chunk_size=900, chunk_overlap=150

" ,"?" ," "؟,"." ," "۔,"n\n", "\n\"[=separators ( chunks = splitter.split_documents(docs) = OpenAIEmbeddings(model="text-embedding-3-small") )vs = Chroma.from_documents ,"chunks, emb, persist_directory="./p2_chroma (

retriever = vs.as_retriever(search_kwargs=}"k": 5{)

-------- TOOLS -------- # tool@ :def search_papers(query: str) -> str

ً ًّ مح ددا ّر استفسارا مر."""ابحث في األوراق األكاديمية docs = retriever.invoke(query) ][ = out :for d in docs src = d.metadata.get("source", "?") page = d.metadata.get("page", "?")

ontent]:300[{ ]}page{.} صsrc{["f)out.append return "\n\n".join(out)

tool@ :def list_papers() -> str """."""اعرض قائمة األوراق المتاحة

set(d.metadata.get("source", "") for d in docs) return "\n".join(sorted(files))

tool@ :def find_citations(paper_filename: str) -> str ّ"""استخرج االقتباسات والمراجع من ورقة مح """.ددة matching = ]d for d in docs

ame in d.metadata.get("source", "")

t = "\n".join(d.page_content for d in matching)

)cite_prompt = ChatPromptTemplate.from_template كل مرجع."استخرج المراجع من هذا النصّ كقائمة (

rompt | ChatOpenAI(model="gpt-4o-mini")).invoke }t": text]:8000["{ content.(

ools = ]search_papers, list_papers, find_citations[ -------- AGENT -------- # [)prompt = ChatPromptTemplate.from_messages ,"system") "n\: عند اإلجابة."أنت مساعد بحث أكاديمي "n\. للبحثsearch_papers  استخدم.١" "n\. اعرض اقتباسات حرفية مع مصادرها.٢" "n\.ُل ذلك ق، إن لم تجد. ال تخترع.٣" الستخراج المراجع عندfind_citations  استخدم.٤" ,("human", "}input{") ,("placeholder", "}agent_scratchpad{") (] llm = ChatOpenAI(model="gpt-4o", temperature=0)

ent = create_openai_tools_agent(llm, tools, prompt)

)entExecutor(agent=agent, tools=tools, verbose=True -------- RUN -------- # :"__if __name__ == "__main :while True n\")q = inputسؤالك البحثي()strip.(" : if not q: break

)["nt(executor.invoke(}"input": q{)]"output شغّل اآلن .ضع  5-3وراق عربية في  ،papers/.اطرح سئلة ،شاهد الوكيل يبحث ثم يجيب.

٨.١٠متى تستخدم  Agenticومتى ال؟ استخدمها حين: 
- تحتاج عدّة قفزات بحث. متنوعة (بحث ،حساب ،تصفية). 
- المستخدم قد يطلب عمليات ّ 
- اإلجابة تحتاج جمع معلومات من عدّة مصادر. ال تستخدمها حين: 
- معظم األسئلة بسيطة ( RAGعادي يكفي ويكون سرع).

.) مرات لسؤال واحدLLM 5-10 
- التكلفة حسّاسة (الوكيل قد يستدعي .) ثانية2 <( ) حرجlatency( 
- ال ُأكمون Trade-off . عاديRAG × سعر7-3  يكلّفAgentic RAG :ًالتكلفة تقريبا .حقيقي

ّ  مخ٨.١١ Agentic طط معماري User Query │ ▼ ┐────────────────┌ │

LLM Agent │ │ (gpt-4o)

│ ┘────────┬───────└ │ ┐─────────────┼─────────────┌ ▼ ▼ ▼ ┐──────────┌

┐──────────┌ ┐──────────┌ │ │ │ search │papers │ │ list │ papers

│ │ find │ │ citations │ ┘────┬─────└ ┘────┬─────└ ┘────┬─────└

│ │ │ ┘─────────────┼─────────────└ │ ▼ ┐────────────────┌ │

Tool result │ │back to Agent → │ ┘───────┬────────└ │ (loop until done)

│ ▼ ┐────────────────┌ │ Final answer │ ┘────────────────└

</div>

---

[← Ch 6](chapter-06.md) · [Home](README.md) · [Ch 8 →](chapter-08.md)
{% endraw %}
