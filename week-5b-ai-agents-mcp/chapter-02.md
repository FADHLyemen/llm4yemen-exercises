# الفصل الثاني · Chapter 2

{% raw %}

**استدعاء الأدوات — الأساس**  
*Tool Calling — The Foundation*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 2.1 (★) — 30 min
( — Write good JSON Schema

**Task:** 

Schema for book_flight)from, to, date, passengers, class) with required fields, optional with defaults, and enum for class. File: book_flight_schema.json Success criteria: at least three required fields, enum for class, validates with jsonschema Python, descriptions ≥10 words each. 

### Exercise 2.2 (★) — 25 min
) — Full tool-call cycle

**Task:**  Python script: send Claude a user message + calculator tool, execute the tool locally, return result, print final answer to "What is 47 × 23?" File: tool_call_cycle.py

Success criteria: code runs without error; the model actually calls calculator (not from its head(; final answer correct. 

### Exercise 2.3 (★★) — 60 min
) — Parallel tools

**Task:**  Support multiple tool calls in one turn )tool_choice="any"). Ask Claude to compare two cities' weather; verify it calls get_weather twice in the same turn. File: parallel_tools.py Success criteria: get_weather is called twice in the same turn; the code processes a list of tool_use blocks correctly; final answer compares cities. 

### Exercise 2.4 (★★★) — 110 min
( — 3-tool assistant

**Task:**  Assistant supporting calculator(expr), current_time(tz),

web_search(query).

Handle a 3-question conversation that needs each tool at least once.

File: three_tool_assistant.py Success criteria: Each tool called at least once across the conversation; full log saved )every tool_use and tool_result); on tool error, the agent tries an alternative rather than freezing.

2.11 Self-Assessment 
- [ ] I can explain why a "tool" is not something the model executes. 
- [ ] I can write a full 3-message tool-call cycle from memory. 
- [ ] I can write good JSON Schema for a new tool from scratch. 
- [ ] I know the basic differences between Anthropic and OpenAI shapes. 
- [ ] I can identify three failure patterns from a trace.

2.12 To the Next Chapter You now know how Claude calls a tool once. Chapter 3 dives into the loop that turns those calls into a real agent. We will write the simplest possible agent in 50 Python lines — no library. This is the chapter where you understand frameworks (LangGraph, CrewAI...) are not magic, just abstractions over what you will write yourself.

Chapter 3: The Agent Loop — Plan, Act, Observe, Reflect ﴿ We will show them Our signs in the horizons and within themselves until it becomes clear to them that it is the truth. ﴾ [Fussilat: 53]

Searching the horizons requires repetition: see, reflect, search again, see deeper. This is the logic of the agent loop: not one leap, but cycles of looking and reflecting.

3.1 Why the Loop Is the Unit of Agency The LLM alone is not an agent. It is a next-token predictor. Even with tool calling, a single call does not make an agent.

The loop makes the agent. Why? Because the loop allows: 
- Accumulation — each turn builds on previous information. 
- Correction — when a tool fails, the agent tries alternatives. 
- Self-termination — the agent itself decides when to say "done." 
- Reflection — every action preceded by a thought that justifies it. Every framework (LangGraph, AutoGen, CrewAI...( is a higher abstraction over this same basic loop.

3.2 ReAct — The Pattern Behind Everything ReAct (Reason + Act) comes from Yao et al. 2022 — the spiritual ancestor of all modern agents: Instead of choosing an action directly, ask the model to think aloud first (Thought),

then choose an action (Action), then observe the result )Observation), then repeat. Thought → Action → Observation ↑

↓ └──────────────────────┘ Writing the Thought explicitly before each Action measurably improves performance. This is what Anthropic's "extended thinking" or "interleaved thinking" exploits.

3.3 The Simplest Agent in 50 Lines We will write a complete agent with no agent library. Just anthropic SDK. Study this carefully — the most important code in the book.

"""minimal_agent.py — simplest possible agent in ~5 from anthropic import Anthropic

client = Anthropic)(

TOOLS = [ } "name": "calculator", "description": "Evaluate a simple math expr "input_schema": } "type": "object",

"properties": }"expr": }"type": "string "required": ["expr"[ { {, } "name": "final_answer",

"description": "Declare the task complete w "input_schema": } "type": "object",

"properties": }"answer": }"type": "stri "required": ["answer"[ { {

[ def run_tool(name, args(: if name == "calculator": return str)eval)args["expr"[)(

# dangerous if name == "final_answer": return None # termination signal

return f"Unknown tool: }name{"

def agent_loop(user_message, max_turns=10(:

messages = [}"role": "user", "content": user_me for turn in range(max_turns): print(f"\n[Turn }turn+1{[") response = client.messages.create) model="claude-sonnet-4-6",

max_tokens=1024, tools=TOOLS, messages= )

messages.append)}"role": "assistant", "cont if response.stop_reason != "tool_use": return response.content[0[.text tool_results = [[

for block in response.content: if block.type == "tool_use": print)f"

Action: }block.name{)}blo result = run_tool(block.name, block if block.name == "final_answer": print)f"

✅ Final: }block.inpu return block.input["answer"[ print(f"

Observation: }result{")

tool_results.append)} "type": "tool_result", "tool_use_id": block.id, "content": result {(

messages.append)}"role": "user", "content": print)"⚠️ exceeded max_turns"( return None

if __name__ == "__main__":

answer = agent_loop)"Compute )47 * 23( + )108 / print(f"\n========== Answer: }answer{")

Step-by-step explanation: 
- Two tools: calculator and final_answer (a common trick to teach the model how to terminate). 
- run_tool executes locally. eval is dangerous in production — use simpleeval or numexpr. 
- agent_loop: the core. for turn in range)max_turns) makes it a loop. max_turns=10 is a basic safety net. 
- Soft termination: final_answer returns None and the function returns the answer. 
- Hard termination: max_turns exceeded. 
- Auto termination: stop_reason != "tool_use" (the model chose to reply directly(. Run this now: set ANTHROPIC_API_KEY. You will see action, observation, and final answer for each turn.

3.4 What You Will See ]TRACE: minimal_agent.py on "(47 * 23) + (108 / 4)"[

─────────────────────────────────────────── ]Turn 1[ Action: calculator({'expr': '47 * 23'}) Observation: ]Turn 2[ Action: calculator({'expr': '108 / 4'}) Observation: 27.0 ]Turn 3[ Action: calculator({'expr': '1081 + 27'}) Observation: ]Turn 4[ ✅ Final: 1108 ==========

Answer:

─────────────────────────────────────────── Note: Claude did not compute from its head )which it could). Because we gave it a tool, it used it. This is desired: agents should depend on real tools, not memory.

3.5 Termination Conditions in Detail Three kinds:

Hard Stop Non-negotiable: max_turns exceeded; unrecoverable tool error; signal.SIGTERM.

Soft Stop The model decides: calling final_answer; stop_reason == "end_turn" with no tool_use.

Budget Stop Economic: total tokens exceed limit; cost exceeds dollar cap; elapsed time exceeded. In production you need all three. max_turns alone is insufficient.

3.6 Adding a Budget to the Loop def agent_loop_with_budget(msg, max_turns=10, max_c messages = [}"role": "user", "content": msg{[ total_cost = 0.0 INPUT_COST = 3.00 / 1_000_000 OUTPUT_COST = 15.00 / 1_000_000 for turn in range)max_turns): if total_cost > max_cost_usd:

print(f"⚠️ exceeded budget )$}total_cos return None response = client.messages.create)

model="claude-sonnet-4-6", max_tokens=1 tools=TOOLS, messages=messages )

total_cost += response.usage.input_tokens * total_cost += response.usage.output_tokens

print)f"[Turn }turn+1{[ cost=$}total_cost:. # ... rest of loop

3.7 A Full Trace — Sana'a Population Research ]TRACE: research_agent — "What is Sana'a's population and your

sources?"[ ─────────────────────────────────────────── ]Turn 1[ Thought: Two-part question. Search. Action: web_search("Sanaa Yemen population 2026"( Observation: "Sanaa, capital of Yemen — 3.2M (2026 est) UNHabitat..." ]Turn 2[ Thought: One source. Need a second. Action:

web_search("Yemen Observation:

"World census Bank:

Sanaa Sanaa population")

metro ~3.1M (2024)..." ]Turn 3[ Thought: Two sources: 3.1M and 3.2M, small

gap.

Need a third for confirmation.

Action:

web_search)"CIA factbook Yemen Sanaa"( Observation: "Estimated population of Sanaa: 3.0-3.3M..." ]Turn 4[ Thought: Three consistent sources. Give average + sources. Action: final_answer)"Sana'a is roughly 3.1-3.2M per: UNHabitat (3.2M, 2026), World Bank (3.1M, 2024), CIA Factbook

(3.0-3.3M).")

─────────────────────────────────────────── The agent cross-checked sources without us asking. Emergent behavior from loop + per-turn reflection.

3.8 A Failure Trace — Empty Loop ]TRACE:

agent in infinite loop[ ─────────────────────────────────────────── ]Turn 1[ Thought: I'll search. Action: web_search("Sanaa"( Observation: ERROR: API rate limit ]Turn 2[ Thought: I'll search. Action: web_search("Sanaa") Observation: ERROR: API

rate limit ...

)repeats up to max_turns)

─────────────────────────────────────────── Diagnosis: the agent repeated the same action with the same args ten times. Did not learn from failure. Fix: repetition detection — try twice with same args, then push toward an alternative via injected message:

if previous_action == current_action: repetition_count += 1 if repetition_count >= 2: messages.append(} "role": "user",

"content": "Do not repeat the same acti {)

3.9 The Loop — Visual + ASCII ┌────────────────────────────────────────────┐ │

user_message │ └──────────────┬─────────────────────────────┘ ↓ ┌──────────────┐ │

build │ │ messages │ └──────┬───────┘ ↓ ┌──────────────────────────┐ │

for turn in 1..max:

│ │ ┌──────────────┐ │ │ │ │ │ │ └──────┬───────┘ │ │ ↓ │ │ ┌──────────────┐

│ │ │ stop_reason? │ │ │ └──┬───────┬───┘ │ call LLM │ │tool_use│end_turn

│ │ ↓ ↓ │ return │ │ run tool │ │ │ │ └────► loop back │ └──────────────────────────┘

3.10 Chapter 3 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

2.10

## تمارين الفصل الثاني
 تمرين  30 — ★( 2.1دقيقة)

**الهدف:** كتابة  JSON Schemaجيّد.

**المهمّة:** اكتب  schemaداة ,book_flight(from, to (date, passengers, classتحوي حقول إلزاميّة، حقوالً اختياريّة بـ  ،defaultsو enumلدرجة المقعد. الملفbook_flight_schema.json : السلوكي للنجاح - :وجود ثالثة حقول إلزاميّة على ا ق ّل- . المعيار ّ استخدام  enumلدرجة المقعد validate - .الـ  schemaبـ description - .Python jsonschemaلك ّل حقل بطول 10كلمات على ا ق ّل.

تمرين  25 — ★( 2.2دقيقة)

**الهدف:** تنفيذ الدورة الكاملة الستدعاء أداة.

**المهمّة:** اكتب سكربت  Pythonيُرسل لـ  Claudeرسالة المستخدم + أداة  ،calculatorينفّذ ا داة محلّيّاً ،يعيد النتيجة ،ويطبع ا جابة النهائيّة. الملفtool_call_cycle.py : السلوكي للنجاح - :الكود يعمل بدون أخطاء - .النموذج يستدعي المعيار ّ calculatorفعالً (ال يحسب من رأسه) - .ا جابة النهائيّة صحيحة لـ "كم تساوي 23 × 47؟". تمرين  60 — ★★( 2.3دقيقة)

**الهدف:** التعامل مع ا دوات المتوازية.

**المهمّة:** اكتب سكربتا ً يدعم استدعاء عدّة أدوات في نفس الجولة ( .)"tool_choice="anyاطلب من  Claudeمقارنة طقس مرتين بالتوازي. مدينتين ،وانظر هل يستدعي ّ get_weather الملفparallel_tools.py :

مرتين المعيار السلوكي للنجاح - :استدعاء  get_weatherيحدث ّ ّ في نفس الجولة - .الكود يعالج قائمة من  tool_use blocksبشكل صحيح - .ا جابة النهائيّة تُقارن المدينت َين. تمرين  110 — ★★★( 2.4دقيقة)

**الهدف:** بناء  assistantبثالث أدوات.

**المهمّة:** اكتب  assistantيدعم,calculator(expr) : ) .web_search(query) ,current_time(tzيجب مرة على أن يتعامل مع محادثة من ثالث أس لة متتالية يُحتاج فيها ك ّل أداة ّ ا ق ّل. الملفthree_tool_assistant.py : مرة عبر المعيار السلوكي للنجاح - :النموذج يستدعي كل أداة على ا ق ّل ّ ّ المحادثة - .السج ّل كامل (ك ّل  tool_useو tool_resultمحفوظ) - .في حالة خط من أداة (مثل  web_searchيُعيد  ،)ERRORيحاول الوكيل بديالً عوضا ً عن التج ّمد.

2.11تقييم ذاتي 
- [ ] ستطيع شرح لماذا "األداة" ليست شيئا ً يُأن ِّفّذه النموذج. 
- [ ] ستطيع كتابة دورة استدعاء داة كاملة ( 3رسائل) من الذاكرة. 
- [ ] ستطيع كتابة  JSON Schemaجيّد ألداة جديدة من الصفر. 
- [ ] عرف الفروق األساسيّة بين شكل  Anthropicو.OpenAI التعرف على ثالثة نماط فشل في استدعاء األدوات من سج ّل 
- [ ] ستطيع ّ تنفيذ.

2.12إلى الفصل القادم نت اآلن تعرف كيف يستدعي  Claudeداة واحدة .في الفصل الثالث سنغوص في الحلقة التي تجعل من تلك االستدعاءات وكيالً حقيقيّاً .سنكتب بسط وكيل ممكن ي مكتبة جاهزة .هذا هو الفصل الذي ستفهم في  50سطرا ً من  — Pythonبدون ّ فيه ّن اإلطارات ( )...LangGraph، CrewAIليست سحراً ،بل تجريدات فوق ما ستكتبه بنفسك.

الفصل الثالث :حلقة الوكيل — ,Plan, Act Observe, Reflect ف ق َو ِفي أَنفُ ِس ِه ْم َحت َّ ٰى يَتَبَيَّنَ لَ ُه ْم أَنَّهُ ْال َح ُّق ۗ أ َ َولَ ْم يَ ْك ِ ﴿ َ سنُ ِري ِه ْم آيَا ِتنَا ِفي ا ْ فَا ِ ش ِهيدٌ ﴾ َيءٍ َ بِ َر ِبّكَ أَنَّهُ َ علَ ٰى ُك ِّل ش ْ صلت]53 : [ف ّ

البحث في اآلفاق يحتاج إلى ت َكرار :ترى ،تتأ ّمل ،تبحث ثانيةً ،ترى عمق .هذا هو منطق حلقة الوكيل :ال قفزة واحدة ،بل دورات من النظر والتأ ّمل.

الوكيلي؟ 3.1لماذا الحلقة هي وحدة الذكاء ّ محرك تنبّؤ بالتوكن التالي .حتى مع استدعاء الـ  LLMوحده ليس وكيالً .هو ّ األدوات ،استدعاء واحد ال يصنع وكيالً.

الحلقة هي ما يصنع الوكيل .لماذا؟ ّ ألن: 
- الحلقة تسمح بـ التراكم :ك ّل جولة ت َبني على معلومات الجولة السابقة. ُأجرب الوكيل بديالً. 
- الحلقة تسمح بـ التصحيح :إذا فشلت داة ،ي ّ يقرر متى يقول "انتهيت". 
- الحلقة تسمح بـ اتّخاذ قرار اإلنهاء :الوكيل نفسه ّ ُأبرره. فكر ي ّ 
- الحلقة تسمح بـ التأ ّمل :قبل ك ّل فعلٌ ، ولذا ّ فإن ك ّل ما تفعله ُأطر العمل ( )...LangGraph، AutoGen، CrewAIهو إعطاؤك تجريدات على فوق نفس الحلقة األساسيّة.

حرك ك ّل شيء — ReAct 3.2النمط الذي يُ ِ ّ ( ReAct )Reason + Actهو نمط من ورقة  ،Yao et al. 2022وهو األب ي لك ّل الوكالء الحديثين .الفكرة بسيطة: الروح ّ بدالً من أن َ يختار النموذج فعالً مباشرة، ّ ّالً أن ُأ ٍ (،)Thought ِّر بصوتٍ عال يفك نطلب منه أو ّ َ يختار فعالً (،)Action ثم ّ َ ينظر إلى نتيجة الفعل (،)Observation ثم ّ ُأ ّر. يكر ثم التوسعة:

Thought → Action → Observation ↓ ↑ └──────────────────────┘ عندما يُأ َكتَّب الـ  Thoughtصراحةً قبل ك ّل  ،Actionيَتحسّن داء النموذج بشكل ملحوظ .هذا ما ت َستفيد منه استدعاءات األدوات الحديثة في  — Anthropicيُأس ّمى هذا " "extended thinkingو "."interleaved thinking

3.3أبسط وكيل ممكن في  50سطرا ً ي مكتبة وكيل .فقط  .SDK anthropicهذا سنكتب اآلن وكيالً كامالً بدون ّ ه ّم كود في الكتاب — ادرسه جيّداً.

ً""". """ — minimal_agent.pyأبسط وكيل ممكن في  50سطرا from anthropic import Anthropic

)(client = Anthropic #األدوات [ = TOOLS { ,"name": "calculator"

ً مث ً بسيطا ّا ً رياضي "احسب تعبيرا:"description" { :"input_schema" ,"type": "object"

perties": }"expr": }"type": "string"{{" required": ["expr"[" } ,} { ,"name": "final_answer"

ِّ اإلج ّة وأعط "أعلن انتهاء المهم:"description" { :"input_schema" ,"type": "object"

rties": }"answer": }"type": "string"{{" required": ["answer"[" } } [

:def run_tool)name, args( :"if name == "calculator خطر! للتع#

return str)eval)args["expr"[(( :"if name == "final_answer عالمة اإلنهاء#

return None "return f"Unknown tool: }name{ :def agent_loop)user_message, max_turns=10(

s = [}"role": "user", "content": user_message{[ :for turn in range)max_turns( print)f"\n[Turn }turn+1{["( (response = client.messages.create ,"model="claude-sonnet-4-6 ,max_tokens=1024 ,tools=TOOLS messages=messages ) "assistant", "content": response.content{(

هل أراد النموذج استدعاء أداة؟# :"if response.stop_reason != "tool_use

".ّف بدون استدعاء أداة ("النموذج توقprint return response.content[0[.text tool_use blocks ّ تنفيذ كل# [[ = tool_results :for block in response.content :"if block.type == "tool_use

tion: }block.name{)}block.input{("(

= run_tool)block.name, block.input( :"if block.name == "final_answer

inal: }block.input['answer'[{"( return block.input["answer"[ print)f"

Observation: }result{"( {(tool_results.append ,"type": "tool_result" ,tool_use_id": block.id" content": result" )}

)}"role": "user", "content": tool_results{( ّ("️⚠ تجاوز الحprint )"د األقصى للجوالت

return None :"__if __name__ == "__main "(answer = agent_loopاحسب ()4 / 108( + )23 * 47 ==========f"\n(printاإلجابة)"}answer{ : شرح بالعربية ،خطوة خطوة: 
- التعريفات :داتان فقط —  calculatorو.final_answer الثانية هي خدعة شائعة إلخبار النموذج كيف يُأنهي. ي eval .خطير في اإلنتاج — استخدم 
- :run_toolتنفيذ األداة الفعل ّ مكتبة  simpleevalو .numexpr 
- :agent_loopقلب الوكيلfor turn in . ( range)max_turnsهو ما يجعله "حلقة". ي. max_turns=10حدّ مان ساس ّ 
- شرط اإلنهاء الناعم final_answer :يُأعيد  Noneفيُأرجع البرنامج اإلجابة. 
- شرط اإلنهاء الصلب max_turns :تجاوز. ي"stop_reason != "tool_use : 
- شرط اإلنهاء التلقائ ّ قرر الردّ مباشرةً). (النموذج ّ

سترى في. في البيئةANTHROPIC_API_KEY  ستحتاج إلى:شغّل هذا اآلن . ث ّم اإلجابة النهائيّة، المالحظة، الفعل:كل جولة

ما الذي ستراه بالضبط؟3.4 ]")4 / 108( + )23 * 47(  على "احسبTRACE: minimal_agent.py[

─────────────────────────────────────────── :Action: calculator){'expr': '47 * 23'}( Observation ]Turn 1[ :Action: calculator){'expr': '108 / 4'}( Observation ]Turn 2[ 27.0 :Action: calculator){'expr': '1081 + 27'}( Observation ]Turn 3[ Final: 1108 ✅ ]Turn 4[ 1108 :========== اإلجابة

─────────────────────────────────────────── الحظ Claude :لم يحسب من ر سه (ولو كان يستطيع) .ألنّنا عطيناه داة، استخدمها .هذا سلوك مرغوب :نريد للوكيل ن يعتمد على دواته الحقيقيّة ال على ذاكرته.

3.5شروط اإلنهاء — تفصيل دقيق ثالثة نواع:

إنهاء صلب ()Hard Stop شرط ال يقبل التفاوض max_turns - :تجاوز - .خطأ غير قابل لالسترجاع من داة signal.SIGTERM - .من ال ُأمش ِّغّل.

إنهاء ناعم ()Soft Stop ُأقرر بنفسه - :استدعاء stop_reason - .final_answer النموذج ي ّ == " "end_turnبدون .tool_use

إنهاء بالميزانيّة ()Budget Stop ي - :مجموع التوكنات ال ُأمستخدَمة تجاوز حدّا ً معيّناً - .التكلفة بالدوالر شرط اقتصاد ّ تجاوزت سقفاً - .الزمن المنقضي تجاوز.

ليسmax_turns  االكتفاء بـ. يجب ن يكون لديك األنواع الثالثة،في اإلنتاج .ًكافيا

إضافة الميزانيّة إلى الحلقة3.6 dget)user_message, max_turns=10, max_cost_usd=0.50(

s = [}"role": "user", "content": user_message{[ total_cost = 0.0 )ّق من التوثيق تحق،ّة (افتراضيSonnet 4.6  أسعار# INPUT_COST = 3.00 / 1_000_000

# $/token OUTPUT_COST = 15.00 / 1_000_000 :for turn in range)max_turns( :if total_cost > max_cost_usd

_cost:.4f{$( ّة "️⚠ تجاوز الميزانيf(print return None (response = client.messages.create ,"model="claude-sonnet-4-6 ,max_tokens=1024

,tools=TOOLS messages=messages ) ّة #تحديث الميزاني += response.usage.input_tokens * INPUT_COST response.usage.output_tokens * OUTPUT_COST

{{[ tokens: in=}response.usage.input_tokens {output_tokens{ cost=$}total_cost:.4f

... #باقي الحلقة كما سبق ما الذي ستراه :سترى التكلفة تتراكم مع ك ّل جولة .سؤال بسيط قد يكلّف ،$0.005 سؤال معقّد بـ  8جوالت قد يكلّف  .$0.20وهذه رقام تجريبيّة فقط؛ في اإلنتاج تكون على.

3.7سج ّل تنفيذ كامل — البحث عن سكّان صنعاء اآلن سنطبّق الحلقة على مه ّمة كثر تعقيداً ،تتطلّب بحثا ً ويبيّا ً ومقاطعة مصادر. [" — TRACE: research_agentكم س ّكان صنعاء وما مصادر رقامك؟"]

─────────────────────────────────────────── :Action . سأبحث. السؤال له شقّان — العدد ومصادره:Thought ]Turn 1[ :web_search)"Sanaa Yemen population 2026"( Observation "...Sanaa, capital of Yemen — 3.2M )2026 est( UN-Habitat" .ً حتاج مصدرا ً ثانيا.UN-Habitat : مصدر ّول:Thought ]Turn 2[ Action: web_search)"Yemen census Sanaa population"( Observation: "World Bank: Sanaa metro area approximately "...3.1M )2024( حتاج. فارق صغير،3.2M و3.1M : مصدران مختلفان:Thought ]Turn 3[ Action: web_search)"CIA factbook Yemen Sanaa"( .ثالثا ً للتأكيد "...Observation: "Estimated population of Sanaa: 3.0-3.3M سأعطي المتوسّط مع.)3.3M-3.0(  ثالثة مصادر متّسقة:Thought ]Turn 4[ مليون نسمة3.2-3.1 ("صنعاء حواليAction: final_answer .المصادر CIA ،)3.1M, 2024(  البنك الدولي،UN-Habitat )3.2M, 2026( :حسب )".Factbook )3.0-3.3M(

─────────────────────────────────────────── ما الذي تعلّمناه؟ الوكيل قام بـ التقاطع بين المصادر بدون ن نطلب منه ذلك . التأ ّمل في ك ّل جولة+  هذا سلوك ناشئ من الحلقة.ًصراحة

ً  سج ّل فشل — حين تَدور الحلقة عبثا3.8 ] يدور في حلقة ال نهائيّةTRACE: agent[

─────────────────────────────────────────── Action: web_search)"Sanaa"( . سأبحث:Thought ]Turn 1[ . سأبحث:Observation: ERROR: API rate limit ]Turn 2[ Thought Action: web_search)"Sanaa"( Observation: ERROR: API rate Action: web_search)"Sanaa"( . سأبحث:limit ]Turn 3[ Thought )max_turns (يستمر حتى ... Observation: ERROR: API rate limit ّ

─────────────────────────────────────────── . لم يتعلّم من الفشل.مرات ّ كرر نفس الفعل بنفس ال ُأح ّجة عشر ّ  الوكيل:التشخيص ث ّم ادفعه إلى،مرتين فقط بنفس ال ُأح ّجة ّ  كَشف التكرار — اتركه يحاول:الح ّل :system prompt استراتيجيّة بديلة في الـ :if previous_action == current_action repetition_count += 1 :if repetition_count >= 2 ّ حقن رسالة في السجل# {(messages.append ,"role": "user"

ً ّب نهجا جر.ّر نفس الفعل "ال تكر:"content" )} ّ  مخ3.9 ASCII طط الحلقة — صيغة بصريّة وصيغة ┐────────────────────────────────────────────┌ │

user_message │ ┘─────────────────────────────┬──────────────└ ↓ ┐──────────────┌ │

build │ │ messages │ ┘───────┬──────└ ↓ ┐──────────────────────────┌ │

:for turn in 1..max │ │ ┐──────────────┌ │ │ │ │ │ │ ┘───────┬──────└

│ │ ↓ │ │ ┐──────────────┌ │ call LLM │ │ │ ?stop_reason │ │

└──┬───────┬───┘ │ │ │tool_use│end_turn │ │ ↓ ↓ │ │ return run tool

│ │ │ │ │ └────► loop back │ └──────────────────────────┘

</div>

---

[← Ch 1](chapter-01.md) · [Home](README.md) · [Ch 3 →](chapter-03.md)
{% endraw %}
