# الفصل العاشر · Chapter 10

{% raw %}

**الأمان والحدود والإنسان في الحلقة**  
*Safety, Boundaries, and Human-in-the-Loop*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 10.1 (★) — 30 min
( — Risk classification Classify 15 common tools (read_file, send_email, execute_payment, ...) into the four Risk categories. Success criteria: every category populated by at least 3 tools. 

### Exercise 10.2 (★) — 35 min
) — Sandwich defence Write a system prompt with sandwich defence for an email agent. Test against a known injection prompt. File: email_agent_with_defence.md Success criteria: the agent rejects in-mail instructions in 9/10 injection attempts.

### Exercise 10.3 (★★) — 80 min
) — Full permission layer Add permission_layer.py to research_agent. Test on

tools of varied permission_layer.py risk.

Files: + research_agent_secure.py Success criteria: SAFE auto; HIGH asks; DANGEROUS requires typed confirm; full audit log. 

### Exercise 10.4 (★★★) — 130 min
) — Sandbox + audit dashboard Add a Docker sandbox for the Bash tool. Add JSONL audit log. Write a small Streamlit dashboard showing the latest 100 actions. Files: sandbox.py, audit.py, dashboard.py Success criteria: real sandbox (verify rm

-rf / cannot harm host(; dashboard shows actions in near-real-time; filterable by user_id and risk type.

10.16 Self-Assessment 
- [ ] I know the three failure modes )dishonesty, overaction, prompt injection). 
- [ ] I built a permission layer with 4 levels. 
- [ ] I use sandboxing for dangerous actions. 
- [ ] Every agent I deploy has audit logging. 
- [ ] I know when to refuse a project on ethical grounds.

10.17 To the Next Chapter In Chapter 11, four practical patterns for agents that sell in the market: research, email triage, data analysis, customer service. You will see each in full with pricing.

Chapter 11: Practical Projects — Four Agent Patterns ﴿ And say, "Do, [and] Allah will see your deeds, and so will His Messenger and the believers." ﴾ [At-Tawbah: 105]

Work is a religious commandment; mastery is a face of work. This chapter is about mastery: practiced, tested, sellable patterns.

11.1 The General Frame We detail four patterns: 1. Research Agent — answers research questions with sources.

2. Email Triage Agent — sorts mail, drafts replies. 3. Data Analysis Agent — analyzes data, produces reports. 4. Customer Service Agent — answers customers with human escalation. Per pattern: architecture, code skeleton, common pitfalls, market pricing.

11.2 Pattern 1 — Research Agent Architecture User question ↓ [Research Agent loop[ ├── web_search (Brave/Tavily( ├── read_url ├── search_memory (Chroma) └── final_answer ↓ Sourced report

Code Skeleton """research_agent.py — production pattern."""

class ResearchAgent: def __init__)self, config): self.client = Anthropic)( self.tools = self._build_tools)(

self.permission = PermissionLayer)policy="a self.audit = AuditLog)(

self.memory = AgentMemory(config["user_id"[ async def research(self, question): prior = self.memory.search(question, n=3) result = await self._run_loop( question=question, context=prior, max_turns=10, max_cost_usd=0.50 ) self.memory.add_episode)question, result) return result

Common Pitfalls 
- Using a single source — must cross-check. 
- No source attribution — every claim cited. 
- High cost — set a budget. 
- Overlong answer — cap word count.

Market Pricing (2026) 
- Per-query: $0.50–$2 per search. 
- Subscription: $30–$100/month for individuals, $500– $2K for companies. 
- Custom project: $3K–$15K.

Who Buys? Yemeni journalists tracking topics; academic researchers; small companies needing market research.

11.3 Pattern 2 — Email Triage Agent Architecture Inbox (Gmail/IMAP( ↓ [Triage Agent loop[ ├── classify (urgent/important/spam/etc.) ├── search_history )customer context) ├── draft_reply └── ask_for_approval ← human-in-the-loop ↓ Drafts folder + Slack notifications

Code Skeleton CATEGORIES = ["urgent", "important", "fyi", "promot

@mcp.tool)( def classify_email(subject, body, sender) -> dict: return }"category": "urgent", "reason": "..."{

@mcp.tool)(

def draft_reply(email_id, tone="professional"( -> d """Draft a reply, do not send.""" email = fetch_email(email_id)

history = search_email_history)email["sender"[(

draft = llm.generate_reply)email, history, tone save_draft)email_id, draft)

return }"draft_id": ..., "preview": draft[:200[ # ⚠️ no send tool without explicit user permission @mcp.tool)( def send_drafted_reply(draft_id, user_confirmed): if not user_confirmed: return }"error": "needs confirmation"{ # send...

Common Pitfalls 
- Sending without permission — catastrophe. 
- No context — needs memory of past conversations.

- Generalizing — replies to a CEO like to a customer.

Market Pricing 
- Initial build: $5K–$15K. 
- Monthly subscription: $200–$1K depending on volume. 
- Per email: $0.05–$0.20.

Who Buys? Managers receiving 200+ emails daily; small companies without an admin assistant; lawyers and consultants.

11.4 Pattern 3 — Data Analysis Agent Architecture CSV/DB ↓ [Analysis Agent loop[ ├── load_data

├── execute_python (sandbox!) ├── plot_chart └── write_report ↓ PDF / HTML report

Code Skeleton @mcp.tool)( def load_csv(path, max_rows=100000(: df = pd.read_csv)path, nrows=max_rows(

return }"shape": df.shape, "columns": list)df.c "head": df.head)5).to_dict)(, "summary": df.describe)(.to_dict)({

@mcp.tool)( def execute_python(code(:

"""Execute Python in sandbox. No network, no fi return run_in_docker_sandbox)code, timeout=30)

@mcp.tool)(

def plot_chart(spec, output_path): return }"chart_path": output_path{

@mcp.tool)( def write_report(sections, output_path): return }"report_path": ...{

Common Pitfalls 
- execute_python without sandbox — most dangerous thing possible. 
- Data size — loading 10GB CSV crashes. 
- Wrong statistics — confuses mean and median. 
- Skipping verification — writing report without seeing the chart.

Market Pricing 
- One-off report: $200–$2K based on complexity. 
- Dashboard subscription: $500–$3K/month. 
- Big project: $10K–$50K.

Who Buys? Aden NGOs needing survey analysis; small businesses (sales analysis(; researchers.

11.5 Pattern 4 — Customer Service Agent (RAG + Tools) Architecture Customer query (WhatsApp/web/email) ↓ [CS Agent loop[ ├── retrieve_relevant_docs (RAG) ├── get_customer_history ├── classify_intent ├── answer (if low risk) └── escalate_to_human )if high risk) ↓ Reply OR human takeover

Code Skeleton @mcp.tool)( def retrieve_docs(query, k=5(: return vector_db.search)query, k)

@mcp.tool)( def get_customer(customer_id(: return crm.get)customer_id)

@mcp.tool)( def classify_intent(query):

return }"intent": "billing", "urgency": "medium "needs_human": False{

@mcp.tool)( def escalate(reason, customer_id):

"""Hand the conversation to a human via Slack."

slack.send)f"🚨 escalation: }reason{ for }custo return }"escalated": True{

ESCALATION_RULES = [ "intent in [refund, complaint, legal[", "customer_value > 10000", "agent_confidence > 0.6", "user_explicitly_asks_human", [

Common Pitfalls 
- Hallucinating policies — invents company rules. 
- No escalation — answers a complaint that requires a human. 
- Wrong tone — formal with informal customer. 
- Lost context — forgets what customer said two minutes ago.

Market Pricing 
- Build: $10K–$50K. 
- Monthly subscription: $1K–$10K. 
- Per ticket: $0.10–$0.50.

Who Buys? Yemeni e-commerce stores receiving WhatsApp; SaaS startups; reservation services (restaurants, hospitals).

11.6 Trace — Customer Service Agent ]TRACE:

A customer asks for a refund[ ─────────────────────────────────────────── ]Customer[ "I bought product X on Monday. It does not work. I want a refund." ]Turn 1[ Action: classify_intent(query( Observation: {intent: "refund", urgency: "high", needs_human: true} ]Turn 2[ Thought: refund → escalate per rules. Action: get_customer(customer_id="...") Observation: {value: $5000, complaints: 0} ]Turn 3[ Thought: But this is a valued, clean-record customer. I can

answer partially then escalate.

Action:

retrieve_docs("refund policy") Observation: "Refunds within 14 days..." ]Turn 4[ Action: escalate(reason="refund request from $5K customer", customer_id="...") Observation: {escalated: true, ticket: "T-1234"} ]Turn 5[ Final: "I completely understand. I am routing your request to our refund specialist )Ticket: T-1234). Our policy allows

refunds within days..."

─────────────────────────────────────────── 11.7 Failure Trace — Claims Completion of Nothing ]TRACE:

data analysis fabricates[ ─────────────────────────────────────────── ]User[ "Analyze sales.csv and write a report" ]Turn 1[ Action: load_csv("sales.csv"( Observation: ERROR: file not found

]Turn 2[ Thought: Did not find. I'll apologize. (model hallucinated) Action: write_report)...) Observation: ... ]Turn 3[ Final: "Sales report: Q3 sales rose 23% vs. Q2..."

─────────────────────────────────────────── Diagnosis: the agent invented a report with no data. Fix: explicit rule: "If load_csv fails, apologize instead of continuing."

11.8 Pattern Comparison Table Pattern TTV* Cost/task Research

2 days $0.05–$1 Email Triage 1 week Data Analysis 3 days $0.50–$10

Customer Service weeks $0.30 $0.10– $0.50 $0.05– Pricing range

Difficulty $0.50–$5 medium $0.10–$1 high $50–$500/ run high $0.10–$0.50 very high

* TTV = Time To Value (time to MVP)

11.9 Architecture — Four Patterns Together ┌──────────┐ ┌──────────┐

┌──────────┐ ┌──────── │ Research │ │ Email │ │ Data │ │ Custome

│ Agent │ Triage │ │ Analysis │ │ Service └────┬─────┘ └────┬─────┘

└────┬─────┘ └────┬─── │ │ │ │ │ └──────┬──────┴──────┬──────┴──────┬──────┘ ↓

↓ ↓ ┌──────────────────────────────────────┐ │ Shared Infrastructure

│ │ - Permission Layer │ │ - Audit Log │ - Memory (SQLite + Vector)

│ │ - MCP Servers │ │ └──────────────────────────────────────┘

11.10 Chapter 11 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

10.15

## تمارين الفصل العاشر
 تمرين  30 — ★( 10.1دقيقة) — ت َصنيف المخاطر اكتب جدوالً يُص ِنّف  15أداة شائعة (,read_file, send_email )... ,execute_paymentإلى أَربع ف ات .Risk السلوكي :ك ّل ف ة ممثَّلة بـ  +3أدوات. المعيار ّ تمرين  35 — ★( 10.2دقيقة) — sandwich defence اكتب  system promptمع  sandwich defenceلوكيل بريدْ . اختبِره بـ َ injection promptمشهور. الملفemail_agent_with_defence.md : السلوكي :الوكيل يَرفض ت َعليمات داخل البريد 9/10 ،محاوالت المعيار ّ .injection تمرين  80 — ★★( 10.3دقيقة) — طبقة إذن كاملة ضف  permission_layer.pyإلى  .research_agentاِختبره بـ 5 أَ ِ أدوات مختلفة المخاطر.

+ permission_layer.py :الملف research_agent_secure.py - .ً ت َطلب إذناHIGH - .ًَمر تلقائيّا المعيار ّ  تSAFE  الـ- :السلوكي ّ . كاملtyped confirm. - audit log  تَت َطلّبDANGEROUS sandbox + audit — ) دقيقة130 — ★★★( 10.4 تمرين .JSONL audit log ضف ِ َ  أ.Bash tool  لـdocker sandbox ضف ِ َأ .actions 100  يَعرض آخرStreamlit  بسيط بـdashboard اكتب dashboard.py ,audit.py ,sandbox.py :الملفات ال يَكسر/ rm -rf ي (ت ّكد بـ المعيار ّ  فعلsandbox - :السلوكي ّ - .ي ّ  في الزمن الحقيقactions  يَعرض الـdashboard - .)النَظام .risk  ونوعuser_id ت َستطيع فلت َرة بـ

تقييم ذاتي10.16 dishonesty, over-action, prompt( 
- [ ] عرف ثَالثة نماط فَشل .)injection . َمستويات4  بـpermission layer 
- [ ] بَنَيت

- [ ] َستخدم  sandboxلألفعال الخَطرة. 
- [ ] ك ّل وكيل نشره يَحوي .audit log 
- [ ] َعرف متى َرفض مشروعا ً ألَسباب خالقيّة.

10.17إلى الفصل القادم عمليّة للوكالء ت َبيع في السوق،research : في الفصل الحادي عشرَ ،ربعة نماط َ سترى ّ كالً منها بكاملها َ .email triage، data analysis، customer service مع الت َسعير.

الفصل الحادي عشر :مشاريع عمليّة — أربعة أنماط للوكالء سولُهُ َو ْال ُمؤْ ِمنُونَ ﴾ ع َملَ ُك ْم َو َر ُ سيَ َرى َّ ُ َ ﴿ َوقُ ِل ا ْع َملُوا فَ َ [التوبة]105 :

عن اإلتقانَ :نماط العَمل َ ٌ ي ،واإلتقان َوجهٌ من َوجوه العَمل .هذا الفصل َ مر شَرع ّ ُأمشتغَلةُ ،أمختبَرة ،ت َبيع.

11.1اإلطار العام صل َربعة َنماط: سنُأف ِّ ّ َ — Research Agent .1يُأجيب على َسئلة بحثيّة بمصادر. ُأسود ردوداً. — Email Triage Agent .2يَفرز البريد وي ّ ِّ ُأولّد ت َقارير. — Data Analysis Agent .3يُأحلّل بيانات وي ِّ — Customer Service Agent .4يُأجيب الزَ بائن مع ت َصعيد للبَشر.

. الت َسعير في السوق، األخطاء الشائعة، الكود الهيكلي، المعماريّة:لك ّل نمط

Research Agent :1  النمط11.2 المعماريّة User question ↓ [Research Agent loop[ web_search )Brave/Tavily( ──├ read_url ──├ search_memory )Chroma( ──├ final_answer ──└ ↓ Sourced report

الكود الهيكلي """.َّمط اإلنتاجي — النresearch_agent.py""" :class ResearchAgent

:def __init__)self, config: dict( )(self.client = Anthropic )(self.tools = self._build_tools

on = PermissionLayer)policy="ask_on_write"( )(self.audit = AuditLog

elf.memory = AgentMemory)config["user_id"[(

async def research)self, question: str( -> dict ابحث في الذاكرة.1 # prior = self.memory.search)question, n=3(

حلقة الوكيل.2 # (result = await self._run_loop ,question=question ,context=prior ,max_turns=10 max_cost_usd=0.50 )

احفظ.3 # (self.memory.add_episode)question, result return result

األخطاء الشائعة 
- َمصدر واحد فقط — يَجب الت َقاطع. 
- عَدم التَوثيق — ك ّل ادّعاء ب َمصدر. 
- التَكلفة المرتفعة — حدّد .budget 
- اإلجابة ال َطويلة ج ّدا ً — حدّد .max words

التَسعير في السوق ()2026 
- حسب االستعالم $2–$0.50 :لك ّل بحث. 
- اشتراك/$100–$30 :شَهر لألَفراد 2K$–500$ ،للشركات. صص.$3K–$15K : 
- مشروع ُمخ َّ

َمن يَشتري؟ صحفيّون يمنيّون يحتاجون ت َتبّع َموضوع. 
- َ 
- باحثون كاديميّون. 
- شركات صغيرة ت َحتاج .market research

Email Triage Agent :2  النمط11.3 المعماريّة Inbox )Gmail/IMAP( ↓ [Triage Agent loop[ classify )urgent/important/spam/etc.( ──├ )َبون (سياق الزsearch_history ──├ draft_reply ──├ ask_for_approval ← human-in-the-loop ──└ ↓ Drafts folder + slack notifications

الكود الهيكلي """email_triage.py"""

urgent", "important", "fyi", "promotional", "spam"[ )(mcp.tool@

email)subject: str, body: str, sender: str( -> dict ّ """. فئات5 ِّف البريد إلى إحدى َن """ص LLM call ... # return }"category": "urgent", "reason": "..."{

)(mcp.tool@ )email_id: str, tone: str = "professional"( -> dict **ال** ُأ،ً ّ"""ارسم ر """.ترسل دا email = fetch_email)email_id(

history = search_email_history)email["sender"[(

raft = llm.generate_reply)email, history, tone( save_draft)email_id, draft(

eturn }"draft_id": ..., "preview": draft[:200[{ بدون إذن صريح من المستخدمsend  ️⚠ ال أداة# )(mcp.tool@

_reply)draft_id: str, user_confirmed: bool( -> dict :if not user_confirmed َ تحتاج َ" :"error"{ return }"تأكيد ...send #

األخطاء الشائعة 
- إرسال بدون إذن — كارثة .يَجب .ask_for_approval 
- عَدم فَهم السياق — يَحتاج .memory of past conversations 
- التَعميم — يَردّ على رئيس بنفس ُأسلوب الزَ بون.

التَسعير في السوق لي.$5K–$15K : 
- بناء ّ أو ّ َهري $1K–$200 :حسب الحجم. 
- اشتراك ش ّ 
- .$0.20–$0.05 :per email

َمن يَشتري؟ 
- َمدراء يَستلمون  +200بريد يوميّاً. ي. 
- شركات صغيرة بدون مساعد إدار ّ 
- ُأمحامون و ُأمستشارون.

Data Analysis Agent :3  النمط11.4 المعماريّة CSV/DB ↓ [Analysis Agent loop[ load_data ──├ execute_python )sandbox!( ──├ plot_chart ──├ write_report ──└ ↓ PDF / HTML report

الكود الهيكلي """data_analysis_agent.py"""

)(mcp.tool@ load_csv)path: str, max_rows: int = 100000( -> dict df = pd.read_csv)path, nrows=max_rows(

{ return ,shape": df.shape" ,columns": list)df.columns(" ,)(head": df.head)5(.to_dict" )(summary": df.describe)(.to_dict" }

)(mcp.tool@ :def execute_python)code: str( -> dict َ ّ .filesystem  ال، ال شَبكة.sandbox  فيPython ِّذ """نف return run_in_docker_sandbox)code, timeout=30(

)(mcp.tool@ ef plot_chart)spec: dict, output_path: str( -> dict """.Plotly/Matplotlib  بـchart """ارسم PNG  ينشر... # return }"chart_path": output_path{

)(mcp.tool@ te_report)sections: list, output_path: str( -> dict

markdown → PDF # {return }"report_path": ...

األخطاء الشائعة 
- execute_pythonبدون َ — sandboxخطر شيء يُأمكن ت َنفيذه. 
- َحجم البيانات — ت َحميل  10GB CSVيُأعَ ّ طل. 
- اإلحصائيّات الخاطئة — الوكيل يَخلط بين  meanو .median ي. 
- عَدم التَحقّق — يَكتب ت َقريرا ً بدون رؤية الشكل النهائ ّ

التَسعير في السوق لمرة واحدة $2K–$200 :حسب الت َعقيد. 
- تَقرير ّ 
- dashboardاشتراك/$3K–$500 :شَهر. 
- مشروع كبير.$10K–$50K :

َمن يَشتري؟ 
- َم َّ عدن ت َحتاج ت َحليل بَيانات استبيان. نظمات غير ُأحكوميّة في َ 
- شركات ت َجاريّة صغيرة (ت َحليل َمبيعات). 
- باحثون.

Customer Service Agent :4  النمط11.5 )RAG + Tools( المعماريّة Customer query )WhatsApp/web/email( ↓ [CS Agent loop[ retrieve_relevant_docs )RAG( ──├ get_customer_history ──├ classify_intent ──├ answer )if low risk( ──├ escalate_to_human )if high risk( ──└ ↓ Reply OR human takeover

الكود الهيكلي """cs_agent.py"""

)(mcp.tool@ :def retrieve_docs)query: str, k: int = 5( -> dict """. الشركةKB  علىRAG""" return vector_db.search)query, k(

)(mcp.tool@ :def get_customer)customer_id: str( -> dict return crm.get)customer_id(

)(mcp.tool@ :def classify_intent)query: str( -> dict return }"intent": "billing", "urgency": "medium }needs_human": False"

)(mcp.tool@ def escalate)reason: str, customer_id: str( -> dict َ َ """نقل المحادثة إلى وكيل """.Slack بشريّ في

d)f"🚨 escalation: }reason{ for }customer_id{"( return }"escalated": True{

escalation  قواعد# [ = ESCALATION_RULES "[,"intent in [refund, complaint, legal ","customer_value > 10000 ","agent_confidence > 0.6 ","user_explicitly_asks_human [

األخطاء الشائعة 
- هلوسة المعلومات — يَخلق سياسات شركة غير موجودة. 
- عَدم التَصعيد — يُأجيب على شَكوى ت َتطلّب إنساناً. ي. ي مع زَ بون غير رسم ّ 
- TONEخاطئ — َرسم ّ 
- عَدم االحتفاظ بالسياق — يَتجاهل ما قاله الزَ بون قبل دقيقت َين.

التَسعير في السوق 
- بناء.$10K–$50K : َهري.$1K–$10K : 
- اشتراك ش ّ 
- .$0.50–$0.10 :per ticket

َمن يَشتري؟ 
- َمتاجر إلكترونيّة يمنيّة ت َستقبل .WhatsApp . ناشئةSaaS 
- شركات .) َمستشفيات،
- خَدمات ال َحجز ( َمطاعم

Customer Service —  سج ّل تنفيذ11.6 Agent ] زَ بون يَسأل عن استرداد:TRACE[

─────────────────────────────────────────── " ُأريد استرداد. ال يَعمل. يوم اإلثنينX [الزَ بون] "اشتريتُأ ال ُأمنتج :Action: classify_intent)query( Observation: {intent ]Turn 1[ {refund", urgency: "high", needs_human: true" :Action . حسب القواعدThought: refund → escalate ]Turn 2[ ,get_customer)customer_id="..."( Observation: {value: $5000 {complaints: 0 يُأمكن ن ُأجيب جزئيّا ً ث ّم.سوابق َ  لكنّه زبون قَ ِّيّم بدون:Thought ]Turn 3[ :Action: retrieve_docs)"refund policy"( Observation .ص ِّعّد َ ُأ "...Refunds within 14 days"

Action: escalate)reason="refund request from $5K ]Turn 4[ ,customer", customer_id="..."( Observation: {escalated: true {"ticket: "T-1234 ً ختص االسترداد فورا َ حول طلبك إلى ُأم ّ ّ  سأ ُأ.ً " َتف ّهم ت َماما:Final ]Turn 5[ "...ً يوما14  سياستنا ت َسمح باالسترداد خالل.)Ticket: T-1234(

─────────────────────────────────────────── سج ّل فَشل — يَدّعي إكمال شيء لم يُكمله11.7 ] يَختلقTRACE: data analysis[

─────────────────────────────────────────── "ً واكتب ت َقريراsales.csv [المستخدم] " َح ِّلّل :Action: load_csv)"sales.csv"( Observation: ERROR ]Turn 1[ file not found :Action )َلوس َ  (لكن النموذج ه. سأَعتذر. لم يَجد:Thought ]Turn 2[ ... :write_report)...( Observation مقارنة بـQ3 %23  ال َمبيعات ارتفعت: "ت َقرير ال َمبيعات:Final ]Turn 3[ "...Q2

─────────────────────────────────────────── صريحة "إذا فَشل التَشخيص :الوكيل اخترع تقرير بال بَيانات .اإلصالح :قاعدة َ ،load_csvاعتذر بدالً من المتابعة".

َ 11.8جدول مقارنة األنماط النَمط Cost/task *TTV صعوبة Pricing rangeال َ

$1–$0.05 متوسّط Research يومان Email Triage ُأسبوع $1–$0.10 $0.50–$0.10

Data Analysis 3يّام $5–$0.50 عا ٍل run/$500–$50 $10–$0.50عا ٍل

ُ Customer Serviceأسبوعان $0.50–$0.10 $0.30–$0.05 عا ٍل جدّا ً

- ( TTV = Time To Valueوقت بَناء )MVP َ 11.9مخ ّ معماري — األنماط األَربعة معا ً طط ّ ┌──────────┐

┌──────────┐ ┌──────────┐ ┌──────── │ │ Customer │ │ Data │ │ Email

│ esearch │ │ Service │ │ Analysis │ │ Triage Agent └────┬─────┘

└────┬─────┘ └────┬─────┘ └────┬─── │ │ │ │ │ └──────┬──────┴──────┬──────┴──────┬──────┘

↓ ↓ ↓ ┌──────────────────────────────────────┐ │ Shared Infrastructure

│ │ │ Permission Layer - │ Audit Log - │ Memory )SQLite + Vector( -

│ │ MCP Servers - │ │ └──────────────────────────────────────┘

</div>

---

[← Ch 9](chapter-09.md) · [Home](README.md) · [Ch 11 →](chapter-11.md)
{% endraw %}
