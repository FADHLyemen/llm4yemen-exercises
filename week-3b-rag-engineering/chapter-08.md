# الفصل الثامن · Chapter 8

{% raw %}

**GraphRAG و Agentic RAG**  
*GraphRAG and Agentic RAG*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 20 min

**Goal:**  build a small KG from text.

**Requirements:**  OpenAI API + networkx.

**Task:**  extract triples from 5 historical paragraphs, build a DiGraph, render with matplotlib. File: kg_demo.py + kg_graph.png. Success test: 
- ≤10 nodes, ≤10 edges. 
- Readable image. Hint: nx.draw(G,

with_labels=True( for simple drawing. Reference: sections 8.4 and 8.5.

### Exercise 2 (★) — 25 min

**Goal:**  run basic Project 2.

**Requirements:**  3 Arabic PDF papers.

**Task:**  run project2_agent.py. Ask 5 research questions. Log agent behavior )verbose). File: notes/ch08-ex2-runlog.md Success test: 
- At least two answers contain quotations with sources. 
- At least one question where the agent calls two tools. Hint: the chosen papers must contain extractable text (not scanned(. Reference: section 8.9.

### Exercise 3 (★★) — 45 min

**Goal:**  add a multi-hop tool to the agent.

**Requirements:**  project2_agent.py working.

**Task:**  add a tool compare_papers(paper1, paper2, aspect) that takes two papers and an aspect )e.g., "methodology"), searches each, and returns a comparison. File: project2_compare.py Success test: 
- Test: "Compare methodology of papers X and Y." 
- The agent calls compare_papers. 
- The answer has two clear sections. Hint: the tool internally calls LLM to compare. Accepts latency for quality. Reference: section 8.7.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a full hybrid GraphRAG.

**Requirements:**  networkx + LangChain + 5 papers.

**Task:**  build graph_rag_full.py: 1. Extract entities and relations from each paper (author, year, topic, references). 2. Build a unified DiGraph. 3. Create a query_graph)entity) tool returning entity neighbors. 4. Add it to Project 2's agent. 5. Test with a question requiring the graph: "Which authors are mentioned in more than one paper?" File:

graph_rag_full.py + notes/ch08-ex4- result.md. Success test: 
- KG contains ≤30 nodes from 5 papers. 
- "Common authors" question is answered correctly. 
- The agent calls query_graph at least twice. Hint: save the KG as a pickle file after building, so you don't rebuild every time.

Reference: sections 8.4 — 8.6 and 8.7.

Self-assessment ☐ I know when a Knowledge Graph beats Vector Search. ☐ I extract triples from text via LLM. ☐ I build an agent with create_openai_tools_agent and at least three tools. ☐ I understand the cost of Agentic RAG and decide when not to use it. ☐ My Project 2 is working and responds to research questions. And success is from God.

Chapter 9 — Evaluating RAG Systems "And weigh with an even balance." — Quran 17:35

9.1 The problem: "looks great" You built RAG, tested it on 3 questions, it answered well. You showed it to a client; they liked it. You took the deposit and deployed. A week later: "The system sometimes invents, sometimes ignores the documents, sometimes gives shallow answers." What went wrong? What happened: you relied on "subjective impression." RAG needs numerical evaluation, just as a software library needs unit tests.

In this chapter, we learn: 
- The three core metrics: faithfulness, answer relevance, context relevance. 
- The RAGAS framework: the industry standard for RAG evaluation. 
- Building a golden test set for your domain. 
- LLM-as-judge: when it works and when it misleads. 
- Continuous evaluation in production.

9.2 The three metrics 9.2.1 Faithfulness "Is every claim in the answer supported by the sources used?" Measurement method: we decompose the answer into separate claims, and for each claim ask another LLM: "Is this claim present in the context?" Faithfulness = (supported claims( / )total claims)

Score 1.0 = no invention. 0.6 = 40% of the answer is invented. This is the most important metric, because hallucination is RAG's killer failure.

9.2.2 Answer Relevance "Does the answer answer the question?" It can be faithful (only mentions what's in the context) but talk about a side topic. Measurement: LLM generates a "reverse" question from the answer; we measure its similarity to the original. Score 0.85 is good. 0.5 = the answer is on a side, not on the question.

9.2.3 Context Relevance "Are the retrieved passages related to the question?" This measures retrieval quality, not generation. We measure the fraction of retrieved passages that were "actually used" in the answer.

A low score here → problem in chunking, embedding, or retrieval, not in the LLM.

9.2.4 Additional metrics 
- Context Recall: is all required information present in the retrieved context? (requires golden answer( 
- Answer Correctness: comparing the answer to the golden answer. 
- Latency and Cost: in production.

9.3 RAGAS — the standard framework RAGAS )Retrieval-Augmented Generation Assessment) is an open-source library that applies these metrics.

9.3.1 Installation pip install ragas datasets 9.3.2 Data structure RAGAS needs for each question: 
- question 
- answer — your system's answer 
- contexts — the retrieved passages (list( 
- ground_truth (optional) — the correct answer

9.3.3 A complete example File: ragas_eval.py """Evaluate Project 1 with RAGAS."""

import os from datasets import Dataset from ragas import evaluate from ragas.metrics import ( faithfulness, answer_relevancy, context_precision, context_recall, )

from langchain_openai import ChatOpenAI, OpenAIEmbe from langchain_chroma import Chroma from dotenv import load_dotenv

load_dotenv)(

# 1. setup retrieval emb = OpenAIEmbeddings(model="text-embedding-3-smal vs = Chroma(persist_directory="./chroma_lc", embedding_function=emb, collection_name="langchain")

retriever = vs.as_retriever(search_kwargs=}"k": 5{)

llm = ChatOpenAI)model="gpt-4o-mini", temperature=0 # 2. golden test set test_questions = ] }

"question": "What is the central idea of th "ground_truth": "The book centers on...", {, }

"question": "Who is the author?", "ground_truth": "Dr. So-and-so", {, # ... 30+ questions for meaningful evaluation [

# 3. run RAG on each question, collect contexts and results = }"question": ][, "answer": ][, "contexts" for item in test_questions: q = item]"question"[ docs = retriever.invoke(q( contexts = ]d.page_content for d in docs[ prompt = f"""Answer from the context: Context: }chr(10(.join)contexts({

Question: }q{ Answer:""" ans = llm.invoke)prompt(.content results]"question"[.append)q( results]"answer"[.append)ans(

results]"contexts"[.append)contexts(

results]"ground_truth"[.append)item]"ground_tru ds = Dataset.from_dict(results)

# 4. evaluate scores = evaluate( ds, metrics=] faithfulness, answer_relevancy, context_precision, context_recall, [, ) print)scores)

9.3.4 Interpreting results } 'faithfulness': 0.87, 'answer_relevancy': 0.91, 'context_precision': 0.78,

'context_recall': 0.83, { 
- faithfulness 0.87 = 13% of claims unsupported. Must fix. 
- answer_relevancy 0.91 = answers in the heart of the question. 
- context_precision 0.78 = 22% of retrieved passages unhelpful. Needs reranking. 
- context_recall 0.83 = 17% of required information didn't reach the context. Needs better chunking or larger k.

9.4 Building the golden test set The most important step, and the most tedious.

9.4.1 How many questions? 
- 20 questions = minimum. 
- 50 questions = reasonable statistical confidence. 
- 100+ = production-grade reliability.

9.4.2 Question mix 1. Easy (50%(: "When was the company founded?" 2. Medium (30%): "Explain the difference between products A and B." 3. Hard )20%): "Suggest a pricing plan based on the prices in the documents."

9.4.3 Category diversity General questions, detailed questions, counting questions, abstract questions, single-paper questions, two-paper synthesis questions.

9.4.4 How to write them quickly? Ask LLM to generate them based on a sample of documents:

gen_prompt = """From the text below, generate 5 que Return JSON: ]}}"q": "...", "a": "..."{{[.

Text: }chunk{"""

Then review manually. Don't rely on LLM alone for the test set.

9.5 LLM-as-judge Using LLM to evaluate LLM answers. Sounds circular, but it works because evaluation is easier than generation.

9.5.1 Simple implementation judge_prompt = """Rate the answer to the question a Score 1 to 5: 5 = excellent, 4 = good, 3 = acceptable, 2 = weak,

Question: }q{ Reference: }ref{ Provided answer: }ans{ Return: }}"score": N, "reason": "..."{{"""

def judge(q, ref, ans(:

res = llm.invoke(judge_prompt.format(q=q, ref=r return json.loads)res)

9.5.2 When does LLM-as-judge fail? 
- Mismatched languages: if the question is Arabic and the reference is Arabic, ensure the judge understands Arabic. 
- Bias toward longer answers: GPT-4 tends to prefer longer answers. Explicitly tell it "do not prefer longer answers." 
- Bias toward the same model: GPT-4 may favor GPT-4 answers over Claude's. Use a different model as judge.

9.5.3 Pairwise comparison More stable than scoring:

pair_prompt = """Which answer is better for the que Question: }q{ Answer A: }a{ Answer B: }b{

Reply: A or B or TIE.""" Then compute each answer's win rate over the test set.

9.6 Diagnosing failing metrics If faithfulness drops: 
- Prompt allows invention — add stronger wording. 
- Insufficient passages — increase k. 
- Weak model — try a larger one.

If answer relevance drops: 
- Prompt drifts off-topic — review the template. 
- Model jumps outside context — lower temperature.

If context precision drops: 
- Bad chunking — try recursive or semantic. 
- Bad embedding — try a better model.

- No rerank — add it.

If context recall drops: 
- k too small — increase it. 
- Chunking loses information — review size and overlap. 
- Embedding doesn't capture the question type — try a multilingual model.

9.7 Continuous evaluation in production In production, new questions arrive that you didn't anticipate. Continuous evaluation: 1. Log every query: question, context, answer, time, cost. 2. Sample a fraction: 5% of queries are sent to LLM-asjudge for automatic evaluation. 3. Alert: if faithfulness on the average of the last 100 queries drops below 0.85, send an alert. Tools: LangSmith, Phoenix (Arize), Langfuse.

File: langsmith_setup.py import os os.environ]"LANGCHAIN_TRACING_V2"[ = "true" os.environ]"LANGCHAIN_API_KEY"[ = "lsv2_..." os.environ]"LANGCHAIN_PROJECT"[ = "rag-prod"

# now every LangChain call is traced automatically 9.8 Hands-on: running RAGAS on Project 1 Place advanced Project 1 (Chapter 7( in a folder, prepare a 30question golden set about your documents, run: from ragas import evaluate

from ragas.metrics import faithfulness, answer_rele scores_v1 = evaluate(ds_v1, metrics=]faithfulness, scores_v3 = evaluate)ds_v3, metrics=]faithfulness,

print("v1 (basic(:

", scores_v1(

print)"v3 (advanced):", scores_v3( Compare. On our experimental data: v1 )basic):

}'faithfulness': 0.79, 'answer_relev v3 )advanced): }'faithfulness': 0.91, 'answer_relev 10–15% improvement. These metrics let you prove to your client that improvements are real, not just impressionistic.

9.9 Evaluation-layer architecture Production App │ ▼ ┌──────────────────┐ │

Trace logger │ │ (LangSmith / │ │ Phoenix / │ │ Langfuse(

│ └─────────┬────────┘ │ each query stored: │ q, ctx, answer, latency, cost ▼ ┌──────────────────┐ │

Sampler 5% │ └─────────┬────────┘ │ ▼ ┌──────────────────┐ │

RAGAS evaluator │ │ )offline batch) │ └─────────┬────────┘ │ ▼ ┌──────────────────┐ │

Dashboard │ │ +alerts │ └──────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الثامن
 دقيقة٢٠ — )★( ١ تمرين .نص ّ  صغير منKG  بناء:الهدف

المتطلبات.OpenAI API + networkx : ابن  ،DiGraphارسمها

**المهمّة:** استخرج العالقات الثالثية من  ٥فقرات تاريخيةِ ، بـ .matplotlib الملف.kg_graph.png + kg_demo.py : اختبار النجاح: 
- ≥ 10عقد 10≥ ،حواف. 
- صورة قابلة للقراءة. تلميح nx.draw(G, with_labels=True) :للرسم البسيط. المرجع :فقرات  ٨.٤و.٨.٥

تمرين  ٢٥ — )★( ٢دقيقة

**الهدف:** تشغيل مشروع  ٢األساسي. المتطلبات 3 :وراق  PDFعربية.

**المهمّة:** نفّذ  .project2_agent.pyاطرح  5سئلة بحثية .س ّجل سلوك الوكيل (.)verbose

الملفnotes/ch08-ex2-runlog.md : اختبار النجاح: 
- إجابتان على األقل تحويان اقتباسات مع المصدر. 
- الوكيل في سؤال واحد على األقل ينادي داتين. صا ً قابالً لالستخراج (ال .)scanned تلميح :وراقك المختارة يجب ن تكون ن ّ المرجع :فقرة .٨.٩

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** إضافة داة  multi-hopللوكيل. المتطلبات project2_agent.py :يعمل.

**المهمّة:** ضف داة ,compare_papers(paper1, paper2 (aspectتأخذ ورقتين وجانبا ً (مثالً «المنهجية») ،تبحث في كل واحدة، وتُأرجع مقارنة. الملفproject2_compare.py :

اختبار النجاح: 
- اختبار« :قارن منهجية الورقتين  Xو .»Y 
- الوكيل يستدعي .compare_papers 
- اإلجابة تحوي قسمين واضحين. تلميح :األداة تنادي  LLMداخليا ً لتقارن .تقبل تأ ّخرا ً لصالح الجودة. المرجع :فقرة .٨.٧

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء  GraphRAGهجين كامل. المتطلبات networkx + LangChain + 5 :وراق. ابن :graph_rag_full.py المهمةِ : .1استخرج عقد وعالقات من كل ورقة (الكاتب ،السنة ،الموضوع، المراجع). ابن  DiGraphمو ّحد. ِ .2 .3نشئ داة ) query_graph(entityتُأرجع جيران .entity

.4ضفها للوكيل في مشروع .٢ .5اختبر بسؤال يحتاج « :Graphمن الكتّاب الذين ذكروا في كثر من ورقة؟». الملف-notes/ch08-ex4 + graph_rag_full.py : .result.md اختبار النجاح: 
- KGيحوي ≥ 30عقدة من  5وراق. 
- السؤال «الكتّاب المشتركون» يُأجاب بالسرد الصحيح. مرتين. 
- الوكيل ينادي  query_graphعلى األقل ّ تلميحّ : مرة. خزن  KGعلى ملف  pickleبعد البناء ،حتى ال تُأعيد كل ّ المرجع :فقرات  ٨.٦ — ٨.٤و .٨.٧

التقييم الذاتي ☐ عرف متى  Knowledge Graphيفوز على .Vector Search نص بـ .LLM ☐ ستخرج عالقات ثالثية من ّ

☐ بني وكيالً بـ  create_openai_tools_agentثالثة دوات على األقل. قرر متى ال ستخدمه. ☐ فهم تكلفة  Agentic RAGو ّ ☐ مشروعي  ٢يعمل ويستجيب ألسئلة بحثية. وهللا الموفّق.

الفصل التاسع — تقييم أنظمة RAG ﴿و ِزنُوا ِب ْال ِق ْس َ اس ْال ُم ْست َ ِق ِيم﴾ — اإلسراء٣٥ : ط ِ َ

٩.١المشكلة« :يبدو رائعاً» نشأت  ،RAGاختبرته على  3سئلة ،جاب جيداً .عرضته على عميل ،عجبه. تسلّمت دفعة ،نشرت النظام .بعد سبوع ،شكوى« :النظام حيانا ً يخترع ،حيانا ً يتجاهل المستندات ،حيانا ً يعطي إجابات سطحية». ما الخلل؟ ما حدث :اعتمدت على «االنطباع الذاتي» RAG .يحتاج تقييما ً عددياً ،تماما ً كما تحتاج مكتبة برمجية اختبارات وحدة. في هذا الفصل ،نتعلّم: 
- المقاييس الثالثة األساسية :األمانة ( ،)faithfulnessصلة اإلجابة ( ،)answer relevanceصلة السياق (.)context relevance

- إطار  :RAGASالمعيار الصناعي لتقييم .RAG 
- بناء مجموعة اختبار ذهبية لمجالك. 
- :LLM-as-judgeمتى يعمل ومتى يُأضلّل. المستمر في اإلنتاج. 
- التقييم ّ

٩.٢المقاييس الثالثة ( Faithfulness ٩.٢.١األمانة) «هل كل ادّعاء في اإلجابة مدعوم بالمصادر ال ُأمستخدمة؟» طريقة القياس :نُأف ّكك اإلجابة إلى ادّعاءات منفصلة ،ولك ّل ادّعاء نسأل  LLMآخر: «هل هذا االدّعاء موجود في السياق؟».

دعاءات المدعومة( ) /إجمالي االّ ) = Faithfulnessاالّ دعاء نتيجة  = 1.0ال اختراع %٤٠ = 0.6 .من اإلجابة مخترع .هذا أه ّم مقياس ،ألنّ الهلوسة هي الفشل القاتل لـ .RAG

( Answer Relevance ٩.٢.٢صلة اإلجابة) «هل اإلجابة تجيب على السؤال؟»

قد تكون مينة (تذكر فقط ما في السياق) لكنها تتحدّث عن موضوع جانبي .القياس: LLMيُأولّد سؤاالً «معكوساً» من اإلجابة ،نقيس تشابهه مع السؤال األصلي. نتيجة  0.85جيدة = 0.5 .اإلجابة على الجانب ،ال على السؤال.

( Context Relevance ٩.٢.٣صلة السياق) «هل المقاطع المسترجعة تتعلّق بالسؤال؟» هذا يقيس جودة االسترجاع ،ال التوليد .نقيس نسبة المقاطع التي «استُأخدمت فعالً» في اإلجابة. نتيجة منخفضة هنا → مشكلة في  chunkingو  embeddingو  ،retrievalال في .LLM

٩.٢.٤مقاييس إضافية 
- :Context Recallهل كل المعلومة المطلوبة موجودة في السياق المسترجع؟ (يحتاج إجابة ذهبية). 
- :Answer Correctnessمقارنة اإلجابة باإلجابة الذهبية. 
- Latencyو  :Costإنتاجياً.

— RAGAS ٩.٣اإلطار المعياري )Retrieval-Augmented Generation Assessment( RAGASمكتبة مفتوحة المصدر تطبّق هذه المقاييس.

٩.٣.١التركيب pip install ragas datasets ٩.٣.٢بنية البيانات RAGASيحتاج لك ّل سؤال: 
- — questionالسؤال. 
- — answerإجابة نظامك. 
- — contextsالمقاطع المسترجعة (قائمة). 
- ( ground_truthاختياري) — اإلجابة الصحيحة.

٩.٣.٣مثال كامل ملفragas_eval.py :

""".Evaluate Project 1 with RAGAS"""

import os from datasets import Dataset from ragas import evaluate ) from ragas.metrics import ,faithfulness, answer_relevancy ,context_precision, context_recall (

angchain_openai import ChatOpenAI, OpenAIEmbeddings from langchain_chroma import Chroma from dotenv import load_dotenv

()load_dotenv setup retrieval .1 # = OpenAIEmbeddings(model="text-embedding-3-small") ,"vs = Chroma(persist_directory="./chroma_lc ,embedding_function=emb ("collection_name="langchain

retriever = vs.as_retriever(search_kwargs=}"k": 5{)

lm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

golden test set .2 # [ = test_questions { ," "ما الفكرة المركزية للكتاب؟:"question" ," ... "الكتاب يدور حول:"ground_truth" ,} { ," "من هو المؤلف؟:"question" ," فالن. "د:"ground_truth" ,} أسئلة لتقييم ذو معنى+30 ... # ]

on each question, collect contexts and answers .3 # , "answer": ][, "contexts": ][, "ground_truth": ][{ :for item in test_questions q = item]"question"[ docs = retriever.invoke(q) contexts = ]d.page_content for d in docs[

:prompt = f"""Answer from the context :Context }chr(10).join(contexts){

Question: }q{ """:Answer ans = llm.invoke(prompt).content results]"question"[.append(q) results]"answer"[.append(ans) results]"contexts"[.append(contexts)

ts]"ground_truth"[.append(item]"ground_truth"[)

ds = Dataset.from_dict(results)

evaluate .4 # )scores = evaluate [=ds, metrics ,faithfulness, answer_relevancy ,context_precision, context_recall ,]

( )print(scores ٩.٣.٤تفسير النتائج { ',faithfulness': 0.87 ',answer_relevancy': 0.91 ',context_precision': 0.78 ',context_recall': 0.83 } 
- faithfulness 0.87 = 13%من االدّعاءات غير مدعومة .يجب إصالح. 
- = answer_relevancy 0.91اإلجابات في صلب السؤال. 
- context_precision 0.78 = 22%من المقاطع المسترجعة غير مفيدة. يحتاج .reranking 
- context_recall 0.83 = 17%من المعلومات المطلوبة لم يصل للسياق .يحتاج  chunkingأفضل أو  kأكبر.

٩.٤بناء مجموعة االختبار الذهبية ه ّم خطوة ،و كثرها ملالً.

٩.٤.١كم سؤاالً؟ 
- 20سؤاالً = حدّ دنى. 
- 50سؤاالً = ص ّحة إحصائية معقولة. 
- = +100موثوقية إنتاجية.

٩.٤.٢مزيج األسئلة .1بسيطة (« :)%50ما تاريخ تأسيس الشركة؟». سطة (« :)%30اشرح الفرق بين منتج  Aو .»B .2متو ّ .3صعبة (« :)%20اقترح ّ خطة تسعير بنا ًء على األسعار المذكورة في الوثائق».

تنوع الفئات ّ ٩.٤.٣ 
- سئلة عامة ،سئلة تفصيلية ،سئلة عدّية ،سئلة تجريدية ،سئلة لها إجابة في ورقة واحدة ،سئلة تحتاج توليفا ً من ورقتين.

٩.٤.٤كيف تكتبها بسرعة؟ اطلب من  LLMتوليدها بنا ًء على عينة من الوثائق:

""" = gen_promptمن النصّ التاليّ ، ولد  5أسئلة قد يطرح أرجع [{{".JSON: ]}}"q": "...", "a": "... النصّ"""}chunk{ : ثم راجع يدويا ً .ال تعتمد على  LLMوحدها لمجموعة االختبار.

LLM-as-judge ٩.٥ استخدام  LLMلتقييم إجابات  .LLMيبدو دائرياً ،لكنه يعمل ّ ألن التقييم سهل من التوليد.

٩.٥.١تنفيذ بسيط ّم اإلجابة على السؤال بناً ء على اإل """ = judge_promptقي ًٌٍَُِّ درجة من  1إلى  ،5حيث: أعط

= 5ممتازة = 4 ،جيدة = 3 ،مقبولة = 2 ،ضعيفة = 1 ،خا السؤال}q{ : اإلجابة المرجعية}ref{ : اإلجابة المقّ دمة}ans{ :

أرجع"""}}"..." :"score": N, "reason"{{ :

):def judge(q, ref, ans e_prompt.format(q=q, ref=ref, ans=ans)).content )return json.loads(res

٩.٥.٢متى يفشل LLM-as-judge؟ 
- لغات مختلفة :لو السؤال عربي واإلجابة المرجعية عربية ،تأكد ن الـ judgeيفهم العربية. 
- التحيّز لإلجابات الطويلة GPT-4 :يميل لتفضيل اإلجابات الطويلة .اطلب صراحة «ال تفضّل اإلجابات الطويلة». 
- التحيّز لنفس النموذج GPT-4 :قد يفضّل إجابات  GPT-4على إجابات .Claudeاستخدم نموذجا ً مختلفا ً للحكم.

Pairwise comparison ٩.٥.٣ كثر استقرارا ً من التقييم بنقاط: """ = pair_promptأيّ إجابة أفضل على السؤال؟ السؤال}q{ : اإلجابة {A: }a

اإلجابة {B: }b أجب A :أو  Bأو """.TIE ثم تحسب نسبة فوز ك ّل إجابة عبر مجموعة االختبار.

٩.٦تشخيص فشل المقاييس إذا انخفضت :faithfulness 
- المو ّجه يسمح باالختراع — ضف صياغة قوى. 
- المقاطع غير كافية — ِزد .k جرب نموذجا ً كبر. 
- النموذج ضعيف — ّ

إذا انخفضت :answer relevance يحول الموضوع — راجع القالب. 
- المو ّجه ّ 
- النموذج يقفز خارج السياق — اخفض .temperature

إذا انخفضت :context precision جرب  recursiveو .semantic 
- التقطيع رديء — ّ

جرب نموذجا ً فضل. 
- الـ  embeddingسيّئ — ّ 
- ال  — rerankضفه.

إذا انخفضت :context recall 
- kصغير — ِزده. 
- التقطيع يفقد المعلومات — راجع الحجم والتداخل. جرب نموذج .multilingual 
- الـ  embeddingال يلتقط نوع السؤال — ّ

المستمر في اإلنتاج ٩.٧التقييم ّ المستمر: في اإلنتاج ،تأتي سئلة جديدة ال تتوقّعها .التقييم ّ .1س ّجل ك ّل استعالم :السؤال ،السياق ،اإلجابة ،الزمن ،التكلفة. .2عيّن نسبة 5% :من االستعالمات تُأعرض على  LLM-as-judgeللحكم تلقائياً. .3انذار :إذا انخفضت  faithfulnessعلى متوسط آخر  100استعالم عن ،0.85رسل تنبيهاً. دوات.Langfuse ،Phoenix )Arize( ،LangSmith : ملفlangsmith_setup.py :

import os "os.environ]"LANGCHAIN_TRACING_V2"[ = "true "..._os.environ]"LANGCHAIN_API_KEY"[ = "lsv2 "os.environ]"LANGCHAIN_PROJECT"[ = "rag-prod ً ُ LangChain  اآلن كل استدعاء# َّع تلقائيا يتتب

١  على مشروعRAGAS  تشغيل: ورشة٩.٨ ً  سؤاالً ذهبيا30  عدّ مجموعة، المتقدّم (الفصل السابع) في مجلد١ ضع مشروع : شغّل،عن وثائقك from ragas import evaluate

t faithfulness, answer_relevancy, context_precision faithfulness, answer_relevancy, context_precision[)

faithfulness, answer_relevancy, context_precision[)

print("v1 (basic):

", scores_v1)

print("v3 (advanced):", scores_v3) : على بياناتنا التجريبية.قارن

answer_relevancy': 0.84, 'context_precision': 0.71{ answer_relevancy': 0.92, 'context_precision': 0.88{ . هذه المقاييس تجعلك تثبت لعميلك ّن تحسيناتك ليست انطباعية. تحسّن15%–10

مخطط معماري لطبقة التقييم٩.٩ Production App │ ▼ ┐──────────────────┌ │

Trace logger │ │ / LangSmith)

│ │ / Phoenix │ │ (Langfuse │ ┘────────┬─────────└ :each query stored │ q, ctx, answer, latency, cost │ ▼ ┐──────────────────┌ │

Sampler 5% │ └─────────┬────────┘ │ ▼ ┌──────────────────┐ │

│ RAGAS evaluator │ )│ (offline batch └─────────┬────────┘ │ ▼ ┌──────────────────┐ │

Dashboard │ │ alerts+ │ └──────────────────┘

</div>

---

[← Ch 7](chapter-07.md) · [Home](README.md) · [Ch 9 →](chapter-09.md)
{% endraw %}
