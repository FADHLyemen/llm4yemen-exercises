# الفصل الثامن · Chapter 8

{% raw %}

**أنماط متقدّمة — الوكلاء المتعدّدون**  
*Advanced Patterns — Multi-Agent*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 8.1 (★) — 30 min
( — Pattern selection For each of five scenarios, decide: single agent, supervisor+workers, peer, or voting? With a two-line justification. 1. PDF summarization. 2. Medical diagnosis (multiple symptoms). 3. Writing a 200-page book. 4. Negotiating a car purchase via WhatsApp.

5. Reviewing a tax invoice. Success criteria: different pattern proposed for at least three scenarios. 

### Exercise 8.2 (★) — 35 min
) — Framework comparison Install LangGraph, CrewAI, AutoGen. Write a "Hello World" multi-agent (two agents only) in each. Record: lines

of code, time to test, framework_comparison.md clarity.

Success File:

criteria:

three real experiments (not just doc reading); a clear recommendation: "I'll use X because ...". 

### Exercise 8.3 (★★) — 90 min
) — Three-agent crew on a Yemeni topic Write a CrewAI crew: researcher + writer + editor producing an 800-word article on "Best Yemeni cities to launch

a startup in 2026."

File:

yemen_startup_crew.py Success criteria: article in correct Arabic; cites 3+ sources; editor changed at least one thing in the first version; total cost < $0.50. 

### Exercise 8.4 (★★★) — 130 min
) — Voting system for math problems Three-vote system on GSM8K-like problems. Each agent solves

independently.

Aggregator takes majority.

Compare a single agent to the voting system on 20 problems.

Files:

voting_math_agent.py + comparison_results.md Success criteria: voting beats single agent by ≥5%; cost and time computed for both; explicit conclusion: "Is the extra cost worth it for case X?".

8.13 Failure Lab — Chapter 8 Lab 8.A Scenario: A 5-agent crew producing a technical article. Result: contradictory mini-articles, each agent writing from a different angle, final version disjointed. Your task: Write 5 likely causes + 5 fixes. What to discover: 1. No shared context — fix: central state object. 2. No style guide — fix: unified prompt. 3. Lack of sequence — fix: process=sequential. 4. No editor as supervisor — fix: add an editor with cut authority. 5. Too many agents — fix: reduce to 3.

8.14 Self-Assessment 
- [ ] I know the three main patterns (supervisor, peer, voting). 
- [ ] I can apply CrewAI or LangGraph at a basic level. 
- [ ] I estimate extra cost before choosing multi-agent. 
- [ ] I understand why multi-agent debugging is 5x harder.

8.15 To the Next Chapter In Chapter 9 we add a dimension our agents lack so far: longterm memory. How to make the research agent remember old conversations, separate episodic from semantic memory, and handle "forget what you know about me."

Chapter 9: Long-Term Memory for Agents ﴿ And remember your Lord when you forget. ﴾ [Al-Kahf: 24]

Forgetting is human nature; memory is human need. The agent we have built so far "forgets" everything between sessions. This chapter cures the forgetting.

9.1 Three Kinds of Agent Memory Borrowed from cognitive psychology:

Working Memory What is in the context window now. Vanishes at session end. Capacity bounded by window (200K tokens in current Claude).

Episodic Memory What happened in prior sessions: conversations, actions, results. Persisted.

Semantic Memory Facts about the user or domain. E.g., "User name is Fadhl, prefers Arabic, uses Python 3.12". Stored as separate facts.

9.2 Why the Context Window Is Insufficient 200K tokens looks like a lot. But: 
- A two-hour coding session can consume 150K tokens. 
- Reloading everything next session costs $5 every time.

- Some info (user preferences) is wasted by hauling each time. Solution: extract and store what is worth keeping; discard the rest.

9.3 Storing Episodic Memory With SQLite import sqlite3, json from datetime import datetime

conn = sqlite3.connect("agent_memory.db"( conn.execute)""" CREATE TABLE IF NOT EXISTS episodes ( id INTEGER PRIMARY KEY AUTOINCREMENT, user_id TEXT NOT NULL, timestamp TEXT NOT NULL, type TEXT NOT NULL, content TEXT NOT NULL,

metadata TEXT ) """)

def log_episode)user_id, type, content, metadata=No conn.execute( "INSERT INTO episodes )user_id, timestamp, "VALUES )?, ?, ?, ?, ?)",

)user_id, datetime.utcnow)(.isoformat)(, ty json.dumps(metadata or }{)( ( conn.commit)(

def recall_recent_episodes(user_id, limit=10(: cursor = conn.execute)

"SELECT timestamp, type, content FROM episo "WHERE user_id = ? ORDER BY id DESC LIMIT ? (user_id, limit) ) return cursor.fetchall)(

Each episode = one row. Storage trivial; retrieval simple (last N(.

With a Vector Database )semantic search) For thousands of episodes, time-based recall is insufficient. You need: "search for every prior conversation about RAG." import chromadb from chromadb.utils import embedding_functions

client = chromadb.PersistentClient)path="./agent_me ef = embedding_functions.OpenAIEmbeddingFunction(ap

collection = client.get_or_create_collection)name="

embed def remember)user_id, content, metadata): collection.add) documents=[content[,

metadatas=[}**metadata, "user_id": user_id{ ids=[f"}user_id{_}datetime.utcnow)(.timesta (

def search_memory(user_id, query, n=5(: return collection.query) query_texts=[query[, n_results=n, where=}"user_id": user_id{ )

9.4 Storing Semantic Memory Three approaches:

Structured Facts conn.execute(""" CREATE TABLE facts ) user_id TEXT, key TEXT, value TEXT,

confidence REAL, source_episode_id INTEGER, updated_at TEXT, PRIMARY KEY (user_id, key) ( """)

facts = [ ("user_42", "name", "Fadhl", 1.0(, ("user_42", "language_preference", "ar", 1.0), ("user_42", "python_version", "3.12", 0.8), [ Fast, SQL-queryable, clear. Requires schema upfront.

Knowledge Graph (Fadhl) ──[works in[──→ (Michigan) │ ├──[studies[──→ (agent engineering) │ └──[prefers[──→ )Python( Use Neo4j or NetworkX. Useful for complex relationships.

Embeddings collection_facts = client.get_or_create_collection) collection_facts.add( documents=["Fadhl prefers writing in Arabic"[,

metadatas=[}"user_id": "user_42", "type": "pref ids=["fact_1"[ ) results = collection_facts.query( query_texts=["language preference"[, n_results=3, where=}"user_id": "user_42"{ )

9.5 The mem0 Library — Off-the-Shelf mem0 (matured 2025) provides a layer over the above: from mem0 import MemoryClient

mem = MemoryClient)api_key="...")

mem.add("I prefer short, direct answers in Arabic", results = mem.search)query="user reply preference", mem0 automatically extracts facts, deduplicates, updates on conflict, and supports semantic search.

9.6 Project 1 )Checkpoint 3( — Research Agent with Memory Update research_agent.py to remember past research:

"""research_agent_v3.py — research agent + memory."

class ResearchAgentWithMemory:

def __init__)self, user_id, memory_db="agent_me self.user_id = user_id self.memory = AgentMemory(memory_db)

async def run)self, question):

# 1. Search memory for similar prior questi prior = self.memory.search_episodes)self.us

# 2. If anything, embed in system prompt context = "" if prior:

context = "Prior research by this user:

for p in prior:

context += f"- }p['question'[{: }p[ # 3. Run normal agent loop with context

answer = await self._normal_agent_loop)ques # 4. Save this session self.memory.add_episode)

user_id=self.user_id, question=question timestamp=datetime.utcnow)(.isoformat)( (

# 5. Extract new facts about user (if any)

new_facts = await self._extract_facts)quest for fact in new_facts:

self.memory.upsert_fact)self.user_id, f return answer 9.7 Trace — The Agent Remembers ]TRACE: New session, agent recognizes returning user[

─────────────────────────────────────────── ]Session 5, User: user_42[ ]User[ "What is the difference between RAG and fine-tuning?" ]Agent[ Loading memory for user_42... Found 4 prior episodes related to RAG. Found 7 facts: name=Fadhl, lang=ar, role=engineer... [System prompt enriched with memory[ ]Turn 1[ Thought: User asked about RAG four times before. Their level is advanced. I'll skip basics and go straight to the difference. Action: final_answer("Given your prior research on RAG, the main difference is...") ]Memory[

Saving episode "compares_rag_vs_finetune", + new value:

fact:

{key: true} ─────────────────────────────────────────── 9.8 Memory Consolidation Over time memory grows to thousands of episodes. Solution: periodic summarization.

def consolidate_old_memories(user_id, older_than_da """Bundle episodes older than 30 days, summariz memory, delete originals."""

old_episodes = db.get_episodes_older_than)user_ if not old_episodes: return summary = llm.summarize_episodes(old_episodes) db.add_semantic_memory(user_id, summary) db.delete_episodes(user_id, older_than_days) When? After 30 days )default); when episode count hits a limit; on explicit user request.

9.9 Privacy and the Right to Forget In 2026, GDPR and Arab privacy laws require: 
- The user has the right to request deletion of everything the agent knows about them. 
- The user has the right to export what the agent knows. 
- Storage must be encrypted at-rest. def forget_user(user_id(: """Delete everything. Must be irreversible.""" db.delete_all_episodes(user_id) db.delete_all_facts(user_id) vector_db.delete_where)}"user_id": user_id{(

audit_log.add)f"User }user_id{ requested forget def export_user_memory(user_id): return } "episodes": db.get_all_episodes(user_id), "facts": db.get_all_facts(user_id),

"metadata": db.get_user_metadata(user_id), { 9.10 Architecture — Memory Layers ┌────────────────────────────────────────┐ │

Working Memory │ │ (Context Window)

│ │ - current conversation │ │ - tool results │ └──────────────┬─────────────────────────┘ ↓ session ends ┌──────────────────────────────────────────┐ │

Episodic Memory │ │ (SQLite + Vector DB)

│ │ - past conversations │ │ - past actions │ └──────────────┬───────────────────────────┘ ↓ over time ┌──────────────────────────────────────────┐ │

Semantic Memory │ │ )Structured + Vector)

│ │ - user preferences │ │ - domain facts │ │ - long-term patterns

│ └──────────────────────────────────────────┘ 9.11 Failure Trace — Toxic Old Memory ]TRACE: outdated memory; agent repeats wrong assumption[

─────────────────────────────────────────── ]User[ "Now use Python 3.12" ]Agent[ OK ]User a month later[ "Write me a script..." ]Agent[ Memory says user uses Python 3.10 (OLD!( Action: writes code with old

syntax ]User[ "I told you I use 3.12!"

─────────────────────────────────────────── Diagnosis: memory was not updated when user changed preferences. Fix:

def add_fact)user_id, key, value(:

db.execute)"DELETE FROM facts WHERE user_id=? A )user_id, key)( db.execute("INSERT INTO facts ...") Better: use mem0 or similar that does this automatically.

9.12 Chapter 9 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

8.12

## تمارين الفصل الثامن
 تمرين  30 — ★( 8.1دقيقة)

**الهدف:** اختيار النمط الصحيح.

**المهمّة:** لك ّل من السيناريوهات الخمسة التاليةَ ،حدّد :وكيل واحد، طرين. ،supervisor+workers، peerأم voting؟ مع ت َبرير َ س َ .1ت َلخيص .PDF ي (عدّة أعراض). .2ت َشخيص طبّ ّ .3كَتابة كتاب من  200صفحة. .4الت َفاوض على شراء سيّارة عبر .WhatsApp ضرائب. .5ت َدقيق فاتورة َ السلوكي للنجاح :ك ّل سيناريو له اقتراح َمختلف على ا ق ّل. المعيار ّ تمرين  35 — ★( 8.2دقيقة)

**الهدف:** مقارنة ا ُطر.

**المهمّة:** ثَبّت  .LangGraph، CrewAI، AutoGenاكتب "Hello س ِ ّجل :عدد ا سطر، "Worldمتعدّد وكالء (وكيالن فقط) في ك ّل منهاَ . الزمن للت َجريبَ ،مدى الوضوح. الملفframework_comparison.md : السلوكي للنجاح - :ثَالث ت َجارب فعليّة (ال قراءة ت َوثيق فقط)- . المعيار ّ ت َوصية واضحة" :أَستخدم ّ Xن ."... تمرين  90 — ★★( 8.3دقيقة) ي. ي على َموضوع يمن ّ

**الهدف:** بناء  crewثالث ّ

**المهمّة:** اكتب  crewفي  :CrewAIباحث  +كاتب ُ +مدقّق ،يُنتج مقاالً 800كلمة عن "أَفضل ال ُمدن اليمنيّة لت َطوير شركة ناش ة في ."2026 الملفyemen_startup_crew.py : السلوكي للنجاح - :ال َمقال َمكتوب بعربيّة سليمة - .يَستشهد بـ 3 المعيار ّ مصادر على ا ق ّل - .ال ُمدقّق َ غيّر شي ا ً واحدا ً على ا ق ّل في النسخة ا ولى - .الت َكلفة ا جماليّة < .$0.50

تمرين  130 — ★★★( 8.4دقيقة)

**الهدف:** نظام ت َصويت لمسائل رياضيّة. ي الت َصويت لمسائل ( GSM8Kأو ما يُشبهها).

**المهمّة:** اكتب نَظاما ً ثالث ّ ّ مستقالًَ .مج َّمع يَ خذ  .majority voteقارن دقّة وكيل واحد ك ّل وكيل يح ّل مع نظام الت َصويت على  20مس لة. الملف+ voting_math_agent.py : comparison_results.md تفوق على وكيل واحد بـ %5 المعيار السلوكي للنجاح - :نظام الت َصويت يَ ّ ّ صريح: +على ا ق ّل - .حساب الت َكلفة وزَ من االستجابة لك ٍّل - .استنتاج َ ّ َستحق في حالة كذا؟". "هل الت َكلفة ا ضافيّة ت

8.13مختبر الفشل — الفصل الثامن مختبر الفشل A.8 ي .النَتيجة: السيناريو Crew :من خَمسة وكالء ي ِ ُولّد َمقاالً عن َموضوع ت َقن ّ َمقاالت ُمت َناقضة بين الوكالء ،ك ّل وكيل يَكتب من زاوية مختلفة ،النسخة النهائيّة ُمف َّككة. مه ّمتك :اكتب  5أَسباب ُمحت َملة  5 +إصالحات. ما يجب أن تكتشفه .1 :غياب  — shared contextح ّلstate object : عدم ي .2 .غياب  — style guideح ّلَ prompt :مو َّحدَ .3 . َمركَز ّ الت َسلسل — ح ّل .process=sequential. 4 :غياب  editorكـ صالحيّة قَطع .5 .كثرة الوكالء — supervisorح ّل :إضافة  editorمع َ — ح ّل :ت َقليل إلى .3

8.14تقييم ذاتي 
- [ ] عرف األنماط الثالثة الرئيسيّة (.)supervisor، peer، voting ي. 
- [ ] َستطيع ت َطبيق  CrewAIو  LangGraphساس ّ 
- [ ] ُأقدِّّر الت َكلفة اإلضافيّة قبل اختيار .multi-agent 
- [ ] َفهم لماذا  debugging multi-agentصعب .5x

8.15إلى الفصل القادم في الفصل التاسع نُأضيف بُأعدا ً يفتقده وكالؤنا حتى اآلن :الذاكرة الطويلة المدى. كيف نَجعل وكيل البحث يَتذ ّكر محادثات قديمة ،كيف نَفصل الذاكرة الحدثيّة عن الدالليّة ،وكيف نَتعامل مع َ طلب "احذف ما ت َعرفه عنّي".

الفصل التاسع :الذاكرة طويلة المدى للوكالء ﴿ َوا ْذ ُكر َّربَّكَ ِإذَا نَسِيتَ ﴾ [الكهف]24 :

النِّسيان من طبيعة اإلنسان ،والذاكرة من حاجاته .الوكيل الذي بَنَيناه حتى اآلن "يَنسى" ك ّل شيء بين الجلسات .هذا الفصل يُأعالج النِّسيان.

9.1ثَالثة أنواع من ذاكرة الوكيل ي: استعرنا الت َصنيف من علم النَفس المعرف ّ

( Working Memoryالذاكرة العاملة) ما هو في نافذة السياق اآلن .ت َختفي بانتهاء الجلسة .قُأدراتها محدودة بحجم النافذة ي). ( 200Kتوكن في  Claudeالحال ّ

( Episodic Memoryالذاكرة الحدثيّة) ما حدث في جلسات سابقة :محادثات ،فعال نُأ ِّفّذت ،نَتائجها .ت ُأ َّ خزن بشكل دائم.

( Semantic Memoryالذاكرة الدالليّة) حقائق عن المستخدم و المجال .مثال" :اسم المستخدم فضل ،يَفضّل العربيّة، يَستخدم  ."Python 3.12ت ُأ َّ خزن كحقائق منفصلة.

9.2لماذا ال تَكفي نافذة السياق؟ 200Kتوكن ت َبدو كثيرة .ولكن: 
- جلسة كَتابة كود من ساعت َين يُأمكن ن ت َستهلك  150Kتوكن. مرة. 
- بعدها ،إعادة ت َحميل ك ّل شيء في الجلسة التالية ي ِّ ُأكلّف  $5في ك ّل ّ مرة. 
- بعض المعلومات (ت َفضيالت المستخدم) ال قيمة من حملها ك ّل ّ ّ ستحق الت َذ ّكر ،تَجاهل البقيّة. الح ّل :استخراج وتَخزين ما يَ

LL, تَخزين الذاكرة الحدثيّة9.3 SQLite بـ import sqlite3 import json from datetime import datetime

conn = sqlite3.connect)"agent_memory.db"( """(conn.execute ( CREATE TABLE IF NOT EXISTS episodes ,id INTEGER PRIMARY KEY AUTOINCREMENT ,user_id TEXT NOT NULL ,timestamp TEXT NOT NULL -- conversation | action | observation ,content TEXT NOT NULL metadata TEXT

-- JSON ) )"""

tr, type: str, content: str, metadata: dict = None(

(conn.execute er_id, timestamp, type, content, metadata(" ,")? ,? ,? ,? ,?( VALUES"

tetime.utcnow)(.isoformat)(, type, content( )json.dumps)metadata or }{( ) )(conn.commit

call_recent_episodes)user_id: str, limit: int = 10( (cursor = conn.execute

ECT timestamp, type, content FROM episodes"

? WHERE user_id = ? ORDER BY id DESC LIMIT" )user_id, limit( ) )(return cursor.fetchall .)N  االستعادة بسيطة (آخر.ي َ episode  ك ّل:شرح ّ  الت َخزين عاد.سطر

)الداللي (للبحثVector Database بـ ّ "ابحث: ت َحتاج. االستعادة الزَ منيّة ال ت َكفي،episodes عندما يَكون لديك آالف الـ ."RAG عن ك ّل محادثة سابقة عن

import chromadb from chromadb.utils import embedding_functions

madb.PersistentClient)path="./agent_memory_chroma"(

ng_functions.OpenAIEmbeddingFunction)api_key="..."(

(collection = client.get_or_create_collection ,"name="episodes embedding_function=ef )

emember)user_id: str, content: str, metadata: dict( (collection.add ,documents=[content[

etadatas=[}**metadata, "user_id": user_id{[ }user_id{_}datetime.utcnow)(.timestamp)({"[ )

search_memory)user_id: str, query: str, n: int = 5( (return collection.query ,query_texts=[query[

,n_results=n where=}"user_id": user_id{ )

تَخزين الذاكرة الدالليّة9.4 :ثَالث طرق )Structured( كحقائق منفصلة """(conn.execute ( CREATE TABLE facts ,user_id TEXT ,key TEXT ,value TEXT ,confidence REAL ,source_episode_id INTEGER ,updated_at TEXT PRIMARY KEY )user_id, key( ) )"""

#مثال [ = facts ("" ,"user_42", "nameفضل",)1.0 , (",)user_42", "language_preference", "ar", 1.0 (",)user_42", "python_version", "3.12", 0.8

("nterests", json.dumps)["RAG", "agents"[(, 0.9 [ سريع ،قابل لالستعالم بـ َ ،SQLمفهوم. ميزةَ : عَيب :يَتطلّب ُ schemaأمسبَق.

بياني ()Knowledge Graph كرسم ّ (فضل) ──[َ يعمل في[──→ (الميتشيغان) │ ├──[َ يدرس[──→ (هندسة الوكالء) │ └──[َ ّل[──→ ()Python يفض استخدم  Neo4jو  .NetworkXمفيد عند العَالقات المعقّدة.

embeddings كـ on_facts = client.get_or_create_collection)"facts"( َ # تخزين (collection_facts.add =["فضل ُأdocuments ,["ّة َتابة باللغة العربي ّل الك ي فض

=[}"user_id": "user_42", "type": "preference"{[ ids=["fact_1"[ )

ّ استرجاع داللي# (results = collection_facts.query َ"[=query_texts ,["تفضيالت اللغة ,n_results=3 where=}"user_id": "user_42"{ )

— الح ّل الجاهزmem0  مكتبة9.5 :ً جاهز فوق ما بَنَيناه يَدويّاlayer ) تُأقدِّّم2025  (التي نَضجت فيmem0

from mem0 import MemoryClient ("mem = MemoryClient)api_key="... َ # تخزين (mem.add ّة", َصيرة والمباشرة بالعربي ّل الردود الق ُأفض "أ "user_id="user_42 )

#استرجاع (results = mem.search "=queryكيف ُأ ّل المستخدم الردود؟", ي فض "user_id="user_42 ) mem0ت َقوم تلقائيّا ً بـ: 
- استخراج الحقائق من المحادثات. 
- إزالة الت َكرار. 
- الت َحديث عند الت َناقض. ي. 
- البحث الدالل ّ

) — وكيلCheckpoint 3( األول ّ  المشروع9.6 بحث بذاكرة : ليَتذ ّكر األبحاث السابقةresearch_agent.py سنُأحدِّّث """. ذاكرة+  — وكيل بحثresearch_agent_v3.py"""

:class ResearchAgentWithMemory er_id: str, memory_db: str = "agent_memory.db"( self.user_id = user_id self.memory = AgentMemory)memory_db(

:async def run)self, question: str( َ  ابحث في الذاكرة عن أسئلة.1 # مشابهة (prior = self.memory.search_episodes ,user_id=self.user_id ,query=question n=3 )

system prompt َدرجه في أ،ً ُأ شيئا َجدت إذا و.2 # "" = context :if prior

n\:َبحاث سابقة لهذا المستخدم = "أcontext :for p in prior estion'[{: }p['answer'[[:200[{...\n ّل الوكيل العاديّ مع السياق شغ.3 # self._normal_agent_loop)question, context(

احفظ هذه الجلسة.4 # (self.memory.add_episode ,user_id=self.user_id ,question=question ,answer=answer

)(timestamp=datetime.utcnow)(.isoformat )

ُأجد َديدة عن المستخدم (إن و استخرج حقائق ج.5 # await self._extract_facts)question, answer( :for fact in new_facts

(["lf.user_id, fact["key"[, fact["value return answer (:async def _extract_facts)self, q, a #استدعاء صغير لـ  Haikuالستخراج الحقائق

َفاعل ،استخرج حقائق ع """prompt = fمن هذا الت (َ تفضيالت ،اهتماماتَ ، َمل) كـ .JSON list مجال ع

السؤال}q{ : الجواب}a{ : َعد  JSONفقط""". أ ... # [[ return َ # مبسَّط

9.7سج ّل تنفيذ — الوكيل يَتَذكّر تعرف على الياقة] [ :TRACEجلسة َجديدة ،الوكيل يَ ّ

─────────────────────────────────────────── -fine وRAG ] [المستخدم] "ما الفرق بينSession 5, User: user_42[ "؟tuning Loading memory for user_42... Found 4 prior episodes ]Agent[ ,lang=ar ,=فضلrelated to RAG. Found 7 facts: name ...role=engineer [System prompt enriched with memory[ َمستوى.ًمرات سابقا ّ  َربعRAG سأَل عن َ  المستخدم:Thought ]Turn 1[ :Action . سأقفز إلى الفرق مباشرة ً بدون شرح ساسيّات.َمعرفته مت َقدّم )"...ي هو ّ  الفرق الرئيس،RAG ("بالنَظر إلى بحاثك السابقة عنfinal_answer :Saving episode + 1 new fact: {key ]Memory[ {compares_rag_vs_finetune", value: true"

─────────────────────────────────────────── Memory(  تَلخيص الذاكرة9.8 )Consolidation .َوري ّ  تَلخيص د: الح ّل.episodes  الذاكرة ت َنمو آلالف الـ،بعد فترة

d_memories)user_id: str, older_than_days: int = 30( """ ،ً يوما30  األقدم منepisodes ّ الـ ِّجمع كل ا . احذف األصل،ّة لخّصها في ذاكرة داللي """

t_episodes_older_than)user_id, older_than_days( :if not old_episodes return

summary = llm.summarize_episodes)old_episodes( db.add_semantic_memory)user_id, summary( db.delete_episodes)user_id, older_than_days( متى تُل ّخص؟ .)ي ّ  يوما ً (افتراض30 
- بعد .ّ لحدepisodes 
- عندما يَصل عدد الـ .صريح من المستخدم َ 
- بطلب

وحق النِسيان الخصوصيّة9.9 ّ : وقوانين وروبّيّة وعربيّة ت َتطلّبGDPR ،2026 في َ حق له ّ َ
- المستخدم ي .طلب حذف ك ّل ما يَعرفه الوكيل عنه ّ َ
- المستخدم ي .حق له تَصدير ما يَعرفه الوكيل .at-rest ً 
- الت َخزين يَجب ن يكون ُمشفَّرا :def forget_user)user_id: str(

َ يجب أن َ .ّ ذكرى للمستخدم eversible يكون """احذف كل db.delete_all_episodes)user_id( db.delete_all_facts)user_id( vector_db.delete_where)}"user_id": user_id{(

)f"User }user_id{ requested forget at }now)({"(

:def export_user_memory)user_id: str( -> dict َ""" َ ّ ما """.يعرفه الوكيل عن المستخدم تصدير كل { return ,episodes": db.get_all_episodes)user_id(" ,facts": db.get_all_facts)user_id("

,metadata": db.get_user_metadata)user_id(" } ّ  َمخ9.10 معماري — طبقات الذاكرة طط ّ ┐────────────────────────────────────────┌ │

Working Memory │ │ )Context Window(

│ │ current conversation - │ │ tool results - │ ┘─────────────────────────┬──────────────└ ↓ ينتهي بالجلسة ┐──────────────────────────────────────────┌ │

Episodic Memory │ │ )SQLite + Vector DB(

│ │ past conversations - │ │ past actions - │ ┘───────────────────────────┬──────────────└ ↓ بعد فترة ┐──────────────────────────────────────────┌ │

Semantic Memory │ │ )Structured + Vector(

│ │ user preferences - │ │ domain facts - │ │ long-term patterns -

│ ┘──────────────────────────────────────────└ سج ّل فَشل — ذاكرة قَديمة سا ّمة9.11 ]ُأكرر خطأ ّ  الوكيل ي، ذاكرة لم تَت َحدّث:TRACE[

─────────────────────────────────────────── Python 3.12" ]Agent[ OK  استخدم،[المستخدم] "اآلن Memory says user ]Agent[ "...[المستخدم بعد شهر] "اكتب لي سكربت uses Python 3.10 )OLD!( Action: writes code with old syntax "!3.12  َخبرتُأك َستخدم،[المستخدم] "ال

─────────────────────────────────────────── : الح ّل. الذاكرة لم تَت َحدّث عند ت َغيير المستخدم لت َفضيالته:التَشخيص :def add_fact)user_id, key, value( key َديمة بنفس ِّل الحقائق الق َز أ#

cute)"DELETE FROM facts WHERE user_id=? AND key ())user_id, key َديدة ِّف الج َض #أ ("db.execute)"INSERT INTO facts ... و َفضل :استخدم  mem0و ما يُأشبهها التي ت َعمل هذا تلقائيّاً.

</div>

---

[← Ch 7](chapter-07.md) · [Home](README.md) · [Ch 9 →](chapter-09.md)
{% endraw %}
