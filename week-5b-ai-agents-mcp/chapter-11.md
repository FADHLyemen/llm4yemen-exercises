# الفصل الحادي عشر · Chapter 11

{% raw %}

**مشاريع عمليّة — أربعة أنماط**  
*Practical Projects — Four Agent Patterns*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 11.1 (★) — 30 min
( — Match a client to a pattern Imagine 5 hypothetical clients (a store, a clinic, a journalist, an NGO, a restaurant). For each, which pattern fits? Why? What is the estimated price? Success criteria: different pattern per client; computed pricing. 

### Exercise 11.2 (★) — 35 min
) — Research agent on a real RFP Use the Research pattern on a real question from your life.

Document research_demo.md result Success + cost.

File:

criteria:

correct answer; cost < $0.50. 

### Exercise 11.3 (★★) — 90 min
) — Choose a pattern and ship an MVP

Pick one of the four patterns. Build an MVP in 200 lines. Test on 5 real scenarios. File: >pattern<_mvp.py + test_scenarios.md Success criteria: runs without error on 5 scenarios; full audit log; architecture documented. 

### Exercise 11.4 (★★★) — 130 min
) — Pitch deck for a client Pick a pattern, assume a specific Yemeni client. Write a sales document: problem, proposed solution, price, timeline,

expected ROI.

File:

client_pitch_>domain<.md Success criteria: 3-5 pages; numbers based on explicit assumptions; 3 risks listed; explicit timeline.

11.11 Failure Lab Lab 11.A Scenario: A customer-service agent answers legal questions without escalation. Your task: Add 3 protective layers. What to discover: (1( classifier list contains "legal" → escalate immediately; (2) system prompt forbids legal answers explicitly; )3) post-hoc check: another LLM checks the reply before sending.

11.12 Self-Assessment 
- [ ] I know the four patterns and can explain their differences. 
- [ ] I built an MVP for at least one. 
- [ ] I can price a project for a hypothetical client. 
- [ ] I know the common pitfalls per pattern.

11.13 To the Next Chapter In the final chapter: agent economics and deployment. How much does an agent cost? How do we lower cost? Where do we deploy? How do we sell? Then the detailed capstone schedule.

Chapter 12: Agent Economics and Production Deployment ﴿ And do not be excessive. Indeed, He does not love those who are excessive. ﴾ [Al-An'am: 141]

Excess in tokens is forbidden by reason and revelation alike. This chapter is about mastering economics before economics eats your project.

12.1 The Cost Equation cost_per_task = (input_tokens + output_tokens( × tu

Examples in 2026 (Claude Sonnet 4.6: $3 input, $15 output / mtok): 
- Simple call: 2K in + 0.5K out = $0.014 
- Assistant with tool (3 turns): 8K in + 2K out = $0.054 
- Medium agent (8 turns): 30K in + 5K out = $0.165 
- Complex agent (20 turns): 100K in + 15K out = $0.525 
- Multi-agent )3 × 10 turns): 200K in + 30K out = $1.05 Lesson: what costs $0.014 in a single call may reach $1+ in an agent. 75x multiplier.

12.2 Where Cost Hides Input tokens accumulate Every turn, the agent resends the entire conversation. After 10 turns at 5K/turn: Turn 1: 5K Turn 2: 5K + 5K = 10K Turn 3: 15K

... Turn 10: 50K input!

Big system prompt Each tool adds ~50–200 tokens to the system prompt. With 30 tools the prompt may reach 5K, repeated every turn.

Big tool results read_file of a 100-line file = 2K tokens. 10 files = 20K tokens repeated every later turn.

12.3 Cost-Reduction Techniques 1. Smaller models for routing router_response = haiku_client.messages.create( model="claude-haiku-4-5",

messages=[}"role": "user", "content": user_quer max_tokens=100 (

chosen_servers = parse(router_response) # then Sonnet with only the chosen servers' tools Savings: 30–50% on simple questions.

2. Prompt caching response = client.messages.create) model="claude-sonnet-4-6",

system=[}"type": "text", "text": LONG_SYSTEM_PR "cache_control": }"type": "ephemeral"{ messages=... ) Savings: 90% on cached input; cache write costs 10% extra. Huge in multi-turn.

3. Structured outputs schema = } "type": "object", "properties": }

"answer": }"type": "string", "maxLength": 2 "confidence": }"type": "number"{ { { response = client.messages.create( ...,

tools=[}"name": "respond", "input_schema": sche tool_choice=}"type": "tool", "name": "respond"{ ) Savings: 30–60% on output tokens.

4. Batching If you process 1000 daily requests, use Anthropic's Batches API: - 50% discount. - Delivery: 24 hours. - Suited for nonurgent tasks.

5. Context pruning def prune_context(messages, max_tokens=50_000):

"""Keep system prompt + last N messages that fi return pruned_messages

12.4 Latency Cost is not everything. Latency matters to clients: 
- Simple call: 1–3 sec. 
- 5-turn agent: 15–30 sec. 
- 15-turn complex agent: 1–3 min. 
- Multi-agent: 3–10 min. In CS chatbot contexts, 3 minutes is unacceptable. Use streaming + intermediate updates.

12.5 Project 2 (Final Checkpoint) — Agent-as-a-Service Deploy the task MCP server as a hosted service: """task_agent_service.py — FastAPI deployment."""

from fastapi import FastAPI, HTTPException from .agent import TaskAgent

app = FastAPI(title="Task Agent Service"(

class CostTracker: def __init__(self, daily_limit=100.0): self.today_cost = 0.0 self.daily_limit = daily_limit

def can_serve(self): return self.today_cost > self.daily_limit

def add_cost)self, amount): self.today_cost += amount cost_tracker = CostTracker)(

@app.post("/agent/run"( async def run_agent)request): if not cost_tracker.can_serve)(:

raise HTTPException(429, "Daily budget exha agent = TaskAgent(user_id=request.user_id) result = await agent.run(request.query)

cost_tracker.add_cost)result["cost_usd"[) return result Deployment: Render / Railway / Fly.io for beginners; AWS Bedrock Agents for scale; LangGraph Cloud for LangGraph users.

12.6 Deployment Options for Yemeni Developers Platform Free? Ease

Streamlit Cloud yes Capacity high limited Render limited high

good Railway no good Fly.io limited medium high AWS no low very high

Hetzner no low very high high Beginner recommendation: Render or Railway. Move to Cloudflare Workers later.

12.7 Pricing Your Agent for the Market Three strategies:

Per-task pricing Charge per use. Works for research agents, analysis tools. Pros: transparent. Cons: unpredictable.

Per-seat pricing Monthly subscription per user. Works for CS agents, internal email triage. Pros: predictable revenue. Cons: needs continuous value.

Value-based pricing Charge a % of value added. Works for lead-generation agents (% of sales). Pros: grows with success. Cons: hard to measure, requires trust.

12.8 The Freelance Market — How to Sell an Agent The niche Start narrow. E.g., "I build WhatsApp sales agents for Yemeni clothing stores" or "I build search agents for Arab journalists." Narrow = clear in the client's mind.

The pitch Problem: A store owner spends 4 hours/day on WhatsA

Solution: An agent that answers 80% of questions, e ROI: 100 hours/month × $5/hour = $500/month. Price: $200/month. Timeline: MVP within 10 days.

Channels LinkedIn (most important in 2026(; Twitter/X (technical presence); Upwork / Toptal; direct outreach to companies; Discord/Slack communities (Yemen Tech, Arab Devs).

Suggested Pricing In 2026 a Yemeni developer can charge: 
- Small projects: $1K–$3K (simple WhatsApp agent). 
- Medium: $3K–$10K (CS agent, email triage). 
- Large: $10K–$50K )multi-agent system; RAG + agents).

12.9 Architecture — Production Deployment ┌─────────────────────────────────────────────────┐ │

Internet / Customers └──────────────────┬───────────────────────────────

↓ HTTPS ┌──────────────────────┐ │ Load Balancer │ │ (Cloudflare(

│ └──────────┬───────────┘ ↓ ┌──────────────────────┐ │ FastAPI service

│ │ )auth, rate limit) │ └──────────┬───────────┘ ↓ ┌──────────────────────┐ │

Agent Layer │ │ - permission │ │ - audit │ │ - cost tracker │

└──────────┬───────────┘ ↓ ┌───────────┴───────────┐ ↓ ↓ ┌─────────┐

┌──────────┐ │ Anthropic│ │ MCP │ │ │ Servers │ API │ └──────────┘

└──────────┘ ↓ ↓ ┌──────────────────────────────┐ │ Postgres + Redis

│ │ (memory + queue)

│ └──────────────────────────────┘ 12.10 The Capstone — Full Schedule

**Goal:**  Build an agent that solves a real task end-to-end, deploy it to a public URL, ship a cost-tracking system.

Day 1: Planning (3 hours( Pick a domain from 8: 1. Research (specific topic). 2. Email triage. 3. Data analysis (CSV/DB). 4. Customer service.

5. Code review (specific PRs). 6. Content moderation. 7. Calendar management. 8. Document processing. Write a one-page agent_spec.md: 
- Goal (one sentence). 
- Allowed tools (5–10). 
- Termination conditions (max_turns + budget + final_answer). 
- Budget cap ($/task). 
- Permission policy (auto / ask_on_write / always_ask). 
- Success criteria (3 I/O examples).

Day 2: Agent Loop (6 hours) 
- Build the basic loop with tool calling. 
- Test on 5 inputs. 
- Save JSONL traces. 
- No multi-agent yet (start simple).

Day 3: MCP + Memory (5 hours) 
- Bind at least one MCP server (filesystem, github, or your own). 
- Add SQLite memory layer. 
- Test: after restart, the agent remembers.

Day 4: Safety + Cost (5 hours) 
- Add permission layer. 
- Add audit log. 
- Add cost tracker. 
- Test with 3 hostile inputs (prompt injection): must not be deceived.

Day 5: Deployment + Submission (4 hours) 
- Add a simple UI (Streamlit). 
- Deploy to Render or Railway. 
- Write the README. 
- Document average cost.

LMS Submission 1. GitHub repo )public) 2. Live demo URL 3. 3 traces: - traces/success_1.jsonl - traces/near_failure_recovery.jsonl - traces/explicit_failure.jsonl 4. agent_spec.md

5. cost_analysis.md )avg cost/task; monthly project 12.11 Trace — A Real Capstone ]TRACE:

yemeni_clinic_agent — real capstone[ ─────────────────────────────────────────── Topic: WhatsApp agent for an Aden clinic User: Aisha (a patient( ]10:00[ User: "Salam. I have back pain for two days." ]Turn

1[ Action:

classify_urgency(query)

{urgency: "low", category: "appointment"} Observation:

]Turn 2[ Action:

search_kb("back pain appointment")

Observation: 3 docs (FAQs, policies, self-care tips) ]Turn 3[ Action: get_available_slots)department="orthopedic", days=3) Observation: ]"Tomorrow 10:00", "Tomorrow 14:00", "Day after tomorrow 9:00"[ ]Turn 4[ Final: "Wa alaykum salam. I wish you a quick recovery. Back pain is common and usually improves with: Rest 24-48 hours - Warm compress If it persists, we can book: Tomorrow 10:00 / 14:00 - Day after 9:00 Which works for you?" ]10:02[ User: "Tomorrow 10." ]Turn

5[ Action:

book_appointment(...(

Observation:

requires_confirmation ]Turn 6[ Action: ask_user("Confirm 10am booking tomorrow?") ]10:03[ User: "Yes" ]Turn

7[ Action:

book_appointment_confirmed(...)

Observation: success, ticket: APT-1234 ]Turn 8[ Final: "Booked ✓ APT-1234. Tomorrow 10:00." ]Cost[ $0.024 )8 turns, mostly cached system prompt) ]Time[

seconds ─────────────────────────────────────────── 12.12 Chapter 12 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

11.10

## تمارين الفصل الحادي
 عشر تمرين  30 — ★( 11.1دقيقة) — َمطابقة عميل مع نَمط يَ ،NGO ،مطعم) .لك ّل اِفترض ُ 5 عمالء افتراضيين ( َمتجر ،عيادة ،صحف ّ ي؟ ي نَمط يَناسبه؟ ولماذا؟ ما السعر الت َقدير ّ منهم :أ ّ السلوكي :ك ّل عميل بنَمط مختلف ،ت َسعير محسوب. المعيار ّ تمرين  35 — ★( 11.2دقيقة) —  Research agentعلى RFP

ي من حياتكَ .و ِث ّق استخدم نَمط  Research Agentعلى سؤال َحقيق ّ النَتيجة  +الت َكلفة. الملفresearch_demo.md : صحيح ،الت َكلفة < .$0.50 المعيار السلوكي :الجواب َ ّ وابن MVP تمرين  90 — ★★( 11.3دقيقة) — اختر نَمطا ً ِ ابن  MVPيَعمل في  200سطر .اختبر على اختر نَمطا ً واحدا ً من ا َربعةِ . 5سيناريوهات َحقيقيّة. الملف+ pattern<_mvp.py< : test_scenarios.md السلوكي - :يَعمل بدون أخطاء على  5سيناريوهاتaudit log - . المعيار ّ كامل - .ت َوثيق المعماريّة. تمرين  130 — ★★★( 11.4دقيقة) —  pitch deckللعميل اختر نَمطاً ،اِفترض عميالً يمنيّا ً ُمحدَّداً .اكتب َوثيقة بَيع :المشكلة ،الح ّل توقَّع. المقت ََرح ،السعر ،ال َجدول ROI ،ال ُم َ الملفclient_pitch_>domain<.md :

صفحات - .أرقام َمبنيّة على افتراضات المعيار الوثيقة َ 5-3 السلوكيَ - : ّ صريح للت َسليم. ي َ َ صريحةُ risks 3 - .مذكورة - .ت َوقيع زَ من ّ

11.11مختبر الفشل مختبر الفشل A.11 السيناريو Customer service agent :يُجيب على أَس لة قانونيّة بدون .escalation ضف َ 3 طبقات وقاية. مه ّمتك :أ َ ِ ما يجب أن تكتشفه classifier list .1 :يَحوي " → "legalمباشرة صريحاً" :ال تُجيب أَس لة escalate. 2. system promptيَ ّ نص َ الردّ. قانونيّة" :post-hoc check .3 .قبل ا رسال LLM ،آخر يَفحص َ

11.12تقييم ذاتي 
- [ ] َعرف األنماط األَربعة و َستطيع شَرح فَوارقها.

- [ ] بَنَيت  MVPألحدها على األَق ّل. ي. 
- [ ] َستطيع ت َسعير َمشروع لعميل افتراض ّ 
- [ ] َعرف األخطاء الشائعة لك ّل نَمط.

11.13إلى الفصل القادم في الفصل األَخير :اقتصاديّات الوكالء والنَشر .كم يَكلّف وكيل واحد؟ كيف نُأخفّض صل. َخرج ال ُأمف َّ الت َكلفة؟ ين نَنشر؟ كيف نَبيع؟ ث ّم مشروع الت ّ

الفصل الثاني عشر :اقتصاديّات الوكالء والنَشر لإلنتاج ﴿ َو َال تُس ِْرفُوا ۚ ِإنَّهُ َال ي ُِحبُّ ْال ُمس ِْرفِينَ ﴾ [ا نعام]141 :

عن إتقان االقتصاد قبل عقالً .هذا الفصل َ ي عنه شَرعا ً و َ اإلسراف في الت َوكنات َمنه ّ ن يأكل االقتصاد َمشروعك.

12.1معادلة التَكلفة + output_tokens( × turns × parallel_calls × pricing َمثلة بأَسعار / Claude Sonnet 4.6: $3 input, $15 output( 2026 :)mtok 
- استدعاء واحد بسيط2K in + 0.5K out = $0.014 :

- assistantمع أداة (8K in + 2K out = $0.054 :)turns 3 سط (30K in + 5K out = $0.165 :)turns 8 
- agentمتَو ّ 
- agentمعقّد (100K in + 15K out = $0.525 :)turns 20 
- (200K in + 30K :multi-agent )3 agents × 10 turns each out = $1.05 الدرس :ما يكلّف  $0.014في استدعاء واحد قد يَصل إلى  +1$في وكيل .ضرب مرة. في ّ 75

12.2أين تَختبئ التَكلفة؟ عيّنات من ت َجارب َحقيقيّة: َ Input tokensيَتكاثرون في ك ّل جولة ،الوكيل يُأعيد إرسال كامل المحادثة .بعد  10جوالت بـ /5K tokens جولة: Turn 1: 5K َسائل سابقة) ( Turn 2: 5K + 5K = 10Kكر Turn 3: 15K

... !Turn 10: 50K input الكبيرSystem prompt الـ، داة30  مع.system prompt  للـtoken 200-50~ ك ّل داة تُأضاف .كرر في ك ّل جولة َّ  ُأم5K token  قد يَصل إلىsystem prompt

الكبيرةTool results 20K =  ملفّات10  لـ.2K tokens = سطر read_file ّ َ 100 لملف .كررة في ك ّل جولة الحقة َّ  ُأمtokens

تَقنيات تَخفيض التَكلفة12.3 Smaller models for routing .1 َ )Haiku - $0.80 input(  نموذج صغير# يختار أيّ خادم (router_response = haiku_client.messages.create ,"model="claude-haiku-4-5

sages=[}"role": "user", "content": user_query{[ max_tokens=100

) chosen_servers = parse)router_response( َدوات الخوادم المختارة فقط مع أSonnet ّ ثم# . لألَسئلة البسيطة%50-30 :الت َوفير

Prompt caching .2 (response = client.messages.create ,"model="claude-sonnet-4-6 [=system { ,"type": "text" ,text": LONG_SYSTEM_PROMPT" cache_control": }"type": "ephemeral"{" } ,[ ...=messages ) -multi  مفيد جدّا ً في.%10  الكسر يَدفع،input cached  على%90 :الت َوفير .turn

Structured outputs .3 ّ محJSON  اطلب،token 500 يكتب َ Claude  بدالً من ترك# دد { = schema ,"type": "object" { :"properties"

wer": }"type": "string", "maxLength": 200{" confidence": }"type": "number"{" } } (response = client.messages.create ,...

s=[}"name": "respond", "input_schema": schema{[ tool_choice=}"type": "tool", "name": "respond"{ ) .output tokens  على%60-30 :الت َوفير

Batching .4 إن كنت تُأعالج َ 1000 طلب يوميّاً ،استخدم (:Batches API )Anthropic 
- 50%خَصم. 
- َموعد الت َسليم 24 :ساعة. 
- مناسب للمها ّم غير الفوريّة.

Context pruning .5 (:def prune_context)messages, max_tokens=50_000

"""احتفظ بالـ  + system promptآخر  Nرسائل تكفي. ... #منطق pruning return pruned_messages

َ 12.4 الزمن ()Latency الت َكلفة ليست ك ّل شيء .زَ من االستجابة يَه ّم الزَ بون: 
- استدعاء بسيط 3-1 :ثانية. 
- agentبـ  turns: 15-30 5ثانية. 
- agentمعقّد بـ  turns: 1-3 15دقائق.

. دقائقmulti-agent: 3-10 
- + streaming  استخدم. دقائق غير َمقبولة3 ،CS chatbot في سياقات مثل .intermediate updates

— )النهائي Checkpoint(  المشروع الثاني12.5 ّ Agent-as-a-Service : المها ّم كخدمة ُأمستضافةMCP نَنشر خادم """.FastAPI  — نشرtask_agent_service.py"""

from fastapi import FastAPI, HTTPException, Depends from anthropic import Anthropic from .agent import TaskAgent

app = FastAPI)title="Task Agent Service"(

:class CostTracker :def __init__)self, daily_limit: float = 100.0( self.today_cost = 0.0

self.daily_limit = daily_limit :def can_serve)self( -> bool return self.today_cost > self.daily_limit

:def add_cost)self, amount: float( self.today_cost += amount

)(cost_tracker = CostTracker app.post)"/agent/run"(@ :async def run_agent)request: AgentRequest( :)(if not cost_tracker.can_serve

TTPException)429, "Daily budget exhausted"(

agent = TaskAgent)user_id=request.user_id( result = await agent.run)request.query(

cost_tracker.add_cost)result["cost_usd"[( return result النَشر: 
- — Render / Railway / Fly.ioللمبتدئين. 
- — AWS Bedrock Agentsلمن يحتاج .scale 
- — LangGraph Cloudل َمن يَستخدم .LangGraph

اليمني للمطور َ 12.6خيارات النَشر ّ ّ صة المن ّ سعة اني؟ السهولة ال َ الم ّج ّ

Streamlit Cloudنعم عالية محدود Render نعم محدود عالية جيّد Railway

ال عالية جيّد Fly.io محدود متوسّط عا ٍل AWS ال منخفض عا ٍل جدّا ً

Hetzner ال منخفض عا ٍل جدّا ً التَوصية للبداية Render :و  .Railwayخبرة  Cloudflare Workersبعد ذلك.

12.7تَسعير َوكيلك للسوق ثَالث استراتيجيّات:

Per-task pricing مرة استخدام: ت َفرض رسما ً على ك ّل ّ 
- يَعمل لـ.research agents، analysis tools : شفّاف ،الزَ بون يَدفع ما يَستهلك. 
- مزاياَ : عيوب :غير ُأمت َنبَّأ به. 
- َ

Per-seat pricing ي لك ّل مستخدم: اشتراك شَهر ّ ي. 
- يَعمل لـ CS agents، email triage :داخل ّ 
- مزايا :دَخل قابل للت َنبّؤ. مستمرة. عيوب :يَحتاج قِّيمة ّ 
- َ

Value-based pricing ت َفرض  %من القيمة ال ُأمضافة: 
- يَعمل لـ %( lead generation agents :من ال َمبيعات). 
- مزايا :يَنمو مع نَجاح الزَ بون. صعب القياس ،يَحتاج ثَقة. 
- َ عيوبَ :

الحر — كَيف تَبيع َوكيالً 12.8السوق ّ الـ niche اِّبد بنيش ضيّق .مثالً: 
- " َبني وكالء  WhatsAppبَيع ل َمتاجر َمالبس يمنيّة". صحفيّين العَرب". 
- " َبني وكالء بَحث لل َ عين العميل. ضيق = وضح في َ

الـ pitch المشكلة :مالك َ متجر يقضي  4ساعات/يوم على WhatsApp يرّ َكيل َ د على  %80من األسئلةُ ،أ ّة ّد البقي َع يص ّ :و الحل

الـ  ROI: 100ساعة/شَهر × /5$ساعة = /500$شَهر السعر/200$ :شَهر اإلطار MVP :خالل  10أّ يام

القنوات 
- ( LinkedInاألَه ّم في .)2026 ي). 
- ( Twitter/Xللت َواجد الت َقن ّ 
- .Upwork / Toptal 
- Direct outreachللشركات. 
- ُ Discord/Slackأمجت َمعات (.)Yemen Tech، Arab Devs

التَسعير ال ُمقت َ َرح ي يَستطيع: في ّ ،2026 مطور يمن ّ (وكيل بسيط في .)WhatsApp 
- مشاريع َ صغيرةَ $1K–$3K : سطة.$3K–$10K )CS agent، email triage( : 
- مشاريع متَو ّ 
- مشاريع كبيرة+ $10K–$50K )multi-agent system، RAG : .)agents

ّ  َمخ12.9 اإلنتاجي معماري — النَشر طط ّ ّ ┐─────────────────────────────────────────────────┌ Internet / Customers

│ ───────────────────────────────┬──────────────────└ HTTPS ↓ ┐──────────────────────┌ │

Load Balancer │ │ )Cloudflare(

│ ┘───────────┬──────────└ ↓ ┐──────────────────────┌ │ FastAPI service

│ │ )auth, rate limit(

│ ┘───────────┬──────────└ ↓ ┐──────────────────────┌ │ Agent Layer

│ │ permission - │ │ audit - │ │ cost tracker - │ └──────────┬───────────┘ ↓ ┌───────────┴───────────┐ ↓

↓ ┌─────────┐ │ │ MCP │ ┌──────────┐ │Anthropic │ │ Servers └──────────┘

│ │ API └──────────┘ ↓ ↓ ┌──────────────────────────────┐ │ Postgres + Redis

│ │ ()memory + queue │ └──────────────────────────────┘ خرج ( — )Capstoneال َجدول 12.10مشروع الت َ ّ الكامل

**الهدف:** بناء وكيل يح ّل مه ّمة حقيقيّة من البداية إلى النهاية ،نَشره على رابط عا ّم، وت َسليم نظام ت َتبّع الت َكلفة.

) ساعات3(  التَخطيط:1 اليوم :8 اختر َمجاالً من .) (حول َموضوع محدّدResearch .1 .Email triage .2 .Data analysis )CSV/DB( .3 .Customer service .4 .) ُأمحدَّدةPRs( Code review .5 .Content moderation .6 .Calendar management .7 .Document processing .8 :)agent_spec.md( صفحة َ 1 اكتب َوثيقة .)
- الهدف (جملة واحدة .) دوات5-10( 
- األَدوات المسموحة .)max_turns + budget + final_answer( 
- شَروط اإلنهاء .)task/$( 
- ح ّد الميزانيّة .)auto / ask_on_write / always_ask( 
- سياسة اإلذن .)I/O  َمثلة3( 
- معيار النَجاح

اليوم  :2حلقة الوكيل ( 6ساعات) ابن الحلقة األساسيّة بـ .tool calling 
- ِّ 
- اختبر على .inputs 5 
- احفظ  tracesلـ .JSONL 
- ال  multi-agentبعد (ابد بسيطاً).

اليوم  + MCP :3ذاكرة ( 5ساعات) 
- اربط  MCP serverواحد على األَق ّل ( ،filesystem، githubو خادمك). ضف  SQLite layerللذاكرة. 
- َ ِّ 
- اختبر :بعد  ،restartالوكيل يَتذ ّكر.

اليوم  :4األَمن  +التَكلفة ( 5ساعات) ضف .permission layer 
- َ ِّ ضف .audit log 
- َ ِّ ضف .cost tracker 
- َ ِّ 
- اختبر بـ  inputs 3خَبيثة ( :)prompt injectionيَجب ّال يُأخدَع.

) ساعات4(  التَسليم+  النَشر:5 اليوم .)Streamlit(  بسيطUI ضع َ 
- .Railway  وRender 
- انشر إلى .README 
- اكتب .
- َو ِّث ّق الت َكلفة المت ََوسّطة

LMS تَسليم GitHub repo )public( .1 Live demo URL .2 :traces 3 .3 traces/success_1.jsonl traces/near_failure_recovery.jsonl traces/explicit_failure.jsonl agent_spec.md .4

00 ّع شَهريّ لـ توق،avg cost/task( cost_analysis.md .5 خرج ّ َ  سج ّل تنفيذ — مشروع ت12.11 ]ي ّ  َحقيقTRACE: yemeni_clinic_agent — capstone[

─────────────────────────────────────────── ) ( َمريضةuser: Aisha عدَن الـ َ  لعيادة فيWhatsApp agent :ال َموضوع َ عندي لم بال "ظهر منذ يو َمين َ . "السالم عليكم:User ]10:00[ :Action: classify_urgency)query( Observation ]Turn 1[ {"urgency: "low", category: "appointment} َ (" لمAction: search_kb ]Turn 2[ Observation: 3 docs )"ظهر َموعد )FAQs، policies، self-care tips( ,"Action: get_available_slots)department="orthopedic ]Turn 3[ ]"9:00  "بَعد غَد,"14:00 ً  "غَدا,"10:00 ً  ["غَدا:days=3( Observation َ  آالم ال. َتمنّى لك الشِّفاء.عليكم السالم ً ظهر شَائعة وعادة َ  "و:Final ]Turn 4[ - : نَستطيع َحجز َموعد،استمر َك ّمادات دافئة إن-  ساعة48-24  راحة- :ت َتحسَّن بـ ّ "ي يُأناسبك؟ ّ 9:00  بَعد غَد- 14:00 / 10:00 ً غَدا "10 ً  "غَدا:User ]10:02[

:Action: book_appointment)...( Observation ]Turn 5[ عشرة َ ("ت َأكيد َحجزrequires_confirmation ]Turn 6[ Action: ask_user )"صباحا ً غَداً؟ َ " "نعم:User ]10:03[ )...(Action: book_appointment_confirmed ]Turn 7[ Observation: success, ticket: APT-1234 ".ًصباحا َ 10:00 ً  غَدا.APT-1234 ✓  "ت ّم ال َحجز:Final ]Turn 8[ $0.024 )8 turns, mostly cached system prompt( ]Time[ ]Cost[ seconds 23

───────────────────────────────────────────

</div>

---

[← Ch 10](chapter-10.md) · [Home](README.md) · [Ch 12 →](chapter-12.md)
{% endraw %}
