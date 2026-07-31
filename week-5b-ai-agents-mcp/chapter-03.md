# الفصل الثالث · Chapter 3

{% raw %}

**حلقة الوكيل — Plan, Act, Observe**  
*The Agent Loop*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 3.1 (★) — 25 min
( — Run minimal_agent.py Copy 3.3, run with 5 different math questions, save logs. File: traces_lab.md Success criteria: the agent

never computes from its head (every calculation goes through calculator); turns ≤ 6 per question; final answer correct. 

### Exercise 3.2 (★) — 30 min
) — Add repetition detection Modify minimal_agent.py to detect the same tool with same args twice, and inject a message pushing a different approach. File: agent_v2.py Success criteria: test on input designed to cause repetition — verify the agent escapes after two attempts. 

### Exercise 3.3 (★★) — 75 min
( — Research agent (Project 1, Checkpoint 1) Write

research_agent.py with three tools:

web_search (Brave Search or Tavily), read_url, final_answer. Test on three Yemen questions (history,

economy, culture).

File:

research_agent.py Success criteria: the agent cross-checks two

sources per question (calls web_search at least twice with different args); final

answer cites sources; turns ≤ 8 per question; cost < $0.10 per question. 

### Exercise 3.4 (★★★) — 120 min
) — Complete agent with budget + logging Combine: loop + repetition detection + budget + JSONL logging. Each line: turn, thought )if any), action, observation, cumulative_cost. Log readable later for analysis. Files: research_agent_v3.py + traces.jsonl Success criteria: running on 5 questions yields ≥ 5 separate JSONL records, each complete; cumulative_cost increments correctly; on budget exceedance the agent stops cleanly instead of crashing.

3.11 Failure Lab — Chapter 3 Lab 3.A Scenario: A teammate built a public-facing Q&A agent. Simple questions work, but users complain it sometimes returns plausible-sounding answers that are completely wrong. Trace: ]Turn directly.

1[ Thought:

]Turn 1[ I'll answer Action:

final_answer("..."( Your task: Identify the problem. What needs to change in: (1) the system prompt, (2) the final_answer tool definition, )3) the loop itself? What to discover: the agent calls final_answer without ever using a search tool. Need an invocation policy: "Do not call final_answer before web_search has been called at least twice" (or write a Thought that justifies answering without search).

3.12 Self-Assessment 
- [ ] I can write the agent loop from scratch without reference. 
- [ ] I know the differences between hard, soft, and budget termination. 
- [ ] I can read a failed trace and propose a fix. 
- [ ] I can apply repetition detection to an existing agent.

3.13 To the Next Chapter You can now build a simple agent. But this is not how production agents are built in 2026. The market uses a unified protocol to bind models to tools: MCP — Model Context Protocol. We will understand it and build our first server in Chapter 4.

Chapter 4: The Model Context Protocol — Why It Became the Standard

﴿ And there is no creature on earth but that upon Allah is its provision, and He knows its place of dwelling and place of storage. All is in a clear register. ﴾ [Hud: 6]

Everything in a clear register — meaning by a unified system. In the world of agents, the unified protocol is what separates order from chaos.

4.1 The Problem Before MCP In 2023–2024, every framework reinvented the wheel. LangChain had one tool-binding scheme. LlamaIndex had

another. CrewAI a third. AutoGen a fourth. Every major company (Anthropic, OpenAI, Google) had its own. The result: a Slack server for agents had to be rewritten in every framework. A filesystem server another, GitHub server another, ad nauseam. A developer who built an excellent server for LangChain could not help an AutoGen user. Engineers rewrote the same code dozens of times. In November 2024 Anthropic announced the Model Context Protocol as a radical solution. OpenAI adopted it (March 2025(, Google (June 2025), Microsoft (September 2025). By 2026 MCP is an industry standard for binding LLMs to external tools.

4.2 The Philosophy of MCP Three design principles: 1. Client/server separation: the model (client) does not know how the server works. The server does not know which model uses it.

2. Standardized protocol: every server speaks JSON-RPC 2.0. 3. Three resource kinds only: Tools (model invokes), Resources (model reads), Prompts )passed to user). Mental model: MCP is HTTP for agents. As HTTP unified browser-server

communication, MCP unifies agent-tool communication.

4.3 The Three Primitives Tools — what the model invokes Callable functions. The model decides when to call. Examples:

send_email, query_database, create_github_issue.

Resources — what the model reads Data identified by URI. Read, not invoked.

Examples: README.md, file:///home/user/project/ db://users/12345,

slack:// channel/general.

Prompts — what is passed to the user Pre-baked prompt templates the user can invoke. Useful for canned workflows. Example: code_review prompt in a GitHub server takes a PR number and produces a full review-request message.

4.4 The Transport Layer Three ways to bind client to server:

stdio (Standard Input/Output( The server runs as a subprocess of the client. Exchange JSON over stdin/stdout. 
- When? Local single-user servers (Claude Desktop, Claude Code).

- Pros: Simple, secure, no network needed. 
- Cons: No multi-user.

SSE (Server-Sent Events) Server runs over HTTP; client receives events via long-lived connection. 
- When? Remote servers, cloud apps. 
- Pros: Multi-client. 
- Cons: Network plumbing.

Streamable HTTP )the 2026 standard) Updated 2025: plain HTTP with streaming. 
- When? The preferred choice for new servers in 2026. 
- Pros: Works with every proxy, load balancer, CDN.

4.5 MCP Request Lifecycle ]TRACE: MCP client calling a tool on a Filesystem server[

─────────────────────────────────────────── ]1[ Client opens connection (stdio or HTTP) ]2[ Client → {"method": "initialize", ...} ]3[ Server → {"capabilities": {...}, "tools": ]...[} ]4[ Client → {"method": "tools/call", "params": {"name": "read_file", "arguments": {"path": "/etc/hosts"}}} ]5[ Server

reads → {"content":

]{"type":

"text", "text":

"127.0.0.1..."}[} ]6[ Client passes text to model as tool_result ]7[

Model decides next step ─────────────────────────────────────────── All of this happens behind the curtain. As a user you simply say "read /etc/hosts" and see the result.

4.6 A Simple MCP Server in 40 Lines We will build a server that does only one thing: tells time.

"""simplest_mcp_server.py — MCP server that returns from datetime import datetime from mcp.server.fastmcp import FastMCP

mcp = FastMCP("time_server")

@mcp.tool)(

def get_current_time(timezone: str = "UTC"( -> str: """Get current time in a specific timezone.

Args:

timezone: Timezone name )UTC, Asia/Aden, .. """

return f"Current time (}timezone{): }datetime.u @mcp.resource)"time://current") def current_time_resource)( -> str: """Resource returning current time as text.""" return datetime.utcnow)(.isoformat)(

@mcp.prompt)( def what_time_is_it)( -> str: """Template that prompts the model with a time

return "What is the current time in Riyadh time if __name__ == "__main__": mcp.run(transport="stdio") Explanation: 
- FastMCP is Anthropic's official Python SDK; cuts boilerplate. 
- @mcp.tool)( turns a function into an MCP tool. The docstring becomes the description. 
- @mcp.resource("time://current") defines a stable URI the client can read. 
- @mcp.prompt)( makes the function a prompt the client can invoke (like a slash command in Claude Code(. 
- mcp.run(transport="stdio") runs the server in stdio mode. Run this now: pip

install mcp, then python simplest_mcp_server.py. )You will see nothing — the server is waiting for a stdio connection. Chapter 5 teaches you to connect it to Claude Desktop.)

4.7 The MCP Ecosystem in 2026 Anthropic's Official Servers In 2026 Anthropic maintains ~15 official servers. The most important: 
- @modelcontextprotocol/serverfilesystem — read/write files. 
- @modelcontextprotocol/server-github — full GitHub interaction. 
- @modelcontextprotocol/server-slack — read/send Slack messages. 
- @modelcontextprotocol/server-postgres — SQL queries. 
- @modelcontextprotocol/server-googledrive — Google Drive. 
- @modelcontextprotocol/server-bravesearch — web search. 
- @modelcontextprotocol/server-puppeteer — browser automation.

Community Servers In 2026 there are 1500+ community servers on GitHub. See awesome-mcp-servers for a current list. Examples: WhatsApp

Business, Trello/Jira/Asana, Stripe/PayPal, MongoDB/Redis/ClickHouse, AWS/Azure/GCP-specific.

Important Security Note Many community servers are not security-audited. Before binding one to Claude Desktop: 1. Read the code. 2. Confirm a trusted author. 3. Run it in a sandbox/container first. 4. Inspect the permissions it requests. Chapter 10 covers this in depth.

4.8 Connecting Claude Desktop to an Existing Server To bind any MCP server, edit Claude Desktop's config: } "mcpServers": } "filesystem": } "command": "npx", "args": [ "-y", "@modelcontextprotocol/server-filesystem", "/Users/yourname/Documents" [ { { { You are asking Claude Desktop to run that command as a subprocess and grant access only to the Documents folder. Restart Claude Desktop and you will see it can read your files.

4.9 Building a Simple MCP Client in Python """simple_mcp_client.py — MCP client connected via

import asyncio from mcp import ClientSession, StdioServerParameter from mcp.client.stdio import stdio_client

async def main)(: server_params = StdioServerParameters( command="python", args=["simplest_mcp_server.py"[ (

async with stdio_client)server_params( as )read async with ClientSession)read, write) as se await session.initialize)( tools = await session.list_tools)(

print(f"Tools: }[t.name for t in tools.

result = await session.call_tool) "get_current_time", arguments=}"timezone": "Asia/Aden"{ )

print)f"Result: }result.content[0[.text if __name__ == "__main__": asyncio.run)main)(( What you'll see: Tools: ['get_current_time'[

Result: Current time (Asia/Aden(: 2026-04-28T18:30:

4.10 Architecture — MCP Cycle ┌──────────────────────┐ │ Claude (LLM)

│ │ - decides to call │ └───────┬──────────────┘ ↓ tool_use ┌──────────────────────┐

│ MCP Client │ │ )Claude Desktop)

│ └───────┬──────────────┘ ↓ JSON-RPC ╔═══════════╗ ║ stdio ║

← transport layer ╚═══════════╝ ↓ ┌──────────────────────┐ │

MCP Server │ │ - tools │ │ - resources │ │ - prompts │ └───────┬──────────────┘ ↓ ┌──────────────────────┐ │

external system │ │ (filesystem, DB, │ │ API, Slack...)

│ └──────────────────────┘ 4.11 Trace — Claude Desktop Uses Filesystem Server ]TRACE:

User asks Claude to organize a folder[ ─────────────────────────────────────────── ]User[ "Organize ~/Downloads by file type" ]Claude detects the bound filesystem server[ ]Claude[

Action:

list_directory(path="/home/fadhl/ Downloads"( ]Server[ Result: ]"report.pdf", "image.jpg", "code.py", ...[ ]Claude[ Thought: 47 files. Create dirs: pdfs, images, code. ]Claude[ Action: create_directory(path=".../pdfs") ]Server[ Result: success ]Claude[

Action:

move_file(source=".../report.pdf", destination=".../pdfs/") ]Server[ Result: success ... )continues for 47 files)

]Claude[ Final: "Organized 47 files into 3 folders."

─────────────────────────────────────────── 4.12 Chapter 4 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

3.10

## تمارين الفصل الثالث
 تمرين  25 — ★( 3.1دقيقة)

**الهدف:** تشغيل  minimal_agent.pyوفهم سجلّه.

**المهمّة:** انسخ الكود في  ،3.3شغّله مع  5أس لة رياضيّة مختلفة ،واحفظ ّ السجالت. الملفtraces_lab.md :

ي حساب المعيار السلوكي للنجاح - :الوكيل ال يحسب من رأسه أبدا ً (أ ّ ّ يمر عبر  - .)calculatorعدد الجوالت <=  6لك ّل سؤال- . ّ ا جابة النهائيّة صحيحة لك ّل سؤال. تمرين  30 — ★( 3.2دقيقة)

**الهدف:** إضافة كَشف التكرار.

**المهمّة:** عدّل  minimal_agent.pyليكتشف عندما يستدعي مرتين ،ويحقن رسالة تدفع الوكيل لتجريب الوكيل نفس ا داة بنفس ال ُح ّجة ّ نهج مختلف. الملفagent_v2.py : السلوكي للنجاح - :تجربة على ُ inputمص َّمم ليُسبّب التكرار: المعيار ّ ت ّكد ّ أن الوكيل يَخرج من الحلقة العبثيّة بعد محاولت َين. تمرين  75 — ★★( 3.3دقيقة)

**الهدف:** بناء وكيل بحث (المشروع ا ّول — .)Checkpoint 1

**المهمّة:** اكتب  research_agent.pyبثالث أدوات: ( web_searchيمكنك استخدام  Brave Search APIأو ،)Tavily

.final_answer ,read_urlاختبره على ثالثة أس لة عن اليمن (تاريخ ،اقتصاد ،ثقافة). الملفresearch_agent.py : مصدرين على ا ق ّل لك ّل سؤال السلوكي للنجاح - :الوكيل يقاطع المعيار َ ّ مرتين ب ُحجج مختلفة) - .ا جابة النهائيّة تذكر (يستدعي ّ web_search المصادر - .عدد الجوالت <=  8لك ّل سؤال - .التكلفة ا جماليّة < $0.10لك ّل سؤال. تمرين  120 — ★★★( 3.4دقيقة)

**الهدف:** نسخة كاملة من الوكيل مع ميزانيّة و.Logging

**المهمّة:** ادمج ك ّل ما سبق :حلقة  +كَشف تكرار  +ميزانيّة logging + ملف  .JSONLك ّل سطر  JSONيحتوي على thought ,turn إلى ّ (إن ُوجد),observation ,action ، .cumulative_costيجب أن يكون السج ّل قابالً للقراءة الحقا ً للتحليل. الملفtraces.jsonl + research_agent_v3.py : السلوكي للنجاح - :عند تشغيل الوكيل على  5أس لة ،تكون المعيار ّ ّ سجالت منفصلة - .ك ّل سج ّل كامل (ال حقول JSONLتحتوي ≥ 5

فارغة) cumulative_cost - .يَتزايد بشكل صحيح - .عند تجاوز الميزانيّة ،الوكيل يتوقّف بدالً من االنهيار.

3.11مختبر الفشل — الفصل الثالث مختبر الفشل A.3 السيناريو :زميلك في الفريق بنى وكيالً لإلجابة عن أس لة الجمهور. الوكيل يعمل مع ا س لة البسيطةّ ، لكن المستخدمين يشكون أنّه أحيانا ً يُقدّم إجابة تبدو منطقيّة لكنّها خاط ة كليّاً. السج ّل المرفق: [ :Thought ]Turn 1سأجيب مباشرةTurn[ . ("...")Action: final_answer ]1 مه ّمتك :اقرأ السج ّل .ما المشكلة؟ ما الذي يَجب أن تُعدِّله فيsystem .1 : promptللوكيل؟  .2تعريف أداة final_answer؟  .3حلقة الكود نفسها؟

ما يجب أن تكتشفه :الوكيل يستدعي  final_answerبدون أن ي أداة بحث .نحتاج إلى سياسة استدعاء" :ال ت َستدعي يَستدعي أ ّ مرتين على ا ق ّل" (أو final_answerقبل أن تستدعي ّ web_search ُبرر ا جابة بدون بحث). ت َكتب فعالً  Thoughtي ّ

3.12تقييم ذاتي 
- [ ] ستطيع كتابة حلقة الوكيل من الصفر بدون مرجع. 
- [ ] عرف الفروق بين اإلنهاء الصلب والناعم وبالميزانيّة. 
- [ ] ستطيع قراءة سج ّل فاشل واقتراح إصالح. 
- [ ] ستطيع تطبيق كَشف التكرار على وكيل قائم.

3.13إلى الفصل القادم نت اآلن قادر على بناء وكيل بسيطّ . لكن هذه ليست الطريقة التي تُأبنى بها الوكالء في  2026اإلنتاجيّة .السوق اليوم يستخدم بروتوكوالً مو ّحدا ً لربط النماذج باألدوات .MCP — Model Context Protocol :سنفهمه ونبني خادمنا األول في الفصل الرابع. ّ

الفصل الرابع :بروتوكول  — MCPلماذا أصبح المعيار ع َها ۚ ﴿ َو َما ِمن دَابَّ ٍة ِفي ا ْ َ ْر ِ علَى َّ ِ ِر ْزقُ َها َويَ ْعلَ ُم ُم ْستَقَ َّرهَا َو ُم ْست َْودَ َ ض ِإ َّال َ ين ﴾ ُك ٌّل فِي ِكت َا ٍ ب ُّمبِ ٍ [هود]6 :

بنظام مو ّحد .وفي عالم الوكالء ،البروتوكول ك ّل شيء في كتاب مبين — ي ٍ المو ّحد هو ما يفصل الفوضى عن النظام.

4.1المشكلة قبل MCP في الفترة  ،2024–2023ك ّل إطار عمل عاد اختراع العجلة LangChain .له طريقة لربط األدوات LlamaIndex .له طريقة خرى CrewAI .ثالثة. AutoGenرابعة .ك ّل شركة كبرى ( )Anthropic، OpenAI، Googleلها صة. سفنها الخا ّ

النتيجة: 
- خادم  Slackللوكالء يجب ن يُأعاد كتابته في ك ّل إطار عمل. 
- خادم نظام الملفّات آخر ،خادم  GitHubآخر ،وهكذا. مطور يبني خادما ً ممتازا ً لـ  LangChainال يستطيع مستخدم AutoGen 
- ّ االستفادة منه. المرات. 
- المهندسون يُأعيدون كتابة الكود نفسه عشرات ّ في نوفمبر  ،2024علنت  Anthropicعن Model Context Protocol ي لهذا .وتبنّتها بسرعة ( OpenAIمارس  )2025و( Googleيونيو كح ٍّل جذر ّ )2025و( Microsoftسبتمبر  .)2025بحلول  ،2026صبح  MCPمعيارا ً صناعيّا ً لربط النماذج اللغويّة باألدوات الخارجيّة.

4.2الفلسفة وراء MCP ثالث مبادئ تصميميّة: .1الفصل بين العميل والخادم :النموذج (العميل) ال يعرف كيف يَعمل الخادم. ي نموذج يستخدمه. الخادم ال يعرف ّ قياسي :ك ّل خادم يَتكلّم نفس "لغة" .JSON-RPC 2.0 .2بروتوكول ّ .3ثالثة أنواع من الموارد فحسب( Tools :ينفّذها النموذج)Resources ، (يقرؤها النموذج)( Prompts ،ت ُأ َم َّرر للمستخدم).

ي MCP :هو  HTTPللوكالء .كما ّن  HTTPو ّحد كيفيّة تواصل النموذج الذهن ّ المتصفّحات مع الخوادم ،يو ّحد  MCPكيفيّة تواصل الوكالء مع األدوات.

4.3العناصر األساسيّة الثالثة — Toolsما يستدعيه النموذج ُأقرر متى يستدعيها. داة هي دالّة قابلة لالستدعاء .النموذج ي ّ مثلة,query_database ,send_email : .create_github_issue

— Resourcesما يقرأه النموذج عرف بـ .URI موارد هي قطع من البيانات يَقرؤها النموذج (ال ينفّذها) .ت ُأ َّ مثلة,file:///home/user/project/README.md : .slack://channel/general ,db://users/12345

مرر للمستخدم — Promptsما يُ َّ قوالب  promptsجاهزة يستطيع المستخدم استدعاؤها بأمر صريح .مفيدة لتقديم ُ workflowsأمعَدّة ُأمسبَقاً.

مثال code_review prompt :في خادم  GitHubيأخذ رقم  PRويولّد رسالة طلب مراجعة كاملة.

4.4طبقة النقل ()Transport Layer ثالث طرق لتوصيل العميل بالخادم:

(stdio )Standard Input/Output الخادم يعمل كعمليّة فرعيّة ( )subprocessللعميل .يَتبادالن رسائل  JSONعبر .stdin/stdout 
- متى تستخدمه؟ خوادم محلّيّة لمستخدم واحد (،Claude Desktop .)Claude Code 
- المميّزات :بسيط ،آمن ،ال يحتاج شبكة. 
- العيوب :ال يدعم المستخدمين المتعدّدين.

(SSE )Server-Sent Events الخادم يعمل عبر  ،HTTPوالعميل يَستقبل األحداث عبر اتصال طويل األمد. 
- متى تستخدمه؟ خوادم بعيدة ،تطبيقات سحابيّة. 
- المميّزات :يَدعم عدّة عمالء.

- العيوب :يحتاج بنية شبكة.

— Streamable HTTP( HTTPمعيار )2026 ي مع .streaming نسخة محدَّثة في  2025ت َستخدم  HTTPعاد ّ 
- متى تستخدمه؟ الخيار المفضَّل للخوادم الجديدة في .2026 
- المميّزات :متوافق مع ك ّل .proxy، load balancer، CDN

4.5دورة حياة طلب MCP [ :TRACEعميل  MCPيستدعي داة على خادم ]Filesystem

─────────────────────────────────────────── [ ]1العميل يَفتح االتصال بالخادم ( stdioو  ]2[ )HTTPالعميل يُأرسل: }" ]3[ {{...} :"method": "initialize", "paramsالخادم يَردّ: }" ]4[ {]...[ :"capabilities": {...}, "toolsالعميل يُأرسل:"method"} : ":"tools/call", "params": {"name": "read_file", "arguments الملف ويردّ:"content"} : }" ]5[ {{{"path": "/etc/hostsالخادم يقر ّ النص إلى ُأمرر ّ [}" ]6[ {]{"...type": "text", "text": "127.0.0.1العميل ي ّ يقرر الخطوة التالية النموذج كـ [ tool_result ]7النموذج ّ

─────────────────────────────────────────── ك ّل هذا يحدث خلف الكواليس .كمستخدم ،نت تكتب فقط" :اقر "etc/hosts/ وت َرى النتيجة.

4.6خادم  MCPبسيط في  40سطرا ً سنبني خادما ً ال يفعل شيئا ً سوى تذكير الوقت .هذا بسط مثال ممكن.

""" — simplest_mcp_server.pyخادم ُ MCPأ يعيد التاريخ و from datetime import datetime from mcp.server.fastmcp import FastMCP

#أنشئ تطبيق  MCPباسم ""time_server ("mcp = FastMCP)"time_server

@)(mcp.tool :def get_current_time)timezone: str = "UTC"( -> str ّنة. ّة معي """احصل على الوقت الحاليّ في منطقة زمني :Args

ّة (C, Asia/Aden :timezoneاسم المنطقة الزمني """ zoneinfo  أوpytz  هنا تطبيق# )}timezone{(: }datetime.utcnow)(.isoformat)({Z

mcp.resource)"time://current"(@ :def current_time_resource)( -> str """مورد ُأ """.ّيعيد الوقت الحاليّ كنص )(return datetime.utcnow)(.isoformat

)(mcp.prompt@ :def what_time_is_it)( -> str َي ّ """قالب ُأ """.ِّر النموذج بسؤال الوقت ذك " "ما الوقت الحاليّ في توقيت الرياض؟return :"__if __name__ == "__main mcp.run)transport="stdio"( :شرح بالعربية يَختصر.Anthropic ي من ّ  الرسمSDK Python  هوFastMCP 
- .boilerplate الكثير من

ُأحول الدالّة إلى داة  .MCPالـ  docstringيصبح 
- @ )(mcp.toolي ّ descriptionتلقائيّاً. ُأعرف URI 
- @(" mcp.resource)"time://currentي ّ ثابتا ً يُأمكن للعميل قراءته. 
- @ )(mcp.promptيَجعل الدالّة  promptقابالً لالستدعاء من العميل (مثل مر سالش في .)Claude Code 
- (" mcp.run)transport="stdioيُأشغّل الخادم في وضع .stdio شغّل هذا اآلن :ستحتاج إلى  pip install mcpث ّم: python simplest_mcp_server.py (لن ترى شيئا ً — الخادم ينتظر اتصاالً عبر  .stdioالفصل الخامس سيُأعلّمك كيف ت َربطه بـ ).Claude Desktop

2026  فيMCP  منظومة4.7 Anthropic الخوادم الرسميّة من : األه ّم.ً خادما ً رسميّا15~  بـAnthropic  تحتفظ2026 في -modelcontextprotocol/server@ 
- . — قراءة وكتابة ملفّاتfilesystem — modelcontextprotocol/server-github@ 
- .GitHub تفاعل كامل مع — modelcontextprotocol/server-slack@ 
- .Slack قراءة وإرسال رسائل modelcontextprotocol/server-postgres@ 
- .SQL — استعالمات -modelcontextprotocol/server-google@ 
- .Google Drive — drive -modelcontextprotocol/server-brave@ 
- . — بحث ويبsearch modelcontextprotocol/server-puppeteer@ 
- .ي ّ — متصفّح آل

خوادم المجتمع ي في  .GitHubاتجه إلى في  2026يوجد كثر من  1500خادم مجتمع ّ awesome-mcp-serversلقائمة محدَّثة .بعض األمثلة: 
- خادم .WhatsApp Business API 
- خادم .Trello/Jira/Asana 
- خادم  Stripe/PayPalللمدفوعات. 
- خادم .MongoDB/Redis/ClickHouse صة بـ .AWS, Azure, GCP 
- خوادم خا ّ

أمني مه ّم تنبيه ّ كثير من خوادم المجتمع غير ُمدقَّقة أمنيّا ً .قبل ن ت َربط خادما ً مجتمعيّا ً بـ Claude :Desktop .1اقر الكود. .2تأ ّكد من المؤلّف الموثوق. .3شغّله ّوالً في .sandbox/container .4تَفَ َّحص األذونات التي يطلبها. صل ذلك في الفصل العاشر. سنُأف ّ

بخادم موجودClaude Desktop  ربط4.8 :ملف اإلعدادات ّ ضف إلى ِّ َ ،Claude Desktop  بـMCP ي خادم ّ لربط { { :"mcpServers" { :"filesystem" ,"command": "npx" [ :"args" ,"y-" ,"modelcontextprotocol/server-filesystem@" "Users/yourname/Documents/" [ } } } ،subprocess  ن يُأشغّل هذا األمر كـClaude Desktop  نت ت َطلب من:شرح Claude  عد تشغيل. فقطDocuments و ن يُأتا َح له الوصول إلى مجلّد . وست َرى نّه يستطيع اآلن قراءة ملفّاتك،Desktop

Python  بسيط فيMCP  بناء عميل4.9 :الخاص لربط الخادم ببرنامجك ّ

َ MCP  — عميلsimple_mcp_client.py""" stdio ّصل بخادم يت import asyncio

rom mcp import ClientSession, StdioServerParameters from mcp.client.stdio import stdio_client

:)(async def main (server_params = StdioServerParameters ,"command="python args=["simplest_mcp_server.py"[ )

th stdio_client)server_params( as )read, write( with ClientSession)read, write( as session )(await session.initialize

قائمة األدوات# )(tools = await session.list_tools for t in tools.tools[{ :"األدواتf(print

استدعاء أداة# (result = await session.call_tool ,"get_current_time"

arguments=}"timezone": "Asia/Aden"{ )

esult.content[0[.text{ :"النتيجةf(print :"__if __name__ == "__main asyncio.run)main)(( :ما الذي ستراه ['get_current_time'[ :األدوات

ent time )Asia/Aden(: 2026-04-27T18:30:00Z :النتيجة ّ  مخ4.10 MCP معماري — دورة طط ّ ┐──────────────────────┌ │

Claude )LLM(

│ ّر استدعاء يقر- │ │ ┘──────────────┬───────└ tool_use ↓ ┐──────────────────────┌ │

MCP Client │ │ )Claude Desktop(

│ ┘──────────────┬───────└ JSON-RPC ↓ ╗═══════════╔ ← طبقة النقل

║ stdio ║ ╝═══════════╚ ↓ ┐──────────────────────┌ │ MCP Server

│ │ tools - │ │ resources - │ │ prompts - │ ┘──────────────┬───────└ ↓ ┐──────────────────────┌ │

ّنظام خارجي │ │ ,filesystem, DB(

│ │ )...API, Slack │ ┘──────────────────────└ يَستخدمClaude Desktop —  سج ّل تنفيذ4.11 Filesystem خادم ] ت َنظيم مجلَّدClaude  المستخدم يَطلب من:TRACE[

─────────────────────────────────────────── ّ ِّ ][المستخدم " حسب النوعDownloads/~ "نظم ملفّاتي في ] المربوطfilesystem  يكتشف خادمClaude Desktop[ /Action: list_directory)path="/home/fadhl ]Claude[ ,"Downloads"( ]Server[ Result: ]"report.pdf", "image.jpg ]... ,"code.py" .pdfs, images, code : سأُأنشئ مجلّدات.ً ملفّاThought: 47 ]Claude[ /Action: create_directory)path="/home/fadhl ]Claude[ Downloads/pdfs"( ]Server[ Result: success

/Action: create_directory)path="/home/fadhl ]Claude[ Downloads/images"( ]Server[ Result: success /Action: move_file)source="/home/fadhl/Downloads ]Claude[ )"/report.pdf", destination="/home/fadhl/Downloads/pdfs Result: success ]Server[ )ً ملفّا47 (يستمر لـ ... ّ ّ :Final ]Claude[ ". مجلّدات3  ملفّا ً في47 "نظمت

───────────────────────────────────────────

</div>

---

[← Ch 2](chapter-02.md) · [Home](README.md) · [Ch 4 →](chapter-04.md)
{% endraw %}
