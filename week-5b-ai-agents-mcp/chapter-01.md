# الفصل الأوّل · Chapter 1

{% raw %}

**ما هو الوكيل الذكيّ ومتى نحتاجه**  
*What an AI Agent Is and When We Need One*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1.1 (★) — 20 min
)

**Goal:**  Distinguish agent from assistant.

**Task:**  Pick three commercial products that call themselves "AI agents." For each, draw a small chart marking: real loop? tools? self-termination? Verdict: agent or assistant? Behavioral success criteria: - Three named commercial products. - Clear classification (no "maybe agent" verdict(. - Written justification. 

### Exercise 1.2 (★) — 25 min
)

**Goal:**  Identify when not to build an agent.

**Task:**  Think of five daily tasks in your work or studies. For each, answer: would an agent be the right solution? Why or why not? Success criteria: - At least two of five must be "no" — pick simpler alternatives. - At least one economic justification ("not worth the cost"(. 

### Exercise 1.3 (★★) — 50 min
)

**Goal:**  Write a technical card for a hypothetical agent.

**Task:**  Pick a domain )email management, academic research, WhatsApp customer service...). Write a onepage

document defining:

goal, allowed tools, termination conditions, budget cap, permission policy. File: agent_card_v1.md Success criteria: - At least three named tools with JSON Schema for each. - At least two termination conditions. Explicit budget cap in dollars per task. - Explicit permission policy (what is asked? what is automatic?(. 

### Exercise 1.4 (★★★) — 100 min
)

**Goal:**  Practical assistant-vs-agent comparison on a real task.

**Task:**  Pick a research question that needs multi-step web search (e.g., "What is the average Python developer salary in UAE, KSA, and Egypt — and which is highest relative to cost of living?"). Pose it twice: (1) as a single

Claude call, (2) via an agent platform )Claude Code or Cursor Agent). Log everything. Files: assistant_run.md and agent_run.md Success criteria: - Full logs for both experiments. Compute the call count and estimated cost for each. Write a 200-word analysis: when is the agent worth the extra cost?

1.9 Self-Assessment Before moving to Chapter 2, confirm: 
- [ ] I can define an agent in one sentence without looking at the book. 
- [ ] I can classify a product as chatbot/assistant/agent. 
- [ ] I can name two real cases where you should not build an agent. 
- [ ] I can explain why a smarter agent is not necessarily a better one.

1.10 To the Next Chapter In Chapter 2 we dive into the technical foundation of every agent: tool calling. We will learn how Claude knows when to call a tool, how to write JSON Schema that guides the model, and how to handle the full request/response/result/final cycle. Without mastering Chapter 2, you cannot build any agent of value. Take time on its exercises.

Chapter 2: Tool Calling — The Foundation ﴿ And We sent down iron, wherein is great might and benefits for mankind. ﴾ [Al-Hadid: 25]

Tools are the iron that gives an agent its strength. They carry both might and benefit. Choose and bound them well — agent and user alike profit; neglect their bounds — both suffer.

2.1 The Mental Model: Tool Call as Structured Output Before any code, fix this misunderstanding: a language model cannot execute code. It only generates text. What really happens during a "tool call": 1. You send Claude a user message + a list of available tools (as JSON Schema(. 2. Claude generates text. That text might be a special JSON message saying: "I want to call the search tool with query="Sanaa"." 3. You )not Claude) parse that JSON and call your local function. 4. You return the function's result to Claude in the next call. 5. Claude decides: another tool call? or final answer? A tool is not something the model executes. A tool is a form of structured output the model generates, which you then execute.

This understanding alone solves 80% of beginner problems.

2.2 Anthropic Tool Calling import anthropic client = anthropic.Anthropic)(

tools = [ } "name": "get_weather", "description": "Get current weather for a c "input_schema": } "type": "object", "properties": } "city": } "type": "string",

"description": "City name in En {, "unit": } "type": "string",

"enum": ["celsius", "fahrenheit "default": "celsius" { {, "required": ["city"[ { { [

response = client.messages.create( model="claude-sonnet-4-6", max_tokens=1024, tools=tools, messages=[

}"role": "user", "content": "What is the te [ (

print(response.stop_reason) print(response.content)

Explanation: One tool get_weather defined with name, description, input_schema )standard JSON Schema). Pass tools via tools=. Claude decides: text reply, or tool call. What you will see: if Claude chose a tool call, response.stop_reason

== "tool_use", and response.content contains a tool_use block with name and input.

2.3 The Full Multi-Turn Cycle A tool call is not one round-trip — it is at least three messages: user → Claude ↓ (replies with tool_use( Claude → you execute the tool ↓ you → Claude (with tool_result) ↓ Claude → user )final answer)

from anthropic import Anthropic client = Anthropic)(

messages = [}"role": "user", "content": "Sana'a wea response = client.messages.create( model="claude-sonnet-4-6", max_tokens=1024, tools=tools, messages=messages )

messages.append)}"role": "assistant", "content": re if response.stop_reason == "tool_use": for block in response.content: if block.type == "tool_use": if block.name == "get_weather":

result = fetch_weather_actually(blo messages.append)} "role": "user", "content": [} "type": "tool_result",

"tool_use_id": block.id, "content": str(result) {[ {(

final = client.messages.create) model="claude-sonnet-4-6", max_tokens=1024, tools=tools, messages=messages ( print)final.content[0[.text) Run this now: define fetch_weather_actually to return a constant. You will see Claude produce a clean naturallanguage final answer based on the tool result.

2.4 OpenAI Tool Calling Same concept, slightly different shape: from openai import OpenAI

client = OpenAI)(

tools = [} "type": "function", "function": } "name": "get_weather", "description": "Get current weather", "parameters": } "type": "object",

"properties": }"city": }"type": "string "required": ["city"[ { { {[

response = client.chat.completions.create( model="gpt-4.1", messages=[}"role": "user", "content": "Sana'a w tools=tools ) Key differences:

Feature Anthropic OpenAI Block name tool_use Schema location Result message role Parallel tools

tool_call input_schema user, tool_result yes function.parameters

tool yes 2.5 The JSON Schema You Must Master JSON Schema is a contract between you and the model. The clearer it is, the fewer the model's mistakes. } "type": "object", "properties": } "query": }

"type": "string", "description": "Search text, English, as deta {, "max_results": } "type": "integer", "minimum": 1, "maximum": 20, "default": 5 {, "language": } "type": "string", "enum": ["ar", "en", "fr"[ { {, "required": ["query"[ { Golden rules: 
- Use enum instead of free strings whenever possible. 
- Write description for every field, even obvious ones.

- Use minimum/maximum/maxLength to bound values. 
- Keep required measured — too much breaks the model, too little produces hallucination.

2.6 Why Description Matters More Than Name Empirically: name your tool tool_a with a clear description, vs. search_database with no description, and Claude picks the first when its description fits. The model reads everything, but description drives ~70% of selection decisions. Bad:

"description":

"description":

"search "Search the tool"

Good:

public web using Brave Search. Returns top 5 results with title,

URL, snippet.

Use when you need current information not in training data, or to verify facts across sources."

2.7 A Multi-Tool Trace ]TRACE:

Agent uses tools in one conversation[ ─────────────────────────────────────────── ]Turn 1[ User: "If 3.2M people in Sana'a earn $800 average, what is total income?" ]Turn 2[ Thought: Three numbers. Verify Sana'a population first. Then average income. Then a calculator. Action: get_current_time)( Observation: "2026-04-28" ]Turn 3[ Thought: Date context set. Population: Action: web_search("Sanaa population 2026"( Observation: "3.2M (2026 estimate)..." ]Turn 4[ Thought: 3.2M confirmed. Average income: Action: web_search("Yemen GDP per capita 2026") Observation: "Yemen GDP per capita ~$650-800 (2025)" ]Turn 5[ Thought: User assumed $800. I'll calculate. Action: calculator("3200000 * 800") Observation: "2560000000"

]Turn 6[ Thought: ~$2.56B. I'll add a caveat. Final: "Assuming $800 per person and 3.2M residents, total ≈ $2.56B. Note: real avg income in Yemen is lower )$650-800), so actual total may be

smaller."

─────────────────────────────────────────── 2.8 Failure Trace — Hallucinated Argument ]TRACE:

Agent invents an email address[ ─────────────────────────────────────────── ]Turn 1[ User: "Send the sales report to Mohammed" ]Turn

2[ Thought:

I'll use send_email send_email(to="mohammed@example.com", Action:

subject="Sales Report"( Observation: ERROR: Project not specified. No "Mohammed" in address book. ]Turn 3[ Thought: Maybe mohammed.alakwaa@... ? Action: send_email(to="mohammed.alakwaa@example.com") Observation: ERROR: Unknown address.

]Turn 4[ Thought:

I'll guess.

Action:

send_email(to="muhammad@gmail.com") Observation: ❌ Sent to the

wrong person!

─────────────────────────────────────────── What happened? The agent hallucinated an email. Solution )Chapter 10): never let the agent guess identifiers; require a lookup_contact tool before any send.

2.9 Where Tool Calling Fails Four steady patterns: 1. Hallucinated arguments — as above. Fix: read/lookup tools precede write tools. 2. Wrong tool selection — calls web_search when context is enough. Fix: improve descriptions. 3. Premature stopping — answers before search is done. Fix: prompt rules for when stopping is allowed. 4. Infinite repetition — calls the same tool with same args dozens of times. Fix: max_turns + repetition detection.

2.10 Chapter 2 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

1.8

## تمارين الفصل ّ
 تمرين ( 1.1الصعوبة — ★ :الوقت المتوقّع 20 :دقيقة)

**الهدف:** التمييز بين الوكيل والمساعد.

**المهمّة:** اختر ثالث منتجات تجاريّة شائعة تَدّعي أنّها " ."AI agentsلك ّل ّ مخططا ً صغيرا ً يُحدّد :هل لديه حلقة فعليّة؟ هل لديه واحد منها ،ارسم يقرر متى ينتهي؟ خالصة agent :أم assistant؟ أدوات؟ هل ّ السلوكي للنجاح - :تحديد ثالثة منتجات تجاريّة محدّدة ب سمائها- . المعيار ّ مبرر وضوح في تصنيف ك ّل منتج (ال جواب "ربّما  - .)"agentوجود ّ مكتوب للتصنيف. تمرين ( 1.2الصعوبة — ★ :الوقت المتوقّع 25 :دقيقة)

**الهدف:** تحديد متى ال يجب بناء وكيل.

**المهمّة:** ف ّكر في خمس مها ّم يومية في عملك أو دراستك .لك ّل واحدة ،أَجب ي هو الح ّل المناسب؟ ولماذا؟ على السؤال :هل وكيل ذك ّ

السلوكي للنجاح - :عند ا ق ّل ،اثنتان من الخمس مها ّم يجب أن المعيار ّ ي تكون إجابتك "ال" — استبعد الوكيل واختر بدائل أبسط - .تبرير اقتصاد ّ واحد على ا ق ّل (التكلفة ال تستحق). تمرين ( 1.3الصعوبة — ★★ :الوقت المتوقّع 50 :دقيقة) ي.

**الهدف:** كتابة "بطاقة عرض" تقنيّة لوكيل افتراض ّ ي ،خدمة عمالء عبر

**المهمّة:** اختر مجاالً يه ّمك (إدارة بريد ،بحث أكاديم ّ .)...WhatsAppاكتب وثيقة من صفحة واحدة تحدّد للوكيل :الهدف، ا دوات المسموح بها ،شروط ا نهاء ،حدّ الميزانيّة ،سياسة ا ذن. الملفagent_card_v1.md : السلوكي للنجاح - :ذكر ثالث أدوات على ا ق ّل ب سمائها وعقد المعيار ّ JSON Schemaلك ّل منها - .تحديد شر َطي إنهاء على ا ق ّل (مثالً" :بعد 5خطوات" " +حين يقول  - .)"final_answerتحديد ح ّد ميزانيّة صريح بالدوالر للمه ّمة الواحدة - .تحديد سياسة إذن صريحة (يس ل قبل ماذا؟ يفعل ماذا تلقائيّاً؟). تمرين ( 1.4الصعوبة — ★★★ :الوقت المتوقّع 100 :دقيقة)

**الهدف:** مقارنة عمليّة بين  assistantو agentعلى مه ّمة حقيقيّة.

ي يحتاج إلى بحث ويب متعدّد الخطوات (مثل:

**المهمّة:** اختر سؤال بحث ّ مطور  Pythonفي ا مارات والسعودية ومصر ،وأيّها "ما متوسط راتب ّ مرتين: أعلى نسبيّا ً مقابل تكلفة المعيشة؟") .اطرح السؤال على ّ Claude صة وكيل ( Claude Codeأو ( )1كاستدعاء واحد )2( ،عبر من ّ .)Cursor Agentس ّجل الفرق. الملفّان assistant_run.md :و agent_run.md السلوكي للنجاح - :حفظ سج ّل كامل لكلتا التجربت َين - .حساب عدد المعيار ّ االستدعاءات والتكلفة التقديريّة لك ّل منهما - .كتابة فقرة تحليليّة من 200 ّ يستحق الوكيل تكلفته ا ضافيّة؟ كلمة على ا ق ّل تُجيب :متى

1.9تقييم ذاتي قبل ن تنتقل إلى الفصل الثاني ،تأ ّكد: عرف الوكيل في جمل ٍة واحدة دون ن نظر إلى الكتاب. 
- [ ] ستطيع ن ّ 
- [ ] ستطيع ن ُأميّز  chatbotو assistantو agentفي منتج معروض ي. عل ّ 
- [ ] ستطيع ن ذكر مثالين من الواقع لما يجب ّأال يُأبنى كوكيل.

- [ ] ستطيع ن شرح لماذا "الوكيل األذكى" ليس بالضرورة "الوكيل األفضل".

1.10إلى الفصل القادم التقني لك ّل وكيل :استدعاء األدوات في الفصل الثاني ،سنغوص في األساس ّ ( .)Tool Callingسنتعلّم كيف يعرف  Claudeمتى يستدعي داة ،وكيف نكتب JSON Schemaيجعل النموذج يستدعي ما نريد ،وكيف نتعامل مع الدورة ي → استجابة نهائيّة). الكاملة (طلب → استجابة → ردّ نموذج ّ ي وكيل ذي قيمة .خذ وقتك في تمارينه. بدون إتقان الفصل الثاني ،لن تستطيع بناء ّ

الفصل الثاني :استدعاء األدوات — األساس اس ﴾ س َ ﴿ َوأَنزَ ْلنَا ْال َحدِيدَ فِي ِه بَ ْ ٌ شدِيدٌ َو َمنَافِ ُع ِللنَّ ِ [الحديد]25 :

قوت َه .منها بأس شديد ،ومنها منافع .فإن األدوات هي الحديد الذي يُأعطيه الوكيل ّ فرطت في حدودها — حسنت اختيارها وضبطها — انتفع وانتفع المستخدم؛ وإن ّ فسدت و فسد.

الذهني :األداة كـ "ُ Promptم َهيكَل" 2.1النموذج ّ ي كود ،ال بدّ من إصالح فهمك لما يحدث فعالً عند "استدعاء قبل ن تنظر إلى ّ األداة" (.)Tool Call صاً .ما يحدث فعالً هو: ي ال يستطيع تنفيذ كود .هو فقط يولّد ن ّ النموذج اللغو ّ .1تُأرسل نت إلى  Claudeرسالة المستخدم  +قائمة باألدوات المتاحة (كـ .)JSON Schema

صة صاً ،وقد يكون هذا النص على شكل رسالة  JSONخا ّ ّ Claude .2يولّد ن ّ تقول " :نا ريد استدعاء األداة  searchبال ُأح ّجة .""query="Sanaa .3أنت (وليس  )Claudeتستلم هذه الرسالة ،وتقر الـ  ،JSONوتستدعي دالّتك المحلّية الفعليّة. .4تأخذ نتيجة الدالّة ،وتُأعيدها إلى  Claudeفي المكالمة التالية. يقرر :هل ستدعي داة خرى؟ م عطي اإلجابة النهائيّة؟ ّ Claude .5 األداة ليست شيئا ً يُن ِفّذه النموذج .األداة شك ٌل من أشكال الـ structured outputيُو ِلّده النموذج ،ث ّم تُن ِفّذه أنت. هذا الفهم وحده يح ّل  %80من المشاكل التي يقع فيها المبتدئون.

2.2شكل استدعاء األدوات في Anthropic المثال الكامل الستدعاء داة عند :Anthropic import anthropic

)(client = anthropic.Anthropic [ = tools { ,"name": "get_weather"

"احصل على الطقس الحالي لمدين:"description" { :"input_schema" ,"type": "object" { :"properties" { :"city" ,"type": "string"

"اسم المدينة بال:"description" ,} { :"unit" ,"type": "string"

um": ["celsius", "fahrenheit"[" "default": "celsius" } ,} required": ["city"[" } } [

(response = client.messages.create ,"model="claude-sonnet-4-6 ,max_tokens=1024 ,tools=tools [=messages

"كم درجة الحرار:"role": "user", "content"{ [ )

print)response.stop_reason( print)response.content( name  بحقولget_weather عرف داة واحدة ّ ِّ  نُأ:شرح بالعربية JSON  الحقل األخير هو.input_schema وdescriptionو إن كان يريدClaude ُأقرر ّ  في،=tools مرر األدوات في ّ  ث ّم نُأ.ي ّ  قياسSchema .ي مباشرة م استدعاء األداة ّ الردّ الن ّ ص ّ ، استدعاء األداةClaude قرر فإن ّ ماذا ستراه؟ إذا "tool_use"  سيكونresponse.stop_reason فيهاtool_use  ستحتوي على كتلة من نوعresponse.contentو .) (ال ُأحججinput وname

2.3الدورة الكاملة في عدّة جوالت استدعاء األداة ال يكتمل في طلب واحد ،بل في دورة من ثالث رسائل على األق ّل: المستخدم

→ Claude → Claude ↓ (يرّ د بـ )tool_use ّذ األداة أنت تنف ↓ أنت

→ ُأعيد إليه )tool_result ( Claudeأ ↓ Claude → ّة) المستخدم (اإلجابة النهائي

الكود: from anthropic import Anthropic )(client = Anthropic " :"role": "user", "content"{[ = messagesما طقس صنع

#الجولة األولى Claude :يطلب استدعاء أداة (response = client.messages.create ,"model="claude-sonnet-4-6

,max_tokens=1024 ,tools=tools messages=messages ) ّ ّ نضيف ر# إلى السجلClaude د

}"role": "assistant", "content": response.content{( َ # َص هل طلب أداة نفح :"if response.stop_reason == "tool_use َ # tool_use نستخرج كتلة :for block in response.content :"if block.type == "tool_use tool_name = block.name tool_input = block.input tool_use_id = block.id ّ ّ )ّة محلي (دالة ّة ّذ األداة الفعلي هنا ننف# :"if tool_name == "get_weather

eather_actually)tool_input["city"[(

ُأ# Claude نعيد النتيجة إلى {(messages.append ,"role": "user" [ :"content" { ,"type": "tool_result"

,tool_use_id": tool_use_id" content": str)result(" } [ )} ّ يرClaude : الجولة الثانية# ّة د بإجابة نهائي (final = client.messages.create ,"model="claude-sonnet-4-6 ,max_tokens=1024 ,tools=tools messages=messages )

print)final.content[0[.text(

شغّل هذا اآلن :ستحتاج إلى تعريف fetch_weather_actually ي شكل (حتى لو returnت قيمة ثابتة) .ستالحظ ّن  Claudeسيُأرجع جملة بأ ّ نهائيّة طبيعيّة مبنيّة على ما عطيت َه إيّاه.

2.4شكل استدعاء األدوات في OpenAI المفهوم نفسه ،الشكل مختلف قليالً: from openai import OpenAI

)(client = OpenAI [ = tools { ","type": "function "{ :"function ","name": "get_weather

"" :"descriptionاحصل على الطقس الحالي", "{ :"parameters ","type": "object "{ :"properties

city": }"type": "string"{" ,} required": ["city"[" } } } [ (response = client.chat.completions.create ,"model="gpt-4.1

"طقس صنعا:"role": "user", "content"{[=messages tools=tools )

print)response.choices[0[.message.tool_calls( :الفروق الجوهريّة OpenAI

Anthropic الميزة tool_call tool_use اسم الكتلة ّ input_schema المخطط موقع

function.parameters الميزة Anthropic إعادة النتيجة دعم األدوات المتوازية

OpenAI ,"role: "user "role: "tool tool_result نعم نعم الردود صية + الن ّ

نعم نعم األدوات معا ً JSON Schema 2.5الذي يجب أن تُتقنه JSON Schemaهو عقد بينك وبين النموذج .كلّما كان وضح ،ق ّل خطأ النموذج. مثلة شائعة: { ","type": "object "{ :"properties "{ :"query ","type": "string

ّ باللغة اإلنجليز، "نصّ البحث:"description" م،ية ,} { :"max_results" ,"type": "integer" ,minimum": 1" ,maximum": 20" default": 5" ,} { :"language" ,"type": "string" enum": ["ar", "en", "fr"[" ,} { :"filters" ,"type": "array" items": }"type": "string"{" } ,} required": ["query"[" }

الدروس الذهبيّة: الحر كلّما مكن. النص 
- استخدم  enumبدل ّ ّ 
- اكتب  descriptionلك ّل حقل ،حتى البديهيّة منها. 
- استخدم  maximum/minimumلألرقام وmaxLength للنصوص. 
- اجعل  requiredقائمة ذات طول مدروس — كثر مما يلزم يُأكسر النموذج ،ق ّل مما يلزم يهلوس.

2.6لماذا الـ  descriptionأه ّم من الـ name؟ تجربة عمليّة :لو س ّميت داتك  tool_aووضعت  descriptionواضحاً، وس ّميت خرى  search_databaseبدون  ،descriptionفإنّ Claude سيختار األولى عندما يَجد الـ  descriptionمطابقا ً للحاجة. النموذج يقر ك ّل شيءّ ، لكن الـ  descriptionهو ما يُأحدِّّد قرار االستدعاء بنسبة ~.70% اكتب  descriptionجيّداً: #سيّء: ""description": "search tool

:ّد جي# , or when verifying a fact across multiple sources"

سج ّل تنفيذ — مثال متعدّد األدوات2.7 ] دوات في محادثة واحدة3  يستخدمTRACE: Agent[

─────────────────────────────────────────── مليون نسمة من س ّكان صنعاء بالدوالر إذا كان3.2  "كم تساوي:User ]Turn 1[ "؟$800 متوسّط دخل الفرد ّوالً حتاج التأ ّكد من س ّكان.ي ثالثة رقام للعمل بها ّ  لد:Thought ]Turn 2[ :Action ]Turn 2[ . ث ّم آلة حاسبة. ث ّم من متوسّط الدخل.صنعاء "get_current_time)( ]Turn 2[ Observation: "2026-04-27 ]Turn 3[ : اآلن للسكان. سياق التاريخ معروف،ً حسنا:Thought ]Turn 3[ Action: web_search)"Sanaa population 2026"( ]Turn 3[ "...Observation: "Sanaa: 3.2M )2026 estimate( ]Turn 4[ : اآلن متوسّط دخل الفرد. مليون مؤ ّكدةThought: 3.2 ]Turn 4[ Action: web_search)"Yemen GDP per capita 2026"( ]Turn 4[ "Observation: "Yemen GDP per capita ~$650-800 )2025(

[ :Thought ]Turn 5المستخدم عطاني  $800كافتراض .سأحسب]Turn 5[ . :Action: calculator)"3200000 * 800"( ]Turn 5[ Observation ""2560000000 [ :Thought ]Turn 6حصلت على  2.56مليار دوالر .سأقدّم اإلجابةTurn[ . " :Final ]6إذا كان متوسّط دخل الفرد  $800وعدد الس ّكان  3.2مليون ،فالناتج ي في اليمن ق ّل ي يبلغ ~ 2.56مليار دوالر .مالحظة :متوسّط الدخل الفعل ّ اإلجمال ّ ي قد يكون ق ّل". ( ،)650-800$فالرقم الواقع ّ

─────────────────────────────────────────── 2.8سج ّل فشل — ماذا يحدث عندما يكسر العقد [ TRACE: Agentيهلوس ُأح ّجة]

─────────────────────────────────────────── [ " :User ]Turn 1رسل تقرير المبيعات لمحمد" [ :Thought ]Turn 2سأستخدم :send_email ]Turn 2[ Action send_email)to="mohammed@example.com", subject="Sales :Report", body="..."( ]Turn 2[ Observation: ERRORلم يُأحدَّد عنوان مشروع .ال يوجد "محمد" في دفتر العناوين.

[ :Thought ]Turn 3ربّما  ...@mohammed.alakwaa؟ []Turn 3 :Action (send_email)to="mohammed.alakwaa@example.com", ... [ :Observation: ERROR ]Turn 3العنوان غير معروف. [ :Thought ]Turn 4سأخ ّمن:Action ]Turn 4[ . [send_email)to="muhammad@gmail.com", ...( ]Turn 4 ❌ :Observationت ّم اإلرسال إلى الشخص الخطأ!

─────────────────────────────────────────── ماذا حدث؟ الوكيل هلوس عنوان بريد .هذا فشل خطير .الح ّل في الفصل العاشر :ال عرفات؛ يجب ن يستدعي داة lookup_contact تَدَع الوكيل يخ ّمن ال ُأم ّ ّوالً قبل ي إرسال.

2.9الحاالت التي يخفق فيها استدعاء األدوات ربعة نماط فشل ثابتة: .1هلوسة ال ُحجج ( :)Hallucinated argumentsكما في المثال عاله. الح ّل :دوات بحث/قراءة قبل دوات الكتابة. .2اختيار خاطئ لألداة :يستدعي  web_searchبينما السياق يكفي. الح ّل :تحسين الـ .description

.3التوقّف المبكّر :يُأقدّم إجابة قبل اكتمال البحث .الح ّل prompt :يُأحدّد متى يجوز التوقّف. المرات. .4التكرار الالنهائي :يستدعي نفس األداة بنفس ال ُأحجج عشرات ّ ّ الح ّل :حدّ قصى للجوالت  +كَشف التكرار.

</div>

---

[Home](README.md) · [Ch 2 →](chapter-02.md)
{% endraw %}
