# الفصل السابع · Chapter 7

{% raw %}

**Claude Code كوكيل برمجة كامل**  
*Claude Code as a Complete Coding Agent*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 7.1 (★) — 30 min
( — Write a good CLAUDE.md Pick a project )Chapter 5 server is a good fit). Write CLAUDE.md covering: structure, rules, code style, untouchable files. File: CLAUDE.md Success criteria: 30+ lines; at least two rules differing from industry default; at least one "do not" rule. 

### Exercise 7.2 (★) — 25 min
( — Slash command Write /audit_security that scans project files for security issues (secrets in code, absolute paths, etc.). File: .claude/commands/audit_security.md Success criteria: detects at least two common patterns; produces a structured report. 

### Exercise 7.3 (★★) — 75 min
) — Skill writing

Write a skill called arabic-tests-runner that translates pytest failures into clear Arabic messages. File:

.claude/skills/arabic-tests- runner/SKILL.md Success criteria:

clear description that activates the skill in the right context; at least

three translation patterns (AssertionError, TypeError, AttributeError(. 

### Exercise 7.4 (★★★) — 130 min
) — Full Track B Capstone setup Start a new capstone project. Wire it to Claude Code with: CLAUDE.md, 3 useful slash commands, one skill, MCP filesystem + your own server. Work on it for 2 hours; save a full session trace of writing one feature. Files: complete .claude/ tree + trace file. Success criteria: the trace shows the skill activated at least once; shows MCP server use; follows CLAUDE.md rules (no violations).

7.15 Self-Assessment 
- [ ] I wrote a CLAUDE.md for a personal project. 
- [ ] I know the difference between slash commands and skills. 
- [ ] I understand why Claude Code is "developer-in-theloop." 
- [ ] I have wired Claude Code to an MCP server.

7.16 To the Next Chapter We have looked at one strong agent. In Chapter 8 we compose multi-agent systems — supervisor + workers, peer-to-peer, voting. We compare LangGraph, CrewAI, AutoGen in 2026, and learn when multi-agent earns its cost and when one agent is enough.

Chapter 8: Advanced Patterns — Multi-Agent Systems ﴿ And cooperate in righteousness and piety, but do not cooperate in sin and aggression. ﴾ [Al-Ma'idah: 2]

Cooperation is among the great laws of creation. Agents, when we apportion roles well, reach what one alone cannot.

8.1 When Do You Need More Than One Agent? Three signs: 1. The task does not fit in one loop. Past 30 turns in a single agent, the context erodes. 2. The task needs radically different skills. Research + writing + editing are three skills. One agent does all three weakly. 3. The task admits parallelism. Three parallel researches finish faster than three sequential. But do not rush. Each extra agent multiplies cost, complexity, and failure surface.

8.2 Supervisor → Workers Pattern (most common( ┌──────────────┐ │

Supervisor │ │ )planner)

│ └──────┬───────┘ ↓ ┌──────────┼──────────┐ ↓ ↓ ↓ ┌─────────┐┌─────────┐┌─────────┐ │Worker 1 ││Worker 2 ││Worker 3 │ │research ││

write ││ edit │ └─────────┘└─────────┘└─────────┘ Philosophy: Supervisor only plans and evaluates. Workers are specialists. Each result returns to supervisor, who decides next step. When does it work? Structured tasks (research → write → review). Fails on creative complexity.

8.3 Peer Pattern ┌────────┐ ┌────────┐ │Agent A │ ←────→ │Agent B │ └────────┘

└────────┘ ↕ ↕ ┌────────┐ ┌────────┐ │Agent C │ ←────→ │Agent D │ └────────┘

└────────┘ Each agent talks directly to others. No fixed supervisor. Cooperation via message protocol. Works for negotiation, mutual critique, group research. Fails when strict coordination is needed.

8.4 Voting Pattern ┌────────┐ ┌────────┐ ┌────────┐ │Agent A │

│Agent B │ │Agent C │ └────┬───┘ └────┬───┘ └────┬───┘ ↓ ↓ ↓

───► Aggregator ◄────── ↓ Final Three agents independently solve. Aggregator picks the most correct (or merges(. Statistical improvement large; cost 3x.

Works for hard logic problems )math, legal reasoning, diagnosis).

8.5 Frameworks in 2026 LangGraph Python lib by LangChain. State-machine model with nodes/ edges. Supports streaming, human-in-the-loop, checkpoints. When? Complex production apps, long memory, non-linear flow.

CrewAI Python lib for agent crews. Crew + Agents + Tasks + Process. Very simple API, fast to learn. When? Quick prototypes, small teams (2-5 agents(, simple commercial topics.

AutoGen )Microsoft) Python lib. Conversational model between agents. Strong at code-writing tasks. When? Research, academic prototypes, complex code-writing tasks.

Comparison Matrix Feature LangGraph CrewAI AutoGen Learning curve

steep easy medium Production-grade excellent medium medium For prototypes

medium excellent good Streaming yes partial yes Human-in-loop

excellent good good Documentation rich good good 2026 community largest

most active academic 8.6 A 3-Agent Crew with CrewAI """researcher_writer_editor.py — 3 agents with Crew

from crewai import Agent, Task, Crew, Process researcher = Agent( role="researcher",

goal="gather accurate information on a given to backstory="A patient researcher who loves cross tools=[brave_search_tool, read_url_tool[, verbose=True (

writer = Agent( role="writer", goal="write a journalistic article from sources

backstory="A Yemeni writer skilled at simplifyi tools=[[, verbose=True )

editor = Agent( role="editor", goal="edit the article for factual and linguist backstory="A strict but fair editor.", tools=[brave_search_tool[, verbose=True )

research_task = Task(

description="Research: impact of Yemeni refugee expected_output="A 500-word report with 3 sourc agent=researcher )

write_task = Task(

description="Write a 800-word journalistic arti expected_output="A publication-ready article", agent=writer, context=[research_task[ )

edit_task = Task(

description="Edit the article. Verify sources." expected_output="Final version with comments", agent=editor, context=[write_task[ )

crew = Crew) agents=[researcher, writer, editor[, tasks=[research_task, write_task, edit_task[, process=Process.sequential, verbose=True )

result = crew.kickoff)( print(result) Three agents, three tasks, sequential execution. Each task receives the prior task's context. CrewAI manages loops internally.

8.7 Trace — The 3-Agent Crew ]TRACE:

researcher → writer → editor[ ─────────────────────────────────────────── ]Researcher Turn 1[ Action: brave_search("Yemeni refugees Jordan economy"( Observation: 8 results... ]Researcher Turn 2[ Action: read_url("...UNHCR report 2025...") Observation: "200K Yemeni refugees..." ]Researcher Turn 3[ Action: read_url)"...World Bank brief...") Observation: "GDP impact +0.3%..." ]Researcher Final[ 500-word report ✓ ]Writer Turn 1[ Thought: Enough info. Writing. ]Writer Final[ 820-word article ✓ ]Editor Turn 1[ Thought: Verifying +0.3% claim. Action: brave_search("Jordan GDP impact refugees") Observation: "+0.4-0.6% per IMF 2025" ]Editor Turn 2[ Thought: Article cites lower than IMF. Add comment. ]Editor Final[ Final version

+ comments ✓ ─────────────────────────────────────────── 8.8 The Hidden Cost Above: - Researcher: ~5 turns × 3K tokens = 15K - Writer: ~2 turns × 5K = 10K - Editor: ~3 turns × 4K = 12K Total: ~37K tokens. At Sonnet 4.6 pricing (~$3/M input, $15/M output(, cost ~$0.15-0.30 per article. Compare: a single agent writing the same article in one loop may cost $0.05-0.10. 3-5x cost difference. Worth it? If quality jumps significantly )because the editor catches errors), yes. If the difference is marginal, no.

8.9 Debugging Complexity Multi-agent's biggest disadvantage: failure tracing is hard. When one agent fails you read a linear trace. When a 5-agent crew fails you read a tree trace with 5 branches calling each other. Diagnosis takes hours instead of minutes.

Advice: do not use multi-agent until you fully master singleagent debugging.

8.10 Failure Trace — A Crew Loops ]TRACE: editor asks writer to redo, writer asks researcher again[

─────────────────────────────────────────── ]Researcher[ Produced report ✓ ]Writer[ Produced article ✓ ]Editor[ Asks for clarification on point X ]Writer[ Asks researcher to clarify X ]Researcher[ No info on X in my sources ]Writer[ Could not clarify X ]Editor[ Asks for clarification on X (again!( ]Writer[ Asks researcher again ]Researcher[ No info on X ... )continues until max_iterations)

─────────────────────────────────────────── Diagnosis: no one has authority to break the loop. Fix: an explicit supervisor who evaluates and decides "enough; ship what we have."

8.11 LangGraph Flow ┌─────────┐ │ START │ └────┬────┘ ↓ ┌─────────┐ │planner

│ └────┬────┘ ↓ ┌────────────────┐ │ should_research│ ← conditional

└────┬─────┬─────┘ yes ↓ ↓ no ┌────────┐ ┌─────────┐ │research│ │

write │ └───┬────┘ └────┬────┘ └────┬─────┘ ↓ ┌────────┐ │ review │

└───┬────┘ ↓ ┌─────────┐ │ END │ └─────────┘ LangGraph models this as an explicit state machine. You can see every transition in a graph viewer.

8.12 Chapter 8 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

7.14

## تمارين الفصل السابع
 تمرين  30 — ★( 7.1دقيقة)

**الهدف:** كَتابة  CLAUDE.mdجيّد لمشروعك. قترح) .اكتب

**المهمّة:** اختر أحد مشاريعك (الفصل الخامس َم َ CLAUDE.mdيَشمل :بنية ،قواعد ،أسلوب كود ،ملفّات ال ت َل َمس. الملفCLAUDE.md : مرن قاعدت َين ت َختلفان عن المعيار السلوكي للنجاح +30 - :سطر - .أ َ َ ّ االفتراضات الصناعيّة - .أَمر "ال ت َفعل" واحد على ا ق ّل. تمرين  25 — ★( 7.2دقيقة)

**الهدف:** كتابة .slash command

**المهمّة:** اكتب أَمر  audit_security/يَتفقّد ملفّات المشروع لمشاكل أمنيّة ( secretsفي كود ،absolute paths ،إلخ). الملفclaude/commands/audit_security.md. :

السلوكي للنجاح - :ا َمر يَكشف على ا ق ّل نم َ طين شائعَين - .يُنتج المعيار ّ ت َقريرا ً َم ّ نظماً. تمرين  75 — ★★( 7.3دقيقة)

**الهدف:** كَتابة .skill

**المهمّة:** اكتب  skillاسمه  arabic-tests-runnerيُترجم أُخطاء  pytestإلى رسائل عربيّة واضحة. الملف-claude/skills/arabic-tests. : runner/SKILL.md السلوكي للنجاح description - :واضح يَجعل  Claudeيُف ِعّل المعيار ّ الـ  skillفي السياق الصحيح - .الـ  skillيحوي على ا ق ّل ثَالث أنماط ترجمة (.)AssertionError، TypeError، AttributeError تمرين  130 — ★★★( 7.4دقيقة)

**الهدف:** إعداد كامل لمشروع .Track B Capstone

**المهمّة:** اِبدأ مشروع  capstoneجديداً .اربطه بـ  Claude Codeمع: CLAUDE.md، 3 slash commandsمفيدة skill ،واحد ،ربط

عليه لمدّة  2ساعة ،احفظ + MCP filesystemخادمك ّ الخاص .اعمل َ traceكامل لجلسة كَتابة .feature ملف .trace الملفات :كامل بنية ّ + /claude. السلوكي للنجاح - :الـ  traceيُظهر استخدام الـ  skillعلى ا ق ّل المعيار ّ مرة - .الـ  traceيُظهر استخدام  - .MCP serverالـ  traceيُظهر اتّباع ّ قواعد ( CLAUDE.mdال انتهاكات).

7.15تقييم ذاتي ي. 
- [ ] كتبت  CLAUDE.mdلمشروع شخص ّ 
- [ ] عرف الفرق بين  slash commandو.skill 
- [ ] َفهم لماذا  Claude Codeت َصميمه "."developer-in-the-loop 
- [ ] ربطت  Claude Codeبـ .MCP server

7.16إلى الفصل القادم ي .في الفصل الثامن نُأك ّ َِّون أنظمة متعدّدة الوكالء — ت ّ َعرفنا على وكيل واحد قو ّ .supervisor + workers، peer-to-peer، votingسنُأقارن ،LangGraph

ّ َستحق ت َكلفة المتعدّد ومتى ت َكفي CrewAI، AutoGenفي  ،2026ونَفهم متى ت الوحيد.

الفصل الثامن :أنماط متقدّمة — الوكالء المتعدّدون ان ﴾ علَى ْال ِب ِ ّر َوالت َّ ْق َو ٰى ۖ َو َال تَعَ َاونُوا َ ﴿ َوتَعَ َاونُوا َ علَى ا ْ ِ ثْ ِم َو ْالعُد َْو ِ [المائدة]2 :

سنن الخلق .ووكالء الذكاء ،حين نُأحسن ت َوزيع األدوار بينهم، الت َعاون حد َعظم ُأ يَصلون إلى ما ال يَصل إليه الوكيل الواحد.

8.1متى يَلزم أكثر من وكيل؟ ثالث عالمات: .1المه ّمة ال تَتَّسع في حلقة واحدة .عند ت َجاوز  30جولة في وكيل واحد ،يَبد السياق في االهتراء. .2المه ّمة تَحتاج إلى َمهارات مختلفة جذريّاً .بحث  +كَتابة  +ت َدقيق هي ثَالث َمهارات .وكيل واحد يَفعل الثالثة بضعف.

.3المه ّمة تَحتمل أن تُنفَّذ خطواتها بالتَوازي .ثَالثة بحاث مت َوازية َسرع من ثَالثة متتاليّة. ي يُأضاعف الت َكلفة ،الت َعقيد ،و َمساحة الفشل. ولكن ال تَستعجل .كل وكيل إضاف ّ

8.2نمط ( Supervisor → Workersاألَكثر شيوعاً) ┌──────────────┐ │

Supervisor │ │ ()planner │ └──────┬───────┘ ↓ ┌──────────┼──────────┐ ↓

↓ ↓ ┌─────────┐┌─────────┐┌─────────┐ ││ Worker 1 ││Worker 2 ││Worker 3 │edit

││ write ││ research │ └─────────┘└─────────┘└─────────┘ الفلسفة: 
- ال ُأمشرف ( )Supervisorال يَنفّذ مها ّم ،فقط ي ّ ُأخطط ويُأقيّم. صة. صصون .ك ٌّل بأَدواته الخا ّ 
- العَ ّمال ( )Workersمت َخ ّ ُأقرر الخطوة التالية. ع ّمال ت َعود إلى ال ُأمشرف ،الذي ي ّ 
- ك ّل نَتيجة َ متى يَنجح؟ المه ّمات ال ُأم َهيكَلة ( .)research → write → reviewيَفشل عند ي. الت َعقيد اإلبداع ّ

8.3نمط ( Peerاألَنداد) ┌────────┐ ┌────────┐ ││ Agent A │ ←────→ │Agent B └────────┘

└────────┘ ↕ ↕ ┌────────┐ ┌────────┐ ││ Agent C │ ←────→ │Agent D └────────┘

└────────┘ الفلسفة: 
- ك ّل وكيل يُأخاطب اآلخرين مباشرة. 
- ال ُأمشرف ثابت.

- الت َعاون عبر بروتوكول رسائل. ي .يَفشل عندما يَلزم ت َنسيق متى يَنجح؟ الت َفاوض ،النَقد المت َبادل ،البحث ال َجماع ّ صارم.

8.4نمط ( Votingالتَصويت) ┌────────┐ ┌────────┐ ┌────────┐ ││Agent C

│ │Agent B │ │ Agent A └────┬───┘ └────┬───┘ └────┬───┘ ↓ ↓ ↓

───► ──────◄ Aggregator ↓ Final الفلسفة: 
- ثَالثة وكالء يَحلّون نَفس المسألة بشكل مستق ّل. 
- َمج َّمع ( )Aggregatorيَختار األَكثر ص ّحة ( و يَج َمع). ي ،تشخيص) .ت َحسّنه متى يَنجح؟ المها ّم المنطقيّة الصعبة (رياضيّات ،تعليل قانون ّ ي كبير ،ت َكلفته .3x اإلحصائ ّ

8.5أُطر العمل في 2026 LangGraph 
- مكتبة  Pythonمن .LangChain عقد ( )nodesو َحواف (.)edges 
- نموذج state machine :مع ُأ 
- يَدعم .streaming، human-in-the-loop، checkpoints 
- متى تَختاره؟ ت َطبيقات إنتاجيّة معقّدة ،ذاكرة طويلة ،ت َدفّق غير ّ ي. خط ّ

CrewAI 
- مكتبة  Pythonمو َّجهة ل ِّفرق وكالء. 
- نموذج.Crew + Agents + Tasks + Process : سريع. 
- APIبَسيط جدّاً ،ت َعلُّم َ 
- متى تَختاره؟  prototypesسريعةِّ ،فرق صغيرة ( 5-2وكالء)َ ،موضوع ي بسيط. ت َجار ّ

(AutoGen )Microsoft 
- مكتبة .Python 
- نموذج :محادثة بين وكالء (.)conversational ي في كَتابة الكود وت َنفيذه. 
- قو ّ

- متى تَختاره؟ بحوث prototypes ،كاديميّة ،مها ّم كَتابة كود معقّدة.

َمصفوفة المقارنة الميزة AutoGen CrewAI LangGraph منحنى تَعَلُّم

شديد سهل َ متوسّط لإلنتاج ممتاز متوسّط متوسّط للـ prototype متوسّط

ممتاز جيّد الـ streaming نعم جزئيّا ً نعم Human-in-loopممتاز

جيّد جيّد الت َوثيق ي غن ّ جيّد جيّد المجتمع 2026 األَكبر األَنشط

ي َكاديم ّ الثالثي بـ  — CrewAIمثال َري ّ 8.6الك ّ """ researcher_writer_editor.py — 3وكالء بـ ".CrewAI

from crewai import Agent, Task, Crew, Process (researcher = Agent

"=roleباحث", َمع معلومات دقيقة عن َ موضوع ُأ معطى", "=goalج ُأتعّ َبور ُأ دد,". ّق الم َحق ّ الت يحب "=backstoryباحث ص [,tools=[brave_search_tool, read_url_tool verbose=True )

(writer = Agent "=roleكاتب", َتابة َ َحفيّ من المصادر", مقال ص "=goalك َبير في َ ّد,". تبسيط المعق "=backstoryكاتب يمنيّ خ ,[[=tools verbose=True )

(editor = Agent ّ ُأ ِّر", "=roleمحر َ"=goal ّة واللغوّ ية", َقال لألخطاء العلمي تدقيق الم ّ ُأ ّه عادل,". َارم لكن ِّر ص "=backstoryمحر [,tools=[brave_search_tool verbose=True

)

(research_task = Task َ :="ابحث عنdescription تأثير الالجئين اليمنيين عل

َ"=expected_output ," مصادر3  كلمة مع500 تقرير من agent=researcher )

(write_task = Task َ ="اكتبdescription ً كلمة بنا800 ً ء على ّا َحفي مقاالً ص َ"=expected_output ,"َشر مقال جاهز للن ,agent=writer context=[research_task[ )

(edit_task = Task َ .َقال َ"=description ,"ّق من المصادر تحق ّق الم دق َ ّة مع ,"تعليقات ="نسخة نهائيexpected_output ,agent=editor context=[write_task[ )

(crew = Crew ,agents=[researcher, writer, editor[ ,tasks=[research_task, write_task, edit_task[ ,process=Process.sequential verbose=True )

)(result = crew.kickoff print)result( . ك ّل مه ّمة ت َستلم سياق مه ّمة سابقة.سلسِّل َ  ت َنفيذ ُأمت، ثَالث مها ّم، ثَالثة وكالء:شرح .ً يُأدير الحلقات داخليّاCrewAI

الثالثي Crew —  سج ّل تنفيذ8.7 ّ ]TRACE: researcher → writer → editor[

─────────────────────────────────────────── Action: brave_search)"Yemeni refugees ]Researcher Turn 1[ Jordan economy"( Observation: 8 results... ]Researcher Turn 2[ :Action: read_url)"...UNHCR report 2025..."( Observation

:200K Yemeni refugees..." ]Researcher Turn 3[ Action" read_url)"...World Bank brief..."( Observation: "GDP impact ✓  كلمة500 ] ت َقريرResearcher Final[ "...0.3%+ ] َمقالWriter Final[ . َكتب. المعلومات كافية:Thought ]Writer Turn 1[ ✓  كلمة820 :Action .%0.3+  ت َحقّق من رقم:Thought ]Editor Turn 1[ :brave_search)"Jordan GDP impact refugees"( Observation الرقم في:per IMF 2025" ]Editor Turn 2[ Thought 0.4-0.6%+" 3 + ] نسخة نهائيّةEditor Final[ .ً سأُأضيف ت َعليقا.IMF ال َمقال َق ّل مما تذكره ✓ ت َعليقات

─────────────────────────────────────────── التَكلفة ال َخفيّة8.8 : استخدمنا،في المثال عاله توكن15K = جولة/ توكن3,000 ×  جوالت5~ :
- باحث توكن10K =  توكن5,000 ×  جوالت2~ :
- كاتب توكن12K =  توكن4,000 ×  جوالت3~ :حرر ّ ِّ 
- ُأم

ال َمجموع 37K~ :توكن .بأسعار  Sonnet 4.6 )~3$في المليون input، 15$ في المليون  ،)outputالت َكلفة ~ 0.30-0.15$ل َمقال واحد. قارن :وكيل واحد يَكتب نَفس ال َمقال في حلقة واحدة قد يَكلّف .$0.10-0.05 الفرق.5x-3 : هل تَستحقّ التَكلفة اإلضافيّة؟ إن كانت ال َجودة ت َرتفع جذريّا ً ّ حرر يَكتشف (ألن ال ُأم ّ خطاء) ،نعم .إن كان الفرق بسيطاً ،ال.

8.9التَعقيد في الـ Debugging صعب. عيب األنظمة المت َعدّدة :تَتبّع الفشل َ َكبر َ عندما يَفشل وكيل واحد ،ت َقر ّ trace ي .عندما ت َفشل  crewمن  5وكالء ،ت َقر خط ّ ي بـ  5فرع ،ك ّل فَرع يَنادي اآلخر .الت َشخيص يَستغرق ساعات بدالً َ trace ش َجر ّ من دَقائق. النَصيحة :ال ت َستعمل نظمة مت َعدّدة الوكالء قبل ن ت َت َم ّكن تماما ً من الـ  debugفي الوكيل الواحد.

8.10سج ّل فَشل —  Crewدار في حلقة [ TRACE: editorيَطلب  writerن يُأعيد writer ،يَستفسر من researcher مرة خرى] ّ

─────────────────────────────────────────── [َ ]Researcherنت َج الت َقرير ✓ [َ ]Writerنت َج ال َمقال ✓ [َ ]Editorطلب ت َوضيحا ً عن نقطة [َ X ]Writerطلب ت َوضيحا ً من  Researcherعن X [ ]Researcherال ت َوجد معلومات عن  Xفي مصادري [ ]Writerلم َستطع ت َوضيح [َ X ]Editorطلب ت َوضيحا ً عن َ ( Xم ّرة ثانية!) [َ ]Writerطلب ت َوضيحا ً من  Researcherعن [ X ]Researcherال ت َوجد معلومات عن  Xفي ستمر حتى )max_iterations ّ مصادري ( ...يَ

─────────────────────────────────────────── ُأقرر صالحيّة قَطع الحلقة .الح ّلُ :مشرف َ صريح يُأقيّم وي ّ التَشخيص :ال َحد يَملك َ "كَفى ،انشر ما لديك".

َ 8.11مخ ّ طط تَدفّق LangGraph ┌─────────┐ │ START │ └────┬────┘

↓ ┐─────────┌ │ planner│ ┘────┬────└ ↓ ┐────────────────┌ ← شَرط

│should_research │ ┘─────┬─────┬────└ yes ↓ ↓ no ┐─────────┌ ┐────────┌ │

research│ │ write│ ┘────┬────└ ┘────┬───└ ┘─────┬────└ ↓ ┐────────┌ │ review │ ┘────┬───└ ↓ ┐─────────┌ │

END │ ┘─────────└ صريحة .ت َستطيع رؤية ك ّل انتقال LangGraphيُأ َمثّل هذا كـ َ state machine في .graph viewer

</div>

---

[← Ch 6](chapter-06.md) · [Home](README.md) · [Ch 8 →](chapter-08.md)
{% endraw %}
