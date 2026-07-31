# الفصل الخامس · Chapter 5

{% raw %}

**بناء أوّل خادم MCP من الصفر**  
*Building Your First MCP Server*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 5.1 (★) — 30 min
( — Run the second project locally Install the server, run via mcp-inspector, verify all six tools work with manual inputs. Success criteria: every tool runs without error. 

### Exercise 5.2 (★) — 35 min
) — Bind server to Claude Desktop

Add server to Claude Desktop. Create 3 tasks, update one's status, delete another — all via natural conversation.

Success criteria:

~/.task_mcp/ tasks.json actually updates after each operation; listing returns the correct list. 

### Exercise 5.3 (★★) — 70 min
( — Advanced search Modify the server to support advanced search: substring on title and description, filter by priority and status, sort by created_at. File: task_mcp/ server.py (modified) Success criteria: can search "all high-priority pending tasks older than a week"; correct results matching inputs; reasonable performance for 1000 tasks. 

### Exercise 5.4 (★★★) — 130 min
) — MCP server for a personal domain Pick a domain from your life )kitchen — recipes; library — books read; projects — list of GitHub repos...). Design 5 tools + 1 resource + 1 prompt. Write the

server. Test with mcp-inspector. Bind to Claude Desktop. Files: complete >domain<_mcp_server/. Success criteria: server runs error-free; five tools welldocumented; storage persists across runs; in 3 test conversations, Claude calls tools correctly.

5.16 Project 2 Checkpoint By end of this chapter you should have: 
- ✅ MCP server working in mcp-inspector. 
- ✅ Server bound to Claude Desktop. 
- ✅ Six tools + resource + prompt. 
- ✅ JSON persistence. 
- ✅ Graceful error handling. Suggested commit: git add .

git commit -m "feat: initial task_mcp_server with 6 5.17 Self-Assessment 
- [ ] I can write a 50-line MCP server without reference. 
- [ ] I know why I cannot use print)( in a stdio server. 
- [ ] I can bind my server to Claude Desktop, Claude Code, and a Python client. 
- [ ] I handle errors by returning JSON, not by raising exceptions.

5.18 To the Next Chapter You are now an MCP-server builder. In Chapter 6 we look at the ecosystem of ready-made servers — the 1500+ available in 2026 — how to choose, compose, and solve "tool overload" when binding 50 tools at once.

Chapter 6: Ready-Made MCP Servers and How to Compose Them ﴿ O mankind, indeed We have created you from male and female and made you peoples and tribes that you may know one another. ﴾ [Al-Hujurat: 13]

In software, mutual recognition between servers — through a shared protocol — is what makes composition possible.

6.1 The MCP Ecosystem in 2026 Earlier we saw some official servers. Now expand: 
- About 1500 community servers on GitHub. 
- 15 official Anthropic servers.

- Dozens of commercial servers from major SaaS (Slack, Notion, Asana, Linear, GitHub, Stripe, Google). Today's developer has no excuse to write a Slack server from scratch — it exists, tested, optimized.

6.2 Filesystem Server — Details and Security The most popular MCP server, and the most dangerous.

What It Does read_file, write_file, create_directory, list_directory,

delete_file, move_file, search_files.

The Security Model The server takes a folder (or several) at startup and refuses any operation outside:

} "command": "npx", "args": [ "-y", "@modelcontextprotocol/server-filesystem", "/Users/fadhl/Documents/projects", "/Users/fadhl/Downloads" [ { The server cannot touch /Users/fadhl/Desktop or / etc/. Hard separation at the protocol level, not relying on the system prompt.

Golden Rule Do not give filesystem server access to the entire home directory (~). Many do it; it is a catastrophic mistake. Pick a project folder.

6.3 GitHub Server } "command": "npx", "args": ["-y", "@modelcontextprotocol/server-gith

"env": }"GITHUB_PERSONAL_ACCESS_TOKEN": "$}GITHUB { Capabilities: read repos (read_file, list_directory(; manage issues )create_issue, comment_on_issue); manage PRs; search. Permissions warning: the token defines what the server can do. Do not use an admin token. Use a fine-grained PAT with specific scopes only.

6.4 Postgres Server } "command": "npx", "args": ["-y", "@modelcontextprotocol/server-post

"postgresql://user:pass@localhost:5432/m { Important: read-only by default. No INSERT/UPDATE/ DELETE. Intentional design. For writes you need a custom server with broader permissions, plus a permission layer (Chapter 10) that asks before each write.

6.5 Web Search Servers Server Pricing Quality Notes Brave free +

Search paid Tavily paid excellent designed for agents Exa paid

excellent semantic search Perplexity paid excellent combines search + answer

good simple API, generous free tier Recommended for new learners: Brave Search.

6.6 SaaS Commercial Servers Slack Read channels; send messages; search history; manage DMs.

Gmail Read messages; send (with permission layer!); manage labels.

Google Drive Read documents; search; create new documents.

Notion Read pages; create and edit; search workspace.

6.7 Composing Several Servers in One Agent } "mcpServers": } "filesystem": }"command": "npx",

"args": ["-y", "@modelcontextprotocol/serve "/Users/fadhl/projects/research"[{ "github": }"command": "npx",

"args": ["-y", "@modelcontextprotocol/serve "env": }"GITHUB_PERSONAL_ACCESS_TOKEN": "$} "brave_search": }"command": "npx",

"args": ["-y", "@modelcontextprotocol/serve "env": }"BRAVE_API_KEY": "$}BRAVE_KEY{"{{, "task_manager": }"command": "python",

"args": ["/Users/fadhl/code/task_mcp/src/ta "postgres": }"command": "npx",

"args": ["-y", "@modelcontextprotocol/serve "postgresql://localhost:5432/resea

{ { Now Claude has ~30 tools across 5 servers.

6.8 The "Tool Overload" Problem With 30+ tools, problems start: 1. Wrong selection: uses web_search when local context suffices. 2. Cost rises: every tool adds ~50 tokens to the system prompt. 3. Latency rises: slower decisions. 4. Tool hallucination: invents non-existent tools.

Solutions Solution 1 — Selective enablement: Make some servers available only in some contexts. In Claude Desktop you can disable a server with one click. In your code, pass a filtered tools list per call.

Solution 2 — Routing: Use a small model (Haiku( to decide "which server does this question need?" Then pass it to an agent with fewer tools. def route)user_query(:

response = haiku.classify)user_query, ["github" return response.servers[:2[ Solution 3 — Hierarchical: A higher-level agent picks a "specialist agent" by task type. Each specialist has few tools.

6.9 Project 1 (Checkpoint 2): Research Agent with MCP Update research_agent.py )from Chapter 3) to use MCP servers instead of local tools. """research_agent_v2.py — research agent connected

import asyncio from anthropic import Anthropic from mcp import ClientSession, StdioServerParameter

from mcp.client.stdio import stdio_client from contextlib import AsyncExitStack

class MultiMCPAgent: def __init__(self, model="claude-sonnet-4-6"): self.client = Anthropic)( self.model = model self.sessions = }{ self.all_tools = [[

async def connect(self, name, params, stack):

read, write = await stack.enter_async_conte session = await stack.enter_async_context)C await session.initialize)( self.sessions[name[ = session tools = )await session.list_tools)((.tools for t in tools: self.all_tools.append(} "name": f"}name{__}t.name{", "description": t.description, "input_schema": t.inputSchema,

"_server": name, "_real_name": t.name {(

async def run)self, user_message, max_turns=10) anthropic_tools = [

}k: v for k, v in t.items)( if not k.st for t in self.all_tools [

messages = [}"role": "user", "content": use for turn in range(max_turns(:

response = self.client.messages.create) model=self.model, max_tokens=2048,

tools=anthropic_tools, messages=mes )

messages.append)}"role": "assistant", " if response.stop_reason != "tool_use": return response.content[0[.text tool_results = [[ for block in response.content: if block.type == "tool_use":

server_name, real_name = block.

session = self.sessions[server_ result = await session.call_too

real_name, arguments=block. ( tool_results.append(} "type": "tool_result", "tool_use_id": block.id,

"content": result.content[0 {)

messages.append)}"role": "user", "conte return None async def main)(: agent = MultiMCPAgent)( async with AsyncExitStack)( as stack:

await agent.connect("filesystem", StdioServ command="npx", args=["-y", "@modelcontextprotocol/serv (, stack(

await agent.connect)"brave", StdioServerPar command="npx", args=["-y", "@modelcontextprotocol/serv env=}"BRAVE_API_KEY": "..."{ (, stack(

await agent.connect)"github", StdioServerPa command="npx", args=["-y", "@modelcontextprotocol/serv

env=}"GITHUB_PERSONAL_ACCESS_TOKEN": ". (, stack( answer = await agent.run)

"Search for an Arabic-language Python R "If you find three references, save a s "research/rag_arabic.md" ( print)answer)

asyncio.run)main)(( The agent connects to three servers in one session. Tools are prefixed >server>__>tool> to avoid collisions.

6.10 Trace — Agent with 3 Servers ]TRACE:

research_agent_v2 — Arabic RAG library[ ─────────────────────────────────────────── ]Turn 1[ Action: brave__brave_web_search(query="Python RAG Arabic library"( Observation: 5 results: arabicpy/ragar, ... ]Turn

2[ Action:

github__search_repositories(query="rag arabic language", language="python") Observation: 12 repos found... ]Turn 3[ Action: github__get_repository(owner="arabicpy", repo="rag-ar")

Observation:

{description, stars, last_commit, ...} ]Turn 4[ Action: github__get_repository(...) Observation: ... ]Turn 5[ Action: github__get_repository(...) Observation: ... ]Turn 6[ Thought: 3 good references. I'll write the summary. Action:

filesystem__write_file(

path="/tmp/research/ rag_arabic.md", content="# Arabic RAG\n\n## arabicpy/ragar\n..." ) Observation: success ]Turn 7[ Final: "Saved summary covering arabicpy/rag-ar )1.2k stars)..."

─────────────────────────────────────────── 6.11 Failure Trace — Tool Overload ]TRACE:

agent confused by tools[ ─────────────────────────────────────────── ]User[ "What time is it?" ]Turn 1[ Thought: easy. But I have web_search and github_search and slack_search and read_file... which fits? Action:

filesystem__read_file(path="/etc/timezone"(

Observation: ERROR: Permission denied ]Turn 2[ Action: brave__brave_web_search(query="current time") Observation: "Current time depends on timezone..." ]Turn 3[ Action: github__search_code)query="datetime now") Observation: 1.2M results

]Turn 4[ Thought: I am lost. No time tool. Final: "I cannot determine

the time."

─────────────────────────────────────────── Diagnosis: the agent had no get_time tool, and instead of saying so directly, used inappropriate tools. Lesson: do not assume many tools = enough tools. Verify the tools needed for your task exist.

6.12 Architecture — Server Composition ┌──────────────────────┐ │

Agent (LLM Loop)

│ │ 30+ tools │ └──┬─────┬─────┬─────┬─┘ │ │ ┌───────────┘ ┌──┘

↓ ↓ │ │ └──┐ └─────────┐ ↓ ↓ ┌─────────┐ ┌──────────┐ ┌──────────┐ ┌─────────

│filesys │ github │ │ │ brave │ │ task_mgr │ stdio │ └────┬────┘

│ stdio │ │ stdio └─────┬────┘ └────┬─────┘ └────┬──── ↓ /tmp/...

│ │ stdio ↓ GitHub API ↓ Brave API 6.13 Chapter 6 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

5.15

## تمارين الفصل الخامس
 تمرين  30 — ★( 5.1دقيقة)

**الهدف:** ت َشغيل المشروع الثاني على جهازك.

**المهمّة:** ثبّت الخادم ،شغّله عبر  ،mcp-inspectorت ّكد ّ أن ك ّل ّ الست ت َعمل ب ُمدخالت يدويّة. ا دوات السلوكي للنجاح :ك ّل أداة ت َنفّذ بدون خط . المعيار ّ تمرين  35 — ★( 5.2دقيقة)

**الهدف:** ربط الخادم بـ .Claude Desktop ضف الخادم إلى  .Claude Desktopأنشئ  3مها ّم ،حدّث حالة

**المهمّة:** أ َ ِ واحدة ،احذف أخرى — ك ّل ذلك عبر محادثة طبيعيّة. الملف ~/task_mcp./ السلوكي للنجاح- : المعيار ّ ّ عرض المها ّم يُظهر tasks.jsonيَتحدّث فعالً بعد ك ّل عمليّةَ - . القائمة الصحيحة. تمرين  70 — ★★( 5.3دقيقة)

**الهدف:** إضافة أداة  search_tasksمتقدّمة. ي في العنوان والوصف، المه ّمةَ : عدِّل الخادم ليَدعم بحثا ً متقدّماً :بحث جزئ ّ فلترة بـ  priorityو ،statusترتيب حسب تاريخ ا نشاء. الملفُ ( task_mcp/server.py :معدَّل)

السلوكي للنجاح - :ت َستطيع البحث" :جميع المها ّم ذات ا ولويّة المعيار ّ العالية المعلّقة منذ أكثر من أسبوع" - .النتائج صحيحة وت َتطابق مع ال ُمدخالت - .أداء جيّد لـ  1000مه ّمة. تمرين  130 — ★★★( 5.4دقيقة) ي من اختيارك.

**الهدف:** خادم  MCPلمجال شخص ّ

**المهمّة:** اختر مجاالً من حياتك ( َمطبخ — َوصفات؛ مكتبة — كتب ص ِ ّمم  5أدوات  +موردا ً قرأتها؛ مشاريع — قائمة مشاريع َ .)...GitHub واحدا ً  prompt +واحد .اكتب الخادم .اختبره بـ -mcp .inspectorاربطه بـ .Claude Desktop الملفات /domain<_mcp_server< :كامالً. السلوكي للنجاح - :الخادم يَعمل بدون أخطاء - .ا دوات الخمس المعيار ّ صل لك ّل أداة)َ - .م ّ ستمر بين َموثَّقة جيّدا ً (ُ descriptionمف َّ ّ خزن البيانات يَ الت َشغيالت - .في  3محادثات اختبار Claude ،استدعى ا دوات بشكل صحيح.

Checkpoint 5.16للمشروع الثاني في نهاية هذا الفصل ،يَجب ن يكون لديك: 
- ✅ خادم  MCPيَعمل في .mcp-inspector 
- ✅ الخادم َمربوط بـ .Claude Desktop 
- ✅ ّ ست دوات  +مورد .prompt + 
- ✅  persistenceعلى .JSON 
- ✅ معالجة خطاء ناقة. اقتراح :commit . git add

tial task_mcp_server with 6 tools, JSON persistence 5.17تقييم ذاتي 
- [ ] ستطيع كتابة خادم  MCPمن  50سطرا ً بدون مرجع. 
- [ ] عرف لماذا ال ستخدم  )(printفي خادم .stdio 
- [ ] ستطيع ربط خادمي بـ  Claude Desktopو Claude Codeوعميل .Python 
- [ ] تعامل مع األخطاء بإعادة  JSONبدالً من رمي .exceptions

5.18إلى الفصل القادم نت اآلن صانع خوادم  .MCPفي الفصل السادس سنَنظر إلى منظومة الخوادم الجاهزة — الـ  +1500خادم المتاحة في  — 2026وكيف نَختار ،نَدمج ،ونَح ّل مشكلة "ت َعدّد األدوات" التي ت َصيب وكال َءنا حين نَربطهم بـ  50داة في وقت واحد.

الفصل السادس :خوادم  MCPالجاهزة وتَركيبها اس ِإنَّا َخلَ ْقنَا ُكم ِ ّمن ذَك ٍَر َوأُنث َ ٰى َو َجعَ ْلنَا ُك ْم ُ ارفُوا ﴾ ﴿ يَا أَيُّ َها النَّ ُ شعُوبًا َوقَبَائِ َل ِلتَعَ َ [الحجرات]13 :

ُأفرق .وفي عالم البرمجيّات، الت َعارف بين الشعوب نزلَه هللا سبحانه ليَجمع ال لي ّ ت َعارف الخوادم على بعضها — عبر بروتوكول مشترك — هو الذي يَجعل الت َركيب ممكناً.

6.1منظومة  MCPفي 2026 سع النظر: َعرفنا على بعض خوادم  MCPالرسميّة .اآلن لنُأو ِّ ّ في الفصل الرابع ت ّ مجتمعي على .GitHub 
- حوالي  1500خادم ّ 
- 15خادما ً رسميّا ً من .Anthropic 
- عشرات الخوادم التجاريّة من شركات  SaaSكبرى (،Slack، Notion .)Asana، Linear، GitHub، Stripe، Google

المطور اليوم عذر في كتابة خادم  Slackمن الصفر — هو موجود، ليس لدى ّ ِّ ُأمختبَر ،و ُأمحسَّن.

6.2خادم  — Filesystemالتفاصيل واألمن كثر خوادم  MCPشيوعاً ،ولكن األكثر خطرا ً.

ما يَفعله ملف. 
- ( — read_file)pathقراءة ّ ملف. 
- ( — write_file)path, contentكتابة ّ 
- ( — list_directory)pathقائمة الملفّات. 
- ( — create_directory)pathإنشاء ُأمجلَّد. 
- ( — delete_file)pathحذف! 
- ( — move_file)source, destنقل/إعادة ت َسمية. 
- ( — search_files)path, patternبحث.

األمني النموذج ّ ي عمليّة خارج هذا الخادم يَأخذ ُمجلَّدا ً واحدا ً (أو أكثر) عند بدء الت َشغيل ،ويَرفض ّ ال ُأمجلَّد:

{ ","command": "npx "[ :"args ","y- "@,"modelcontextprotocol/server-filesystem ","Users/fadhl/Documents/projects/ ""Users/fadhl/Downloads/ [ } في هذا المثال ،الخادم ال يَستطيع لمس Users/fadhl/Desktop/ و  ./etc/هذا فصل قَ سري على مستوى البروتوكول ،ال اعتماد على الـ ّ .system prompt

قاعدة ذهبيّة عط خادم  filesystemالوصول إلى ُمجلَّد المنزل (~) كامالً .كثير من الناس ال ت ُ ِ ي .حدِّّد ُأمجلَّد المشروع فقط. يَفعلونها وهي خطأ كارث ّ

GitHub  خادم6.3 { ,"command": "npx"

": ["-y", "@modelcontextprotocol/server-github"[" { :"env"

ITHUB_PERSONAL_ACCESS_TOKEN": "$}GITHUB_TOKEN{" } } القدرات الرئيسيّة .list_directory ,read_file :
- قراءة المستودعات ,comment_on_issue ,create_issue :Issues 
- إدارة .close_issue .add_review ,create_pull_request :PRs 
- إدارة .search_repositories ,search_code :
- البحث

تنبيه األذونات لهtoken  ال تَستخدم. الذي تُأعطيه للخادم يَحدّد ما يَستطيع فعلهtoken الـ : بصالحيّات محدّدةFine-grained PAT  نشئ.admin صالحيّات .) (إن ردت ت َعديل الكودContents: Read & Write 
- .)Issues  (إن ردت إدارةIssues: Read & Write 
- .)PRs  (إن ردتPull Requests: Read & Write 
- Postgres  خادم6.4 { ,"command": "npx"

": ["-y", "@modelcontextprotocol/server-postgres"

tgresql://user:pass@localhost:5432/mydb" } read-only mode :ًمه ّم ج ّدا ال تستطيع األدوات.ي في وضع القراءة فقط ّ  الرسمPostgres  خادم،ًافتراضيّا . هذا ت َصميم متع َّمد.INSERT/UPDATE/DELETE ت َنفيذ

إن ردت كتابة ،تحتاج إلى: صص بأذونات وسع. .1خادم مخ َّ .2و طبقة إذن (الفصل العاشر) تُأسأل قبل ك ّل كتابة.

6.5خوادم البحث في الويب في  2026ثالثة خيارات شائعة: الخادم السعر

الجودة المالحظات ي  +مدفوع جيّد Brave Searchمجان ّ سخيّة APIبسيط ،طبقة م ّجانيّة َ

Tavily مدفوع ص َّمم خصيصا ً للوكالء ممتاز ُأم َ Exa مدفوع ي ممتاز بحث دالل ّ

Perplexity مدفوع ممتاز يَجمع البحث مع اإلجابة ي). اختياري للمتعلّمين الجدد( Brave Search :م ّجان ّ

6.6خوادم  SaaSالتجاريّة Slack 
- قراءة قنوات.

.
- إرسال رسائل .
- البحث في التاريخ .DMs 
- إدارة { ,"command": "npx"

s": ["-y", "@modelcontextprotocol/server-slack"[" { :"env" ,"SLACK_BOT_TOKEN": "$}SLACK_TOKEN{" "SLACK_TEAM_ID": "$}SLACK_TEAM{" } }

Gmail .
- قراءة الرسائل .)!
- إرسال (مع طبقة إذن .labels 
- إدارة

Google Drive .
- قراءة المستندات .
- البحث .
- إنشاء مستندات جديدة

Notion .
- قراءة الصفحات .
- إنشاء وت َعديل .workspace 
- البحث في

تَركيب عدّة خوادم في وكيل واحد6.7 :Claude Desktop في { { :"mcpServers" { :"filesystem" ,"command": "npx"

y", "@modelcontextprotocol/server-filesystem" ["Users/fadhl/projects/research/" ,} { :"github" ,"command": "npx"

"-y", "@modelcontextprotocol/server-github"["

B_PERSONAL_ACCESS_TOKEN": "$}GITHUB_TOKEN{"{" ,} { :"brave_search" ,"command": "npx"

"@modelcontextprotocol/server-brave-search"[" env": }"BRAVE_API_KEY": "$}BRAVE_KEY{"{" ,} { :"task_manager" ,"command": "python"

fadhl/code/task_mcp/src/task_mcp/server.py"[" ,} { :"postgres" ,"command": "npx"

"-y", "@modelcontextprotocol/server-postgres"

ostgresql://localhost:5432/research" } } } . خوادم5  داة من30~  لديهClaude اآلن

6.8مشكلة "تَعدّد األدوات" ()Tool Overload مع  +30داة ،ت َبد مشاكل: ي .1النموذج يَختار خاطئاً :يَستدعي  web_searchبينما السياق المحلّ ّ كافٍ . .2زيادة التكلفة :ك ّل داة تُأضيف ~ 50توكنا ً للـ .system prompt .3زيادة الزمن :قرارات بطأ. .4هلوسة األدوات :يَخترع داة غير موجودة.

الحلول االنتقائي (:)Selective Enablement الح ّل  — 1التَفعيل ّ اِّجعل بعض الخوادم ُأمتاحة فقط في بعض السياقات .في  Claude Desktopيمكن الخاص ،ت َستطيع ت َمرير قائمة َ toolsمفلترة لك ّل إيقاف خادم بنقرة .في كودك ّ مكالمة. الح ّل  — 2التَوجيه (:)Routing ي خادم يحتاج إليه هذا السؤال؟" ث ّم استخدم نموذجا ً صغيرا ً ( )Haikuلتقرير " ّ مرر السؤال إلى وكيل بأدوات ق ّل. ّ

:def route)user_query( َ  نموذج صغير# ً أو اثنين ً واحدا يختار خادما

user_query, ["github", "filesystem", "search"[( return response.servers[:2[ :)Hierarchical( الهرمي — التَجميع3 الح ّل ّ صص لديه دوات ّ  ك ّل متخ.صصاً" حسب نوع المه ّمة ّ وكيل على يَختار "وكيالً متخ .قليلة

وكيل بحث:)Checkpoint 2( األول ّ  المشروع6.9 MCP بـ (من الفصل الثالث) ليَستخدم خوادمresearch_agent.py سنُأحدِّّث . بدالً من دوات محلّيّةMCP ِّل بثالث خوادم َص — وكيل بحث متresearch_agent_v2.py"""

import asyncio from anthropic import Anthropic rom mcp import ClientSession, StdioServerParameters from mcp.client.stdio import stdio_client

from contextlib import AsyncExitStack :class MultiMCPAgent :def __init__)self, model="claude-sonnet-4-6"( )(self.client = Anthropic self.model = model }{ = self.sessions [[ = self.all_tools

)self, name: str, params: StdioServerParameters :)stack: AsyncExitStack

k.enter_async_context)stdio_client)params((

r_async_context)ClientSession)read, write(( )(await session.initialize self.sessions[name[ = session

tools = )await session.list_tools)((.tools َّ ُأ# مسب :for t in tools {(self.all_tools.append ,"name": f"}name{__}t.name{" ,description": t.description"

,input_schema": t.inputSchema" ,server": name_" real_name": t.name_" )}

async def run)self, user_message, max_turns=10( ُأ# Anthropic ّر األدوات بصيغة نحض [ = anthropic_tools k, v in t.items)( if not k.startswith{ for t in self.all_tools [

[}"role": "user", "content": user_message{[ :for turn in range)max_turns(

(response = self.client.messages.create ,model=self.model ,max_tokens=2048 ,tools=anthropic_tools messages=messages )

sistant", "content": response.content{(

:"if response.stop_reason != "tool_use return response.content[0[.text عبر الخادم الصحيحtool_use ّ تنفيذ كل# [[ = tool_results :for block in response.content :"if block.type == "tool_use

ame = block.name.split)"__", 1(

on = self.sessions[server_name[ esult = await session.call_tool

name, arguments=block.input ) {(tool_results.append ,"type": "tool_result" ,tool_use_id": block.id"

t": result.content[0[.text" )} ole": "user", "content": tool_results{(

return None :)(async def main )(agent = MultiMCPAgent :async with AsyncExitStack)( as stack

connect)"filesystem", StdioServerParameters ,"command="npx @modelcontextprotocol/server-filesystem ["tmp/research/" )stack ,)

gent.connect)"brave", StdioServerParameters ,"command="npx elcontextprotocol/server-brave-search"[ env=}"BRAVE_API_KEY": "..."{ )stack ,)

ent.connect)"github", StdioServerParameters ,"command="npx "@modelcontextprotocol/server-github"[

}"GITHUB_PERSONAL_ACCESS_TOKEN": "..."{ )stack ,)

(answer = await agent.run باللغة الRAG  للـPython "ابحث عن مكتبة

َ  احفظ،ّة َ َجدت ثالث .md ً في تلخيصا مرجعي "إن و ) print)answer(

asyncio.run)main)(( األدوات ُأمسبَّقة بـ. الوكيل يَتَّصل بثالثة خوادم في نفس الجلسة:شرح .> لت َجنّب الت َصادمserver_name>__>tool_name>

خوادم3  سج ّل تنفيذ — وكيل بـ6.10 ] عربيّةRAG  — مكتبةTRACE: research_agent_v2[

─────────────────────────────────────────── Action: brave__brave_web_search)query="Python ]Turn 1[ -RAG Arabic library"( Observation: 5 results: arabicpy/rag ... ,ar

Action: github__search_repositories)query="rag ]Turn 2[ arabic language", language="python"( Observation: 12 repos ...found ,"Action: github__get_repository)owner="arabicpy ]Turn 3[ ,repo="rag-ar"( Observation: {description, stars {... ,last_commit ,"..."=Action: github__get_repository)owner ]Turn 4[ ... :repo="..."( Observation ... :Action: github__get_repository)...( Observation ]Turn 5[ :Action . سأكتب المل ّخص. َمرجعيّات جيّدةThought: 3 ]Turn 6[ ,"filesystem__write_file) path="/tmp/research/rag_arabic.md ) "...n\n## arabicpy/rag-ar\n\ العربيّةcontent="# RAG Observation: success "...arabicpy/rag-ar )1.2k stars(  "حفظت مل ّخصا ً يَشمل:Final ]Turn 7[

─────────────────────────────────────────── سج ّل فشل — تَعدّد األدوات6.11 ] داة50  مرتبك بينTRACE: agent[

─────────────────────────────────────────── "[المستخدم] "كم الساعة اآلن؟ github_search  وweb_search ي ّ  لكن لد. سؤال سهل:Thought ]Turn 1[ :Action ي منها نسب؟ ّ ...read_file  وslack_search و :filesystem__read_file)path="/etc/timezone"( Observation ERROR: Permission denied Action: brave__brave_web_search)query="current ]Turn 2[ "...time"( Observation: "Current time depends on timezone Action: github__search_code)query="datetime now"( ]Turn 3[ Observation: 1.2M results "ال ستطيع معرفة:Final .ي داة وقت ّ  ِّليس لد. نا َمفقود:Thought ]Turn 4[ ".الوقت

─────────────────────────────────────────── التَشخيص :الوكيل لم تكن لديه داة  get_timeصريحة ،وبدالً من قول ذلك مباشرة ،حاول استخدام دوات غير مناسبة .الدرس :ال ت َفترض ّن األدوات الكثيرة ت َكفي .ت َحقّق من ت َوفّر األدوات الالزمة ل ُأمه ّمتك.

َ 6.12مخ ّ معماري — تَركيب الخوادم طط ّ ┌──────────────────────┐ │

(Agent )LLM Loop │ │ tools +30 │ └──┬─────┬─────┬─────┬─┘ │ │

┌───────────┘ ┌──┘ ↓ ↓ ┌─────────┐ │ │ └──┐ └─────────┐ ↓ ↓ ┌──────────┐ ┌──────────┐ ┌───────── │ │ brave

││ │ task_mgr │ github │ │ │ stdio │ │ stdio └────┬────┘ └─────┬────┘ └────┬─────┘ └────┬────

↓ ~/.task_mcp/ ↓ Brave API │ stdio │ │ filesys ↓ GitHub API stdio

↓ ...

</div>

---

[← Ch 4](chapter-04.md) · [Home](README.md) · [Ch 6 →](chapter-06.md)
{% endraw %}
