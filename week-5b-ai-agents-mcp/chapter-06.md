# الفصل السادس · Chapter 6

{% raw %}

**خوادم MCP الجاهزة**  
*Ready-Made MCP Servers*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 6.1 (★) — 30 min
( — Three servers in Claude Desktop Connect filesystem, brave_search, and your own server from Chapter 5. Ask Claude a task using all three (e.g., "Search RAG online, save summary to ~/research/ rag.md, add a review task"). Success criteria: Claude calls all three in correct sequence; the saved file contains a real summary; a "review rag.md" task is added in the task server. 

### Exercise 6.2 (★) — 25 min
) — Discover a useful community server

↓ ~/.task Search awesome-mcp-servers on GitHub. Pick a community server in a domain you care about. Read its code. Write a short report on what it does, the permissions it requests, whether you trust it. File: mcp_review.md Success criteria: explicit security verdict (safe / suspect / dangerous(; identify three use cases. 

### Exercise 6.3 (★★) — 80 min
) — Multi-server MCP client with routing Modify research_agent_v2.py to support routing: before the loop starts, use Haiku to choose 1–2 servers. Pass only those server tools. File: routing_agent.py Success criteria: response time on simple questions > 2x of the no-routing version; answer accuracy not reduced; total call cost drops ~30%. 

### Exercise 6.4 (★★★) — 130 min
( — OSS library advisor

Build an agent that takes a Python library name (e.g., "fastapi") and produces a report covering: stars/forks (GitHub), last commit, active contributors count, top open issues, and recent Reddit opinions )Brave search). File: oss_advisor.py Success criteria: at least github + brave; markdown-structured report; works on 5 different libraries unchanged.

6.14 Failure Lab — Chapter 6 Lab 6.A Scenario: A client agent assumes the filesystem server can write to /etc. On a task requiring it, the agent loops: tries to write, fails, asks again, fails, gives up. Your task: What needs to change — agent code, tool definition, or system prompt — to prevent this?

What to discover: the server's description should explicitly state allowed folders. The system prompt for the agent should include a rule: "If a tool fails with Permission denied once, do not repeat it on the same path."

6.15 Self-Assessment 
- [ ] I have bound 3 MCP servers in one agent. 
- [ ] I know three solutions to tool overload. 
- [ ] I can explain why the official Postgres server is readonly by default. 
- [ ] I can security-evaluate a community server.

6.16 To the Next Chapter In Chapter 7 we dive into Claude Code — the most polished agent in 2026 — to understand how it was designed, how to customize it for our projects, and how to use it as a reference design for our own production agents.

Chapter 7: Claude Code as a Complete Coding Agent ﴿ And say, "My Lord, increase me in knowledge." ﴾ [Ta-Ha: 114]

The best thing an engineer does with a powerful coding agent is grow in knowledge — not become dispensable. Claude Code is a tool to extend your capabilities, not replace them.

7.1 Why Study Claude Code? In 2026, Claude Code is the most polished commercially deployed coding agent. Not because it is the smartest (Cursor may be faster, Cline more open(, but because it is the most

disciplined in design. Every design decision in it deserves study. What we learn from it: 
- How a coding agent handles human complexity )human parameters, preferences, conversation history). 
- How it provides customization without injecting complexity. 
- How it manages memory across sessions. 
- How it handles errors gracefully. Use this chapter as a teacher for designing your production agents.

7.2 The Mental Model — Developer-inthe-Loop Claude Code is not an autonomous agent. It is an agent that collaborates with the developer:

Aspect Claude Code Devin / AutoGPT Most code written by the agent

the agent Reviewer the developer the agent Execution decision

developer (approves) agent Manual edits common rare Monitoring

per commit end This design is an admission that fully autonomous agents are not yet practical in 2026. Human oversight is not a flaw but a feature.

7.3 Claude Code Architecture ┌────────────────────────────────────┐ │ │

CLI Interface (TUI: terminal user interface(

│ │ └──────────────┬─────────────────────┘ ↓ ┌────────────────────────────────────┐ │

Agent Core (Claude)

│ │ - Tools (Read/Write/Edit/Bash)

│ │ - Subagents (Task tool)

│ │ - MCP Clients │ └──────────────┬─────────────────────┘ ↓ ┌────────────────────────────────────┐ │

Project Context │ │ - CLAUDE.md (project memory)

│ │ - .claude/ (skills, slash cmds)

│ │ - mcp.json )server config)

│ └────────────────────────────────────┘ 7.4 CLAUDE.md — Project Root Memory The most important file in a Claude Code project. Goes in the root: # CLAUDE.md

## Project structure - src/ — production code - tests/ — tests - docs/ — documentation

## Rules - Use Black to format Python - All PRs require tests - Do not use print)( — use logger.info)(

## Code style - type hints required - docstrings in Google style - max line: 88

## Secrets - ANTHROPIC_API_KEY in .env (not committed) Claude Code reads this in every session. No need to repeat the rules each time.

7.5 Slash Commands — Custom Commands Create .claude/commands/test_module.md: --description: Quickly test one module allowed_tools: ["Bash", "Read"[ ---

Run the unit tests for module `$1` in verbose mode. Use: `pytest tests/test_$1.py -v`

Explain failures (if any) in Arabic. In Claude Code: /test_module storage.

7.6 Skills — Activatable Knowledge Modules Skills package compressed knowledge into invokable bundles. Each skill has a SKILL.md: --name: arabic-doc-generator

description: Use this skill when the user asks to g --- # Arabic Documentation Generator

## Rules - Use Amiri font in PDFs. - Add bismillah at the start of every document. - Dates in Gregorian; time in ISO 8601.

## Templates Ready templates in templates/.

Claude Code reads the description and decides when to activate. Better than stuffing all knowledge into the system prompt.

7.7 Claude Code + MCP Claude at Code supports MCP from day .claude/mcp_config.json.

Strong one.

Config integrations include filesystem (project files(, github (issues/PRs without leaving the editor), postgres )DB queries while coding), and your custom servers.

7.8 A Yemeni Workflow — Arabic Documentation Real scenario: a Yemeni engineer writes Arabic documentation for a project. Claude Code with an Arabic skill + MCP filesystem + a personal MCP server.

]TRACE: Claude Code generates Arabic documentation[ ─────────────────────────────────────────── ]User[ "Generate Arabic documentation for src/storage.py" ]Claude Code[ ✓ Skill 'arabic-doc-generator' detected ✓ Reading src/storage.py ✓ Reading templates/api_doc.md Action:

Read("src/storage.py"(

→ lines Action:

Read(".claude/skills/arabic-doc-generator/templates/ api_doc.md") Result: 50-line MD template Thought: I'll write doc covering: overview, every public function, usage example, caveats. Action: Write)"docs/storage.md", content="...") Result: 380 lines written Final:

"Done.

Read docs/storage.md."

─────────────────────────────────────────── 7.9 Claude Code Limits Be honest with yourself and clients. Claude Code does not excel at: 
- Very large projects (<500K lines( — context exhausts. 
- Undocumented projects — needs CLAUDE.md. 
- Complex design disputes — architectural decisions need an engineer. 
- Niche languages )COBOL, old Erlang) — weaker performance. 
- Tasks requiring radically creative architectural design. It

does excel at:

repetitive refactors; test writing; documentation; bug fixes within bounded context; small/ medium feature additions.

7.10 Setting Up Claude Code for the Track B Capstone cd capstone_agent_project mkdir .claude .claude/commands .claude/skills

cat > CLAUDE.md >> 'EOF' # Capstone Agent Building a specialized agent in [your domain[. Goal under a $0.10/call budget.

## Rules - Each commit must use Conventional Commits. - Do not git push without my approval. - Tests are required for any agent logic.

## Allowed tools - Read, Edit, Write, Bash (safe mode) - Task subagent for research

## Files not to touch - .env - secrets/ EOF cat > .claude/commands/quick_test.md >> 'EOF' --description: Quick test for the agent --Run: pytest tests/ -x -v Summarize failures in Arabic. EOF

7.11 Full Trace — Claude Code Fixes a Bug ]TRACE: Claude Code fixes a bug in agent_loop.py[

─────────────────────────────────────────── ]User[ "agent_loop.py infinite-loops on weather questions. Help."

]Claude Code[ Reading CLAUDE.md...

Reading src/ agent_loop.py... Thought: I'll inspect the log file. Action: Bash("tail -200 logs/latest.log"( Result: ]Turn 1[ ... ]Turn 1[ ... ]Turn 1[ ... (same call repeated 47 times) Thought: Real repetition. No detection in code. Action: Read("src/agent_loop.py") Result: 120 lines — simple loop, no detection. Thought: I'll add detection on second occurrence. Action: Edit(...) Result: edit committed in src/agent_loop.py Action: Bash)"pytest tests/test_agent_loop.py -v") Result: 12 passed, 0 failed. Final: "Added repetition detection at line 78. Tests pass. Want me

to commit?"

─────────────────────────────────────────── 7.12 Architecture — Claude Code

┌─────────────────────────────────────────────────┐ │ Claude Code

│ │ ┌──────────────────────────────────────────┐ │ │ CLAUDE.md

.claude/skills/ │ │ │ │ (Persistent project knowledge)

│ │ │ └────────────────┬─────────────────────────┘ │ + │ │ ↓

│ ┌────────────────┴─────────────────────────┐ │ │ │ │ │ │ Tools: Read Write Edit Bash Glob Grep

│ │ │ │ + Task subagent + MCP servers │ │ │ └────────────────┬─────────────────────────┘

│ Agent Loop (in-memory per session(

│ │ │ │ │ ↓ │ ┌────────────────┴─────────────────────────┐ │

│ │ │ │ │ │ └────────────────┬─────────────────────────┘ Permission Layer )Bash needs approval, file write logs)

│ │ │ └────────────────────┴────────────────────────────┘ ↓ File system + git

7.13 Failure Lab — Chapter 7 Lab 7.A Scenario: A teammate set up Claude Code for a project but complains Claude mixes up code style and doesn't follow their rules. Your task: Suggest three concrete fixes. What to discover: (1( add a "Code style" section to CLAUDE.md with concrete before/after examples; (2) write a skill called enforce_style containing the rules; )3) add a pre-commit hook that catches violations.

7.14 Chapter 7 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

6.13

## تمارين الفصل السادس
 تمرين  30 — ★( 6.1دقيقة)

**الهدف:** ربط  3خوادم بـ .Claude Desktop الخاص من

**المهمّة:** اربط ،filesystem، brave_search :وخادمك ّ الفصل الخامس .اطلب من  Claudeمه ّمة ت َستخدم الثالثة (مثل" :ابحث عن  RAGفي الويب ،احفظ مل ّخصا ً في ~،research/rag.md/ ضف مه ّمة لمراجعته"). أَ ِ السلوكي للنجاح Claude - :يَستدعي الثالثة في تسلسل صحيح. المعيار ّ ي - .مه ّمة "مراجعة ّ الملف المحفوظ يحتوي على مل ّخص واقع ّ ُ "rag.mdمضافة في خادم المها ّم. تمرين  25 — ★( 6.2دقيقة) ي مفيد.

**الهدف:** اكتشاف خادم مجتمع ّ

**المهمّة:** اِبحث في  awesome-mcp-serversعلى .GitHub اختر خادما ً مجتمعيّا ً يَخدم مجاالً يَه ّمك .اقرأ كوده .اكتب ت َقريرا ً قصيرا ً عن :ما يَفعله ،ما ا ذونات التي يَطلبها ،هل ت َثق به؟

الملفmcp_review.md : ي صريح (آمن َ /مشكوك  /خطر)- . المعيار السلوكي للنجاح - :ت َقييم أمن ّ ّ ت َحديد ثالثة أوجه استخدام. تمرين  80 — ★★( 6.3دقيقة)

**الهدف:** بناء عميل  MCPمتعدّد الخوادم. عدِّل  research_agent_v2.pyليَدعم  :routingقبل بدء المه ّمةَ : مرر أدوات ي خادم ( )2-1سيُستخدَمّ . الحلقة ،استخدم  Haikuلت َحديد أ ّ الخوادم المختارة فقط. الملفrouting_agent.py : السلوكي للنجاح - :وقت االستجابة س لة بسيطة <  2xوقت المعيار ّ ا صدار بدون  - .routingدقّة ا جابات ال ت َنخفض - .ت َكلفة المكالمات ا جماليّة ت َنخفض ~.%30 تمرين  130 — ★★★( 6.4دقيقة)

**الهدف:** وكيل ت َوصية لمكتبة .OSS

**المهمّة:** بناء وكيل يَ خذ اسم مكتبة ( Pythonمثالً " )"fastapiويُعطي تقريرا ً يَشمل stars :و( ،forks )GitHubآخر  ،commitعدد

contributorsنشطين ،أه ّم  ،open issuesوآراء  Redditا خيرة عنها (.)Brave search الملفoss_advisor.py : السلوكي للنجاح - :الوكيل يَستدعي  githubو  braveعلى ا ق ّل. المعيار ّ الت َقرير في ُ markdownمهيكَل - .يَعمل على  5مكتبات مختلفة بدونت َعديل.

6.14مختبر الفشل — الفصل السادس مختبر الفشل A.6 السيناريو :وكيل عميل يَفترض ّ أن خادم  filesystemيَستطيع الكتابة في  .etc/عند مه ّمة ت َتطلّب ذلك ،الوكيل يدخل في حلقة :يحاول الكتابة، مرة أخرى ،يَفشل ،يَستسلم. يَفشل ،يَستفسر ّ مه ّمتك :ما الذي يَجب ت َعديله — في كود الوكيل ،أو في ت َعريف ا دوات، أو في الـ  — system promptلت َجنّب هذا الفشل؟

ما يجب أن تكتشفه description :الخادم يَجب أن يَذكر َمجلَّدات السماح صراحةً .الـ  system promptللوكيل يَجب أن يَحوي قاعدة" :إذا فَشلَت كررها في نفس المسار". مرة ،ال ت ُ ّ أداة بـ ّ Permission denied

6.15تقييم ذاتي 
- [ ] ربطت  3خوادم  MCPفي وكيل واحد. 
- [ ] عرف ثالثة حلول لمشكلة ت َعدّد األدوات. ي  read-onlyافتراضيّاً. 
- [ ] ستطيع شرح لماذا خادم  Postgresالرسم ّ ي من ناحية األمن. 
- [ ] ستطيع ت َقييم خادم مجتمع ّ

6.16إلى الفصل القادم في الفصل السابع سنُأغوص في َ — Claude Codeنضج وكيل برمجة في ص ِّ ّمم ،كيف نُأ َك ِّيّفه على مشاريعنا ،وكيف نَستفيد منه كنموذج — 2026لنَفهم كيف ُأ ي لت َصميم وكال َءنا اإلنتاجيّة. مرجع ّ

الفصل السابع Claude Code :كوكيل برمجة كامل ﴿ َوقُل َّربّ ِ ِز ْدنِي ِع ْل ًما ﴾ [طه]114 :

ي هو ن يَستخدمه ليَزداد علماً ،ال َفضل ما يَفعله المهندس مع وكيل برمجة قو ّ ليَستغني عن العلم Claude Code .داة لت َوسيع قدراتك ،ال الستبدالها.

7.1لماذا ندرس Claude Code؟ في  Claude Code ،2026هو َنضج وكيل برمجة منشور تجاريّاً .ليس ألنّه األذكى ( Cursorقد يَكون َسرعَ Cline ،فتح المصدر) ،بل ألنّه األَكثر انضباطا ً ّ ستحق الدراسة. ي فيه يَ تَصميميّا ً .ك ّل قرار ت َصميم ّ ما سنَتعلّمه منه: البشري ( َمعَلَّمات بَشريّة ،ت َفضيالت، 
- كيف يَتعامل وكيل برمجة مع التَعقيد ّ ت َاريخ المحادثة).

- كيف يُأو ِّفّر التَخصيص بدون حقن ت َعقيد. 
- كيف يُأدير الذاكرة عبر الجلسات. 
- كيف يَتعامل مع األخطاء بأناقة. علّم لت َصميم وكال َءك اإلنتاجيّة. استخدم هذا الفصل ك ُأم ِّ

الذهني — مهندس في الحلقة 7.2النموذج ّ ()Developer-in-the-loop ّ Claude Codeليس وكيالً مستقالً .هو وكيل يَتعاون مع المهندس .الفرق: الوضع

Devin / AutoGPT Claude Code َمن يَكتب كثر الكود؟ الوكيل الوكيل

المهندس الوكيل َمن يُأراجع؟

َمن يَتّخذ قرار الت َنفيذ؟ المهندس (يُأوافق) الوكيل نادرة الت َعديالت اليدويّة

شائعة المراقبة في ك ّل  commitفي النهاية هذا الت َصميم اعتراف ّ ي في .2026 بأن الوكيل ال ُأمستق ّل تماما ً ما زال غير عمل ّ المراقبة البشريّة ليست عَيبا ً بل ميزة.

Claude Code  بنية7.3 ┐────────────────────────────────────┌ │ │

CLI Interface )TUI: terminal user interface(

│ │ ┘─────────────────────┬──────────────└ ↓ ┐────────────────────────────────────┌ │

Agent Core )Claude(

│ │ Tools )Read/Write/Edit/Bash( - │ │ Subagents )Task tool( -

│ │ MCP Clients - │ ┘─────────────────────┬──────────────└ ↓ ┐────────────────────────────────────┌ │

Project Context │ │ CLAUDE.md )project memory( - │ │ claude/ )skills, slash cmds(. -

│ │ mcp.json )server config( - │ ┘────────────────────────────────────└

الجذريّة للمشروع — CLAUDE.md 7.4الذاكرة ِ ضع في الجذر: ه ّم ّ ي مشروع  .Claude Codeيُأو َ ملف في ّ CLAUDE.md #

##بنية المشروع — /srcالكود اإلنتاجيّ  — /testsاالختباراتَوثيق — /docs -الت

##القواعد َنسيق Python استخدم  Blackلتً جميع َ PRsتحتاج اختبارا ال َتستخدم  — )(printاستخدم )(logger.info

##أسلوب الكود ّة type hintsإلزامي  docstringsبصيغة Googlemax line: 88 -

َ ## مفاتيح ANTHROPIC_API_KEYفي ( env.ال ُأَع إلى )git ترف الملف في ك ّل جلسة .ال ت َحتاج إلخباره بنفس القواعد ك ّل Claude Codeيَقر هذا ّ مرة. ّ

صصة — Slash Commands 7.5أوامر مخ َّ نشئ ملفّا ً في :claude/commands/test_module.md. -- :descriptionاختبر وحدة واحدة بسرعة ["allowed_tools: ["Bash", "Read --ّل اختبارات الوحدة ` `1$في وضع .verbose شغ استخدم`pytest tests/test_$1.py -v` : ّة. اشرح الفشل (إن وجد) باللغة العربي في  test_module storage/ :Claude Codeتنفّذ األمر.

َ — Skills 7.6مكتبات تَعليميّة قابلة للتَفعيل ملف Skillsطريقة ت َعبئة المعرفة المكثّفة في ُأحزَ م قابلة لالستدعاء .ك ّل ّ skill :SKILL.md --name: arabic-doc-generator

:descriptionاستخدم هذه الـ  skillعندما َ يطلب المستخ --- Arabic Documentation Generator #

##القواعد استخدم  Amiri fontفي .PDFsّ وثيقة. ِّف بسملة في بداية كل َض أ -التواريخ بالميالديّ ،الوقت بـ .ISO 8601

##القوالب يوجد قوالب جاهزة في `.`/templates ُأقرر متى يَفعّل المعرفة .هذا َفضل من Claude Codeيَقر الـ  descriptionوي ّ حقن ك ّل المعرفة في الـ .system prompt

7.7ربط  Claude Codeمع MCP األول .اإلعدادات في /claude. Claude Codeيَدعم  MCPمن اليوم ّ ( mcp_config.jsonمثل ما درسنا في الفصل الخامس). ي خصوصا ً مع: ت َكامل  MCP + Claude Codeقو ّ 
- — filesystemوصول وثيق إلى ملفّات المشروع. حرر. 
- — githubالت َفاعل مع  Issuesو PRsبدون ترك ال ُأم ِّ ّ 
- — postgresاستعالمات  DBثناء الكود. صص. 
- خادمك ّ ي منطق َمخ َّ الخاص — ّ

عربي يمني — توثيق مشروع سير عمل َ 7.8 ّ ّ ي يَكتب توثيقا ً لمشروع باللغة العربيّةClaude . َ ي :مهندس يمن ّ سيناريو واقع ّ ي. Codeمع  skillعربيّة  + MCP filesystem +خادم  mcpشخص ّ

]ي ّ  يُأنشئ توثيق عربTRACE: Claude Code[ ─────────────────────────────────────────── "src/storage.py [المستخدم] " نشئ توثيقا ً عربيّا ً لـ ✓ Skill 'arabic-doc-generator' detected ✓ ]Claude Code[ Reading src/storage.py ✓ Reading templates/api_doc.md سطر من الكودAction: Read)"src/storage.py"( Result: 245 /Action: Read)".claude/skills/arabic-doc-generator/templates سطر50  بـMD  قالب:api_doc.md"( Result ، مثال استخدام، ك ّل دالّة عا ّمة، نظرة عا ّمة: سأكتب توثيقا ً يَشمل:Thought .ت َنبيهات Action: Write)"docs/storage.md", content="..."( Result: 380 سطر مكتوب ".docs/storage.md  اقر. "ت ّم:Final

─────────────────────────────────────────── ُ 7.9حدود Claude Code كن صادقا ً مع نفسك ومع عمالئك Claude Code .ال يُحسن: 
- مشاريع كبيرة جدّا ً (> 500Kسطر) — السياق يَنفد. 
- مشاريع غير َموثَّقة — يحتاج .CLAUDE.md 
- نَزاعات ت َصميميّة معقّدة — قرارا ً معماريّا ً يحتاج مهندس. 
- لُأغات نادرة ( COBOL، Erlangالقديم) — داء ق ّل. 
- المهام التي ت َتطلّب إبداعا ً ت َصميميّا ً جذريّاً. و يُحسن: كرر. 
- الـ  refactorال ُأم َّ 
- الـ  testكَتابة. 
- الت َوثيق. 
- الـ  bug fixesضمن سياق محدود. 
- إضافة الـ  featuresالصغيرة-إلى-المتوسّطة.

خرج ّ َ  لمشروع التClaude Code  إعداد7.10 )Track B( cd capstone_agent_project mkdir .claude .claude/commands .claude/skills

CLAUDE.md # 'cat > CLAUDE.md >> 'EOF Capstone Agent # َ[ ً في [X[ ّة ّ مهم حل: الهدف.[مجالك ّصا أبني وكيالً متخص .ّ استدعاء لكل$0.10 ّة َيد ميزاني بق

القواعد## َ commit ّ يجب أن ُأ tional Commits َق برسالة بصيغة يرف كلَ  ال. بدون إذنيgit push تنشر إلى .ّ منطق وكيل ّة لكل إلزاميtests  الـ-

األدوات المسموح بها## ) (في وضع آمنRead، Edit، Write، Bash  للبحثTask subagent -

َ ّات ال تلمسها ملف## env. /secrets EOF لالختبار السريعslash command # 'cat > .claude/commands/quick_test.md >> 'EOF -- اختبار سريع للوكيل:description --pytest tests/ -x -v :ّل شغ .ّة لخّص الفشل بالعربي EOF

bug  يح ّلClaude Code —  سج ّل كامل7.11 ]agent_loop.py  يُأصلح خطأ فيTRACE: Claude Code[

─────────────────────────────────────────── . يدخل في حلقة ال نهائيّة عند سؤال عن الطقسagent_loop.py" ][المستخدم "ساعدني

) (يَفهم سياق المشروع...Reading CLAUDE.md ]Claude Code[ ...Reading src/agent_loop.py .logs ملف ّ trace  سأنظر إلى:Thought ... Action: Bash)"tail -200 logs/latest.log"( Result: ]Turn 1[ )مرة ّ 47 تكرر ّ َ (نفس االستدعاء ي... ]Turn 1[ ... ]Turn 1[ . ال يوجد كَشف ت َكرار في الكود.ي ّ  ت َكرار حقيق:Thought سطر — الحلقةAction: Read)"src/agent_loop.py"( Result: 120 .detection  بدون،بسيطة .مرة ثانية ّ  والت َد ّخل عندdetection  سأضيف:Thought src/agent_loop.py  ت َعديل ت ّم في:Action: Edit)...( Result Action: Bash)"pytest tests/test_agent_loop.py -v"( Result: 12 .passed, 0 failed . االختبارات ت َنجح.78  سطرagent_loop.py  " َضفت كَشف ت َكرار في:Final "؟commit ّهل ت َود

─────────────────────────────────────────── ّ  َمخ7.12 Claude Code — معماري طط ّ

┐─────────────────────────────────────────────────┌ Claude Code

│ │ │ ┐──────────────────────────────────────────┌ │ │ /CLAUDE.md

.claude/skills │ │ │ │ )Persistent project knowledge(

│ │ ┘─────────────────────────┬────────────────└ │ │ + │ ↓ │

│ │ │ ┐─────────────────────────┴────────────────┌ │ Agent Loop )in-memory per session(

│ │ │ │ │ │ │ Tools: Read Write Edit Bash Glob Grep │ │ │ │ Task subagent + MCP servers +

│ │ ┘─────────────────────────┬────────────────└ │ │ ↓ │ ┐─────────────────────────┴────────────────┌

│ │ Permission Layer │ │ │ │ │ │ │ │ ┘─────────────────────────┬────────────────└

│ )Bash needs approval, file write logs(

└────────────────────┴────────────────────────────┘ ↓ File system + git

7.13مختبر الفشل —

</div>

---

[← Ch 5](chapter-05.md) · [Home](README.md) · [Ch 7 →](chapter-07.md)
{% endraw %}
