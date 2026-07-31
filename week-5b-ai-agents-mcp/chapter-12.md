# الفصل الثاني عشر · Chapter 12

{% raw %}

**اقتصاديّات الوكلاء والنشر**  
*Agent Economics and Production Deployment*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 12.1 (★) — 30 min
( — Cost calculation For your chosen capstone, compute: cost per task; monthly cost for 100 users, 1000 users. 

### Exercise 12.2 (★) — 35 min
) — Apply caching Add prompt caching to one of your agents. Compare cost before and after. 

### Exercise 12.3 (★★) — 90 min
) — Deploy MVP Deploy one of your agents to Render or Railway. Have a hypothetical user try it via URL.

### Exercise 12.4 (★★★) — 130 min
) — Pitch + pricing Write a 5-slide pitch deck for your deployed agent: problem, solution, demo, price, timeline. Send to 5 acquaintances; ask for feedback.

12.13 Failure Lab Lab 12.A Scenario: Your deployed customer cost you $200 in one day due to bot abuse. Your task: Find 4 protective layers that should have existed. What to discover: (1( rate limit per IP/user; (2) daily budget cap; (3) CAPTCHA for unregistered visitors; )4) anomaly detection.

12.14 Self-Assessment 
- [ ] I can compute the cost of an agent for 1000 users. 
- [ ] I built a complete capstone. 
- [ ] I deployed it to a public URL. 
- [ ] I can write a pitch for a hypothetical client.

12.15 Closing You have completed the 12-chapter journey. You can now build real, secure, economical, market-ready agents. The next chapter — the conclusion — gathers the great lessons and reminds you of your responsibility before God first, and your users second.

Conclusion ﴿ And my success is not but through Allah. Upon Him I have relied, and to Him I return. ﴾ [Hud: 88]

What We Have Learned Twelve short chapters; a long journey within them. We passed from the simplest question — "What is an agent at all?" — to deploying an agent in production within a controlled budget. We covered: tool calling — the contract between model and action; the agent loop — the smallest unit of agency; MCP — what unified the industry in 2025; ready-made MCP servers and how to compose them; Claude Code as a reference design; multi-agent

systems; long-term memory; safety and permissioning; four practical patterns that sell; economics, deployment, and pricing.

The Five Great Lessons Lesson 1: The Loop, Not the Model, Is the Unit of Intelligence A language model in a single call is not an agent. The loop — repeated thinking, action, observation — is what makes the agent agentic.

Lesson 2: Bounds Before Capabilities The AutoGPT experiment of 2023 was a hard lesson for the whole industry: an unbounded agent does not produce value, it generates chaos. Every effort you spend on extending agent capabilities must be matched by an equal effort on tightening bounds.

Lesson 3: Cost, Not Technique, Is the Obstacle In 2026, most agent projects fail for economic, not technical, reasons. An agent that runs at $0.05/task in the lab becomes $5/ task in production due to context bloat, tool overload, or infinite loops. Kill cost in design, not after.

Lesson 4: Human-in-the-Loop Is Not a Defect Marketers push "fully autonomous agent" as a final goal. This is wrong. Human-in-the-loop in 2026 is not a transitional phase; it is a final design for good systems. The more sensitive the task, the larger the human role.

Lesson 5: Trust Is a Culture Before It Is a Technology Permission rules, sandboxing, audit logs are tools. But it is an engineer carrying the value of trust in their heart who uses them. Without that value, the best frameworks will not save your project.

What Is Left? This book does not claim completeness. We deliberately omitted: the math of ReAct, Reflexion, Tree-of-Thoughts; finetuning a model for tools; deeper agentic RAG; agent benchmarking (HumanEval-Agent, SWE-bench, MLR-Bench); deep AWS Bedrock Agents integration. Search, read updated academic papers, follow Anthropic and OpenAI official blogs. This field moves quickly.

A Final Word to a Yemeni Student You live in 2026, in one of the most exciting times in computing history. And you are in Yemen. This combination — deep knowledge + an unexpected geographic location — is your competitive advantage. Do not see yourself as falling behind a Silicon Valley engineer. The Silicon Valley engineer does not understand the markets of Yemen and the Gulf as you do; does not write Arabic as you do; does not know WhatsApp Business as you do.

You are not catching up. You are leading.

My Prayer That God blesses your work; that what you build is beneficial to people, serving without dominating; that He guards you from corruption as your hand expands. That you and your family receive in all of this such baraka as keeps you free of the forbidden. I commend you to God — as an engineer building, as a brother growing, as a Yemeni serving his country. And God knows best.

Scientific References ﴿ Allah will raise those who have believed among you and those who were given knowledge, by degrees. ﴾ [Al-Mujadila: 11]

Foundational Papers ReAct (the spiritual ancestor of modern agents(: Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). ReAct: Synergizing Reasoning and Acting in Language Models. arXiv:2210.03629. Reflexion: Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language Agents with Verbal Reinforcement Learning. arXiv:2303.11366.

Tree of Thoughts: Yao, S., Yu, D., Zhao, J., Shafran, I., Griffiths, T. L., Cao, Y., & Narasimhan, K. (2023). Tree of Thoughts: Deliberate Problem Solving with Large Language Models. arXiv:2305.10601. Toolformer: Schick, T., et al. (2023). Toolformer: Language Models Can Teach Themselves to Use Tools. arXiv: 2302.04761. Voyager (open-ended agent in Minecraft): Wang, G., et al. (2023). Voyager: An Open-Ended Embodied Agent with Large Language Models. arXiv:2305.16291. Generative Agents (society simulation): Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. )2023). Generative Agents: Interactive Simulacra of Human Behavior. arXiv:2304.03442.

Frameworks LangGraph: LangChain Team. LangGraph Documentation. https://langchain-ai.github.io/langgraph/

AutoGen: Wu, Q., et al. (2023). AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. arXiv: 2308.08155. CrewAI: CrewAI Team. CrewAI Documentation. https:// docs.crewai.com/

MCP The MCP Specification: Anthropic (2024–2026). Model Context

Protocol Specification.

https:// modelcontextprotocol.io/specification/ The Python SDK: https://github.com/modelcontextprotocol/ python-sdk Awesome

MCP Servers:

awesome-mcp-servers https://github.com/punkpeye/ Specialized Papers Prompt Injection: Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. arXiv:2302.12173. Agent Memory: Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. (2023(. MemGPT: Towards LLMs as Operating Systems. arXiv:2310.08560. Constitutional AI (the ethical basis for Claude): Bai, Y., et al. (2022). Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073. Sleeper Agents: Hubinger, E., et al. (2024). Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training. arXiv:2401.05566.

Primary Sources 
- Anthropic — Building Effective Agents )2025): https:// www.anthropic.com/engineering/building-effectiveagents 
- Anthropic — Tool Use Documentation: https:// docs.claude.com/en/docs/build-with-claude/tool-use 
- OpenAI — Function Calling Guide: https:// platform.openai.com/docs/guides/function-calling 
- LangChain — Agents Documentation: https:// python.langchain.com/docs/concepts/agents/ 
- Google — Gemini Function Calling: https:// ai.google.dev/gemini-api/docs/function-calling

Complementary Books 
- Russell, S., & Norvig, P. (2020(. Artificial Intelligence: A Modern Approach (4th ed.). Pearson. 
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. MIT Press.

- McKinney, W. (2022). Python for Data Analysis (3rd ed.). O'Reilly.

Communities Worth Following 
- LangChain Discord (~50K developers). 
- MCP GitHub Discussions. 
- Anthropic Developer Forum. 
- r/LocalLLaMA on Reddit. 
- Yemen Tech Community )Telegram).

Mentioned Tools 
- mcp-inspector: https://github.com/modelcontextprotocol/ inspector 
- LangSmith: https://smith.langchain.com/ 
- Phoenix: https://github.com/Arize-ai/phoenix 
- mem0: https://mem0.ai/ 
- Tavily Search: https://tavily.com/ 
- Brave Search API: https://brave.com/search/api/

Author's Related Books 
- Retrieval-Augmented Generation — A Guide to Building RAG Systems (Week 3 of LLM4Yemen). 
- Claude Code — The Comprehensive Guide. 
- How Large Language Models Work. 
- Prompt Engineering — The Art of Conversing with AI. 
- AI Freelancing — A Guide for Yemeni and Arab Freelancers.

Appendix A: Complete Code for Project 1 — The Research Agent

﴿ Are those who know equal to those who do not know? ﴾ [Az-Zumar: 9]

This appendix contains complete runnable code for Project 1: a research agent integrated with MCP, memory, and a permission layer.

A.1 Project Structure research_agent/ ├── pyproject.toml ├── README.md ├── .env.example

├── src/ │ └── research_agent/ │ ├── __init__.py │ ├── agent.py

# agent loop │ ├── memory.py # SQLite memory │ ├── permission.py

# permission layer │ ├── audit.py # audit log │ ├── cost_tracker.py

# cost tracking │ └── cli.py # CLI entry └── tests/ ├── test_agent.py └── test_memory.py

A.2 pyproject.toml [project[ name = "research-agent" version = "1.0.0"

description = "Research agent for Yemen-related que requires-python = ">=3.11" dependencies = [

"anthropic>=0.40.0", "mcp>=1.0.0", "chromadb>=0.4.0", "click>=8.1.0", "python-dotenv>=1.0.0", [

[project.scripts[ research = "research_agent.cli:main"

A.3 src/research_agent/agent.py """Core agent loop."""

import asyncio import logging from anthropic import Anthropic

from mcp import ClientSession, StdioServerParameter from mcp.client.stdio import stdio_client

from .memory import AgentMemory from .permission import PermissionLayer from .audit import AuditLog from .cost_tracker import CostTracker

logger = logging.getLogger(__name__)

class ResearchAgent:

def __init__)self, user_id: str, model: str = " self.user_id = user_id self.model = model self.client = Anthropic)( self.memory = AgentMemory(user_id)

self.permission = PermissionLayer)policy="a self.audit = AuditLog)(

self.cost = CostTracker)daily_limit_usd=5.0 self.sessions = }{ self.tools = [[

async def connect_mcp)self, name, params, stack read, write = await stack.enter_async_conte

session = await stack.enter_async_context)C await session.initialize)( self.sessions[name[ = session tools = )await session.list_tools)((.tools for t in tools: self.tools.append(} "name": f"}name{__}t.name{", "description": t.description, "input_schema": t.inputSchema, {(

async def _execute_tool)self, name, args):

server_name, real_name = name.split)"__", 1 session = self.sessions[server_name[

result = await session.call_tool)real_name, return result.content[0[.text

async def run)self, question: str, max_turns: i if not self.cost.can_serve)(:

return }"error": "daily budget exceeded prior = self.memory.search_episodes(questio

context = self._build_context)prior(

messages = [}"role": "user", "content": que run_id = self.audit.start_run)self.user_id, total_cost = 0.0

try: for turn in range(max_turns):

response = self.client.messages.cre model=self.model, max_tokens=20

system=context, tools=self.tool messages=messages, (

turn_cost = self._compute_cost)resp total_cost += turn_cost self.cost.add_cost)turn_cost)

self.audit.log_turn)run_id, turn, r messages.append)}"role": "assistant

if response.stop_reason != "tool_us answer = response.content[0[.te

self.memory.add_episode)questio return } "answer": answer, "turns":

"cost_usd": total_cost, "ru { tool_results = [[ for block in response.content: if block.type == "tool_use":

permission = self.permissio block.name, block.input (

if not permission["approved tool_results.append(} "type": "tool_resul

"tool_use_id": bloc "content": permissi {) continue try:

result = await self._ex except Exception as e:

result = f"ERROR: }e{"

self.audit.log_tool_call(ru tool_results.append)} "type": "tool_result",

"tool_use_id": block.id "content": str(result)[ {(

messages.append)}"role": "user", "c return }"error": "max_turns exceeded", finally: self.audit.end_run(run_id, total_cost)

def _build_context)self, prior_episodes): if not prior_episodes:

return "You are a research agent. Searc ctx = "You are a research agent. The user's for ep in prior_episodes:

ctx += f"- }ep['question'[{: }ep['answe ctx += "\nSearch at least two sources for a return ctx

def _compute_cost(self, usage):

return )usage.input_tokens * 3.0 + usage.ou A.4 src/research_agent/memory.py """SQLite + Chroma memory."""

import sqlite3 from datetime import datetime from pathlib import Path import chromadb

class AgentMemory: def __init__(self, user_id: str): self.user_id = user_id

self.db_path = Path.home)( / ".research_age self.db_path.parent.mkdir)parents=True, exi self._init_db)( self.chroma = chromadb.PersistentClient(

path=str(self.db_path.parent / "chroma" )

self.collection = self.chroma.get_or_create def _init_db(self): conn = sqlite3.connect)self.db_path( conn.execute)""" CREATE TABLE IF NOT EXISTS episodes (

id INTEGER PRIMARY KEY AUTOINCREMEN user_id TEXT, timestamp TEXT, question TEXT, answer TEXT ) """) conn.execute(""" CREATE TABLE IF NOT EXISTS facts )

user_id TEXT, key TEXT, value TEXT, confidence REAL DEFAULT 1.0, update PRIMARY KEY (user_id, key) ( """) conn.commit)(; conn.close)(

def add_episode(self, question, answer(:

conn = sqlite3.connect)self.db_path) ts = datetime.utcnow)(.isoformat)( conn.execute(

"INSERT INTO episodes )user_id, timesta "VALUES (?, ?, ?, ?)", (self.user_id, ts, question, answer) ) conn.commit)( ep_id = conn.lastrowid; conn.close)( self.collection.add(

documents=[f"Q: }question{\nA: }answer[ metadatas=[}"user_id": self.user_id, "t ids=[f"}self.user_id{_}ep_id{"[ (

def search_episodes(self, query, n=3): results = self.collection.query( query_texts=[query[, n_results=n, where=}"user_id": self.user_id{ ) episodes = [[

for doc in results.get("documents", [[[[)[0 lines = doc.split("\n") q = lines[0[.replace("Q: ", "")

a = "\n".join)lines[1:[).replace)"A: ", episodes.append(}"question": q, "answer return episodes

def upsert_fact)self, key, value, confidence=1. conn = sqlite3.connect)self.db_path) conn.execute(

"INSERT OR REPLACE INTO facts )user_id, "VALUES (?, ?, ?, ?, ?)", )self.user_id, key, value, confidence, ) conn.commit)(; conn.close)(

A.5 src/research_agent/permission.py """Permission layer."""

from enum import Enum class Risk(Enum): SAFE = "safe" MEDIUM = "medium" HIGH = "high" DANGEROUS = "dangerous"

TOOL_RISK = } "filesystem__read_file": Risk.SAFE, "filesystem__list_directory": Risk.SAFE, "filesystem__write_file": Risk.MEDIUM, "filesystem__delete_file": Risk.HIGH, "github__search_code": Risk.SAFE, "github__create_issue": Risk.MEDIUM, "brave__brave_web_search": Risk.SAFE, {

class PermissionLayer: def __init__(self, policy="ask_on_write"(: self.policy = policy

def check(self, tool_name, args, user_id): risk = TOOL_RISK.get)tool_name, Risk.HIGH( if risk == Risk.SAFE: return }"approved": True{ if self.policy == "auto": return }"approved": True{

if self.policy == "ask_on_write" and risk i print)f"\n🔒 Agent requests: }tool_name print(f"

args: }args{")

ans = input)"

Approve? [y/n[: ").stri if ans == "y": return }"approved": True{

return }"approved": False, "reason": "u if risk == Risk.DANGEROUS: confirm = input)f"⚠️

}tool_name{ is da if confirm.strip)( == "CONFIRM": return }"approved": True{

return }"approved": False, "reason": "i return }"approved": True{

A.6 src/research_agent/audit.py """Audit log."""

import json, os, uuid from pathlib import Path from datetime import datetime

class AuditLog: def __init__(self, path=None): if path is None:

path = str)Path.home)( / ".research_age self.path = Path(path(

self.path.parent.mkdir)parents=True, exist_ def _write)self, event):

event["_ts"[ = datetime.utcnow)(.isoformat) event["_pid"[ = os.getpid)( with open(self.path, "a") as f:

f.write(json.dumps)event, ensure_ascii= def start_run)self, user_id, question): run_id = str)uuid.uuid4)((

self._write(}"type": "run_start", "run_id":

"user_id": user_id, "question" return run_id def log_turn)self, run_id, turn, response, cost self._write)}

"type": "turn", "run_id": run_id, "turn "stop_reason": response.stop_reason,

"input_tokens": response.usage.input_to "output_tokens": response.usage.output_ "cost_usd": cost, {)

def log_tool_call(self, run_id, tool, args, res self._write)} "type": "tool_call", "run_id": run_id,

"args": args, "result_preview": str(res {)

def end_run(self, run_id, total_cost):

self._write(}"type": "run_end", "run_id": r "total_cost_usd": total_cost{)

A.7 src/research_agent/cost_tracker.py """Daily cost tracker."""

import json from datetime import date from pathlib import Path

class CostTracker: def __init__)self, daily_limit_usd=5.0): self.daily_limit = daily_limit_usd

self.path = Path.home)( / ".research_agent" self._load)(

def _load(self): if self.path.exists)(:

data = json.loads)self.path.read_text)(

if data["date"[ == str)date.today)((:

self.today_cost = data["cost"[; ret self.today_cost = 0.0; self._save)(

def _save(self): self.path.write_text)json.dumps)} "date": str)date.today)((, "cost": self {((

def can_serve(self(: return self.today_cost > self.daily_limit

def add_cost)self, amount): self.today_cost += amount; self._save)(

A.8 src/research_agent/cli.py """CLI."""

import asyncio, click from contextlib import AsyncExitStack from mcp import StdioServerParameters from .agent import ResearchAgent

@click.command)( @click.argument("question"( @click.option("--user", default="default") @click.option("--max-turns", default=10) def main)question, user, max_turns(: asyncio.run)_run)question, user, max_turns)(

async def _run(question, user, max_turns(: agent = ResearchAgent)user_id=user) async with AsyncExitStack)( as stack: await agent.connect_mcp( "brave", StdioServerParameters( command="npx",

args=["-y", "@modelcontextprotocol/ ), stack (

result = await agent.run)question, max_turn print("\n" + "=" * 60) if "answer" in result: print)result["answer"[) print(f"\n💰 $}result['cost_usd'[:.4f{ else: print)f"❌ }result.get('error'){")

if __name__ == "__main__": main)(

A.9 Usage pip install -e . export ANTHROPIC_API_KEY=... export BRAVE_API_KEY=...

research "What is Sana'a's population in 2026 and i A.10 Full Trace ]TRACE:

research "Top SaaS companies in Aden"[ ─────────────────────────────────────────── 🔒 Agent requests: brave__brave_web_search args: {'query': 'SaaS companies Aden Yemen'} Approve? ]y/n[: y 🔒 Agent requests: brave__brave_web_search args: {'query': 'Yemen tech startups

Aden 2025'} Approve? ]y/n[:

y ====================================================== Based on the following sources... - Source 1: yemenitech.com (Mar 2025( - Source 2: arabsaas.io )Jan 2026) ]full answer[ 💰

$0.0421 | turns ─────────────────────────────────────────── Appendix B: Complete Code for Project 2 — Task MCP Server

﴿ And [know] that his effort is going to be seen. ﴾ [An-Najm: 40]

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الثاني
 عشر12.12 دقيقة) — حساب الت َكلفة30 — ★( 12.1 تمرين ، ُمستخدم100  شَهريّا ً لـ،task  ت َكلفة لك ّل: احسب، ُمختارCapstone لـ . مستخدم1000

تمرين  35 — ★( 12.2دقيقة) — ت َطبيق caching ضف  prompt cachingإلى أَحد وكالئك .قارن الت َكلفة قبل وبعد. أَ ِ تمرين  90 — ★★( 12.3دقيقة) — نَشر MVP انشر أحد َوكالئك على  Renderأو  .Railwayاِجعل عميالً افتراضيّا ً يَستخدمه عبر .URL تمرين  130 — ★★★( 12.4دقيقة) — pitch + pricing اكتب  pitch deckمن  5شرائح لوكيلك ال َمنشور :المشكلة ،الح ّل ،الـ ،demoالسعر ،ال َجدول .أرسلها لـ َ 5معارفك واطلب ت َعليقاتهم.

12.13مختبر الفشل مختبر الفشل A.12 السيناريو :عميلك ال َمنشور كَلّفك  200$في يوم واحد بسبب .bot abuse مه ّمتك :اكتشف َ 4 طبقات ِحماية كان يَجب أن ت َكون.

ما يجب أن تكتشفهRate limit per IP/user. 2. Daily budget .1 : س َّجلينAnomaly .4 . cap. 3. CAPTCHAللزَ ّوار غير ال ُم َ .detection

12.14تقييم ذاتي 
- [ ] َستطيع َحساب ت َكلفة َوكيل لـ ُ 1000أمستخدم. 
- [ ] بَنَيت  Capstoneكامالً. 
- [ ] نَشرتُأه على رابط عا ّم. ي. 
- [ ] َستطيع كَتابة  pitchلعَميل افتراض ّ

الختام ِ 12.15 َكملت رحلة  12فصالً .نت اآلن قادر على بناء وكالء َحقيقيّين ،آمنين، اقتصاديّين ،صالحين للسوق .الفصل القادم — الخاتمة — يَج َمع الدُأروس ال ُأكبرى ويُأذ ِّ ّكرك بمسؤوليّتك مام هللا سبحانه وتعالى ّوالً ،و مام ُأمستخدميك ثانياً.

خاتمة الكتاب يب ﴾ علَ ْي ِه ت ََو َّك ْلتُ َو ِإلَ ْي ِه أُنِ ُ ﴿ َو َما ت َْوفِي ِقي ِإ َّال ِبا َّ ِ ۚ َ [هود]88 :

ما الذي تَعَلَّمناه؟ اثنا عشر فصالً قَصيراً ،وفيها رحلة َ سؤال البَسيط — "ما طويلةَ .م َررنا من ال ُأ سيطرةَ .م َررنا بـ: الوكيل صالً؟" — إلى نَشر وكيل في اإلنتاج بميزانيّة تحت ال َ 
- استدعاء األَدوات :العَقد بين النَموذج وما يستطيع الفعل به. 
- َحلقة الوكيل :الوحدة األَصغر للذكاء الوكيلي. الصناعة عام .2025 
- بروتوكول  :MCPما َو َّحد ِّ 
- خَوادم  MCPالجاهزة وكَيفيّة ت َركيبها. ي. 
- Claude Codeكَنموذج َمرجع ّ 
- األَنظمة المتَعَدّدة الوكالء. 
- الذاكرة ال َ طويلة المدى.

- األَمان واإلذن. عمليّة ت َبيع. 
- َربعة َنماط َ 
- االقتصاد والنَشر والت َسعير.

الدُروس ال َخمسة الكُبرى األول :ال َحلقة هي َوحدة الذكاء ،ال النَموذج الدرس ّ ي في استدعاء واحد ليس َوكيالً .ال َحلقة — َ عودَة إلى َحيث ابتد نا .نَموذج لُأغَو ّ ت َكرار الت َفكير والفعل وال ُأمال َحظة — هي ما يَجعَل الوكيل َوكيالً.

الدرس الثاني :ال ُحدود قَبل القُدرات للصناعة كلّها :الوكيل بدون ُأحدود َجربَة  AutoGPTفي  2023درسا ً قاسيا ً ِّ كانت ت ِّ ُأولّد فَوضى .ك ّل َمجهودك في ت َوسيع قُأدرات َوكيلك يَجب ن يُأقابَل ال يُأنتج قيمة ،ي ِّ ب َمجهود ُأمعادل في ت َضييق ُأحدوده.

الدرس الثالث :التَكلفة هي العَقَبَة ،ال التِقنيّة في َ ،2026كثر مشاريع الوكالء ت َفشل ألَسباب اقتصاديّة ال تِّقنيّةَ .وكيل يَعمل في تحول إلى  task/5$في اإلنتاج بسبب ،context bloat ال ُأمخت َبر بـ  task/0.05$يَ ّ ،tool overloadو َحلَقات ال نِّهائيّة .اقتُل التَكلفة في التَصميم ،ال بعده.

الدرس الرابع :اإلنسان في ال َحلقة ليس عَيبا ً ي .هذا خَطأ. كثير من ال ُأم َ بـ"وكيل ُأمستق ّل تماماً" كأنّه هَدف نِّهائ ّ س ّ ِّوقين يَدفعون َ هائي لألَنظمة ال َجيّدة. اإلنسان في ال َحلقة في  2026ليس َمر َحلَة انتقاليّة ،بل تَصميم ِن ّ ُأكلّما زادت ال َحساسيّة ،زاد دَور اإلنسان.

الدرس الخامس :األَمانة ثُقافة قَبل أن تَكون ِتقنيّة ّ ولكن ما يَستخدِّمها هو قَوانين اإلذن والـ  sandboxوالـ َ audit logsدوات. ِس يَحمل قِيمة األَمانة في قَلبه .إن لم تكن لديك هذه القيمة ،فَأَفضل األُأطر لن ُمهنِد ٌ تُأنقذ ُأمشروعك.

ما الذي بَقي؟ هذا الكتاب ال يدّعي اإلحاطة .عمداً ،ت َجاوزنا: 
- الت َفاصيل الرياضيّة لـ .ReAct، Reflexion، Tree-of-Thoughts خاص بك لألَدوات. 
- Fine-tuningنموذج ّ 
- الت َفاصيل ال ُأمت َع ّمقة لـ .Agentic RAG 
- الـ -Agent benchmarking )HumanEval-Agent، SWE .)bench، MLR-Bench 
- الت َكامل العَميق مع .AWS Bedrock Agents

الرسميّة لـ Anthropic اقر األَوراق األَكاديميّة ال ُأم َحدَّثة ،تابِّع ال َم َّ دونات َ اِّب َحثَ ، سرعة. َحرك ب ُأ و .OpenAIهذا ال َمجال يَت َّ

نَصيحة أَخيرة لطالب يَ َمني سبة .و نت في نت في  ،2026ت َعيش في َح ِّد َكثر األَوقات إثارة ً في تاريخ ال َحو َ ي غَير ُأمت ََوقَّع — هو َ ميزتُك عرفة َ يَ َمن .هذا ال َجمع — َم ِّ عميقة َ +موقع ُأجغراف ّ التَنافُسيّة .ال ت َن ُأ ظر إلى نَفسِّك كأَنّك ُأمت َأ َ ِّ ّخر عن ُأم َه ْندِّس في وادي السيليكونُ .أم َه ْندِّس وادي السيليكون ال يَفهم َسواقَ اليَ َمن والخَليج كما ت َف َه ُأمها ،وال يَكتُأب العَربيّة كما ت َكتُأبُأها ،وال يَعرف  WhatsAppالبِّزنس كَما ت َعرفه. نت ال ت َل َحق .نت تُأقَدِّّم.

أَدعو هللا ع َم ِّلك ،و ن يَجعَل ما ت َبني نافعا ً للنَّاس ،خادما ً ال ُأم ْستَبِّدّاً .و ن يُأ َح ِّفّ َ ظك ُأبارك في َ ن ي ِّ من ِّفتنة اإلفساد فيما يَدُأك تَت َوسَّع فيه .و ن يَبقى لكَ َو ِّألَه ِّلك في ك ّل ذلك من البَ َركَة ما يُأغنيك عن ال َحرام. ا ْست َْودَعتُأك هللاَ — َوكيالً ت َبني ،و ُأم َه ْندِّسا ً ت َنمو ،و َخا ً يَ َمنيّا ً يَخدُأم بَلده. وهللا أ َ ْعلَم.

المراجع العلميّة ٍ ﴿ يَ ْرفَعِ َّ ُ الَّذِينَ آ َمنُوا ِمن ُك ْم َوالَّذِينَ أُوتُوا ْال ِع ْل َم دَ َر َجا ﴾ت ]11 :[المجادلة

أوراق علميّة أساسيّة ,Yao, S., Zhao, J., Yu, D., Du :)الروحي للوكالء ال َحديثين (األَبReAct ّ :ReAct .N., Shafran, I., Narasimhan, K., & Cao, Y. )2022( :arXiv .Synergizing Reasoning and Acting in Language Models .2210.03629 ,Shinn, N., Cassano, F., Berman :) (التَأ َ ّمل عَبر المحاوالتReflexion :Reflexion .E., Gopinath, A., Narasimhan, K., & Yao, S. )2023( :arXiv .Language Agents with Verbal Reinforcement Learning .2303.11366

,.Yao, S., Yu, D., Zhao, J., Shafran, I :Tree of Thoughts Tree of .Griffiths, T. L., Cao, Y., & Narasimhan, K. )2023( Thoughts: Deliberate Problem Solving with Large Language .arXiv:2305.10601 .Models -Schick, T., Dwivedi :)صريح على األَدوات َ  (أ َ ّول تَدريبToolformer ,.Yu, J., Dessì, R., Raileanu, R., Lomeli, M., Zettlemoyer, L Toolformer: Language .Cancedda, N., & Scialom, T. )2023( :arXiv .Models Can Teach Themselves to Use Tools .2302.04761 ,.Wang, G., Xie, Y :)Minecraft (وكيل َمفتوح اإلمكانات في َ Voyager & ,.Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L Voyager: An Open-Ended Embodied .Anandkumar, A. )2023( .arXiv:2305.16291 .Agent with Large Language Models ,.Park, J. S., O'Brien, J. C :) ( ُمحاكاة ال ُمجتمعاتGenerative Agents .Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. )2023( .Generative Agents: Interactive Simulacra of Human Behavior .arXiv:2304.03442

ُ ُأ طر العَ َمل .LangGraph Documentation .LangChain Team :LangGraph /https://langchain-ai.github.io/langgraph ,Wu, Q., Bansal, G., Zhang, J., Wu, Y., Li, B., Zhu :AutoGen ,.E., Jiang, L., Zhang, X., Zhang, S., Liu, J., Awadallah, A. H :AutoGen .White, R. W., Burger, D., & Wang, C. )2023( Enabling Next-Gen LLM Applications via Multi-Agent .arXiv:2308.08155 .Conversation //:https .CrewAI Documentation .CrewAI Team :CrewAI /docs.crewai.com

MCP بروتوكول Model .Anthropic )2024–2026( :The MCP Specification //:https .Context Protocol Specification /modelcontextprotocol.io/specification /https://github.com :The MCP SDK )Python( modelcontextprotocol/python-sdk

/https://github.com/punkpeye :Awesome MCP Servers awesome-mcp-servers

صصة ّ ِ أوراق ُمت َ َخ ,.Greshake, K., Abdelnabi, S :Prompt Injection Attacks Not what .Mishra, S., Endres, C., Holz, T., & Fritz, M. )2023( -you've signed up for: Compromising Real-World LLM :arXiv .Integrated Applications with Indirect Prompt Injection .2302.12173 ,.Packer, C., Wooders, S., Lin, K :Agent Memory Systems .Fang, V., Patil, S. G., Stoica, I., & Gonzalez, J. E. )2023( :arXiv .MemGPT: Towards LLMs as Operating Systems .2310.08560 .Bai, Y., et al :)Claude األخالقي لـ (األساسConstitutional AI ّ .Constitutional AI: Harmlessness from AI Feedback .)2022( .arXiv:2212.08073

.Hubinger, E., et al. )2024( :) (تَأ َ ُّمل في األَمانSleeper Agents Sleeper Agents: Training Deceptive LLMs that Persist Through .arXiv:2401.05566 .Safety Training

)َمصادر أَساسيّة (تَوثيق الش َِركات //:https :Building Effective Agents )2025( — Anthropic 
- -www.anthropic.com/engineering/building-effective agents //:https :Tool Use Documentation — Anthropic 
- docs.claude.com/en/docs/build-with-claude/tool-use //:https :Function Calling Guide — OpenAI 
- platform.openai.com/docs/guides/function-calling //:https :Agents Documentation — LangChain 
- /python.langchain.com/docs/concepts/agents //:https :Gemini Function Calling — Google 
- ai.google.dev/gemini-api/docs/function-calling

ُكتُب ُم َك ِ ّملة Artificial Intelligence: A .Russell, S., & Norvig, P. )2020( 
- .Pearson .).4th ed( Modern Approach Deep .Goodfellow, I., Bengio, Y., & Courville, A. )2016( 
- .MIT Press .Learning 3rd( Python for Data Analysis .McKinney, W. )2022( 
- .ed.(. O'Reilly

صح ب ُمتابَعتها َ ُمجت َ َمعات يُن .)طور ِّ ّ  َم50K~( LangChain Discord 
- .MCP GitHub Discussions 
- .Anthropic Developer Forum 
- .Reddit  علىr/LocalLLaMA 
- .Yemen Tech Community )Telegram( 
- أَدوات ُورشات العَ َمل ال ُمذكورة /mcp-inspector: https://github.com/modelcontextprotocol 
- inspector

- /LangSmith: https://smith.langchain.com 
- Phoenix: https://github.com/Arize-ai/phoenix 
- /mem0: https://mem0.ai 
- /Tavily Search: https://tavily.com 
- /Brave Search API: https://brave.com/search/api

الصلَة ُكتُب ال ُم َؤ ِلّف ذات ِ ّ المعزز بالتوليد — دليل بناء أنظمة ( RAGاألَسبوع  3لبرنامج 
- االسترجاع .)LLM4Yemen 
- كلود كود — الدليل الشامل. 
- كيف تعمل النماذج اللغوية الكبيرة. 
- هندسة ا وامر — فن التحاور مع الذكاء االصطناعي. 
- العمل الحر بالذكاء االصطناعي — دليل المستقل اليمني والعربي.

الملحق أ :الكود الكامل لمشروع  — 1وكيل البحث ﴿ ه َْل يَ ْست َ ِوي الَّذِينَ يَ ْعلَ ُمونَ َوالَّذِينَ َال يَ ْعلَ ُمونَ ﴾ [الزمر]9 :

األولَ :وكيل بحث هذا الملحق يحتوي على الكود الكامل القابل للتشغيل للمشروع ّ متكامل مع  ،MCPذاكرة ،وطبقة إذن.

A.1بنية المشروع /research_agent ├── pyproject.toml ├── README.md ├── env.example. ├── /src │

└── /research_agent │ ├── __init__.py حلقة الوكيل# agent.py ──├

│ # SQLite memory ──├ │ permission.py ──├ │ # Audit log ──├ │

َ # َكلفة ّع الت تتب cost_tracker.py ──├ │ سطر األوامر# cli.py ──└

│ memory.py طبقة اإلذن# audit.py /tests ──└ test_agent.py ──├ test_memory.py ──└

A.2 pyproject.toml [project[ "name = "research-agent "version = "1.0.0 َّ "َن َم ِّقة بالي ل َع ُأت = "وكيل بحث لألَسئلة المdescription "requires-python = ">=3.11 [ = dependencies ,"anthropic>=0.40.0" ,"mcp>=1.0.0" ,"chromadb>=0.4.0"

,"click>=8.1.0" ,"python-dotenv>=1.0.0" [ [project.scripts[ "research = "research_agent.cli:main

A.3 src/research_agent/agent.py """.ّة """حلقة الوكيل األَساسي

import asyncio import json import logging from typing import Optional from anthropic import Anthropic

rom mcp import ClientSession, StdioServerParameters from mcp.client.stdio import stdio_client from contextlib import AsyncExitStack

from .memory import AgentMemory from .permission import PermissionLayer from .audit import AuditLog from .cost_tracker import CostTracker

logger = logging.getLogger)__name__(

:class ResearchAgent user_id: str, model: str = "claude-sonnet-4-6"( self.user_id = user_id self.model = model )(self.client = Anthropic self.memory = AgentMemory)user_id(

on = PermissionLayer)policy="ask_on_write"( )(self.audit = AuditLog

elf.cost = CostTracker)daily_limit_usd=5.0( }{ = self.sessions [[ = self.tools

sync def connect_mcp)self, name, params, stack(

k.enter_async_context)stdio_client)params((

r_async_context)ClientSession)read, write((

)(await session.initialize self.sessions[name[ = session tools = )await session.list_tools)((.tools :for t in tools {(self.tools.append ,"name": f"}name{__}t.name{" ,description": t.description" ,input_schema": t.inputSchema" )}

local_tool)self, name, description, schema, fn( {(self.tools.append ,"name": f"local__}name{" ,description": description" ,input_schema": schema" ,fn": fn_" )}

:async def _execute_tool)self, name, args( :if name.startswith)"local__"(

:for t in self.tools :if t["name"[ == name return await t["_fn"[)**args( :else

r_name, real_name = name.split)"__", 1( session = self.sessions[server_name[

on.call_tool)real_name, arguments=args( return result.content[0[.text

lf, question: str, max_turns: int = 10( -> dict :)(if not self.cost.can_serve

َ" :"error"{ return ّة اليوم تجاوز الميزاني ابحث في الذاكرة# self.memory.search_episodes)question, n=3( context = self._build_context)prior(

s = [}"role": "user", "content": question{[ [ = anthropic_tools k, v in t.items)( if not k.startswith{ for t in self.tools

[ elf.audit.start_run)self.user_id, question( total_cost = 0.0

:try :for turn in range)max_turns(

ponse = self.client.messages.create ,model=self.model ,max_tokens=2048 ,system=context ,tools=anthropic_tools ,messages=messages ) َ # َكلفة ّع الت ت تب self._compute_cost)response.usage( total_cost += turn_cost self.cost.add_cost)turn_cost(

)run_id, turn, response, turn_cost(

ant", "content": response.content{(

f response.stop_reason != "tool_use swer = response.content[0[.text

y.add_episode)question, answer( { return ,answer": answer" ,turns": turn + 1" ,cost_usd": total_cost" ,run_id": run_id" } َ # tool_use تنفيذ [[ = tool_results :for block in response.content :"if block.type == "tool_use

eck = self.permission.check ock.input, self.user_id )

ermission_check["approved"[ {(tool_results.append ype": "tool_result"

_use_id": block.id"

on_check["reason"[" )}

</div>

---

[← Ch 11](chapter-11.md) · [Home](README.md)
{% endraw %}
