# الفصل الرابع · Chapter 4

{% raw %}

**بروتوكول MCP**  
*The Model Context Protocol*

> LLM4Yemen · Track B · Week 5 · AI Agents and MCP  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 4.1 (★) — 30 min
( — Install SDK, run first server Install mcp. Copy 4.6 code. Run server. Run client (4.9). Confirm time appears in output. Success criteria: server raises

no exception; client receives get_current_time result. 

### Exercise 4.2 (★) — 35 min
) — Bind official Filesystem to Claude Desktop Install Claude Desktop. Add the filesystem server (point to a safe folder, not the home dir). Restart. Ask Claude to summarize a text file. Success criteria: Claude actually reads the file (not making up content); answer matches actual content.

### Exercise 4.3 (★★) — 75 min
) — Build a weather MCP server Write weather_mcp_server.py using a free weather API (OpenWeatherMap free tier works). Support

get_current_weather(city)

get_forecast(city, days).

and File:

weather_mcp_server.py Success criteria: server runs without error; get_current_weather works for five different cities; get_forecast supports 1-7 days; API errors return clear messages (no raised exception). 

### Exercise 4.4 (★★★) — 110 min
) — Real MCP server bound to Claude Desktop Build an MCP server backed by a local API )a JSON Server or SQLite). Support list_items, get_item, search_items. Bind to Claude Desktop. Test with 5 real

conversations.

Files:

local_data_mcp_server.py + claude_config.json Success criteria:

server actually bound to Claude Desktop; in test conversations, Claude calls at least 2 of the 3 tools; on no-result (empty search), the response is graceful; logs saved to a separate file.

4.13 Failure Lab Lab 4.A Scenario: A teammate bound the filesystem server but Claude Desktop does not respond to file requests. From the command line, the server seems healthy. Your task: Suggest three likely causes and how to diagnose each. What to discover: (1( wrong config path — confirm OSspecific path; (2) Claude Desktop not restarted after

edit; (3)

OS permissions )macOS asks special permissions for some folders).

4.14 Self-Assessment 
- [ ] I can explain in one sentence what MCP solves. 
- [ ] I know the difference between Tools, Resources, Prompts. 
- [ ] I can write a 40-line MCP server. 
- [ ] I have bound at least one server to Claude Desktop. 
- [ ] I know when to use stdio vs. HTTP.

4.15 To the Next Chapter In Chapter 5 we build the first complete MCP server from scratch — the second project of the book: a personal task list manager with on-disk persistence, error handling, logging, and bindings to Claude Desktop, Claude Code, and a custom Python client.

Chapter 5: Building Your First MCP Server From Scratch ﴿ And when it is said to them, "Do not cause corruption on the earth," they say, "We are but reformers." ﴾ [Al-Baqarah: 11]

Many MCP servers shipped in 2026 claim reform while causing harm. In this chapter you become a true reformer: clear, tested, secure, documented.

5.1 The Second Project: Task Manager Server We will build an MCP server that manages a personal task list. This is the second project of the book, extending through Chapter 12. State at this chapter: 
- Create, delete, update, list tasks. 
- Search tasks. 
- On-disk persistence (JSON file(. 
- Bound to Claude Desktop. We will later add: permission layer (Chapter 10); deployment as a service )Chapter 12).

5.2 Project Structure task_mcp_server/ ├── pyproject.toml ├── README.md ├── src/

│ └── task_mcp/ │ ├── __init__.py │ ├── server.py # entrypoint

│ ├── storage.py # JSON persistence │ └── models.py # Task, TaskList

└── tests/ └── test_storage.py 5.3 Data Model # src/task_mcp/models.py from dataclasses import dataclass, asdict from datetime import datetime from typing import Optional import uuid

@dataclass class

**Task:**  id: str title: str description: str = ""

status: str = "pending"

# pending | in_progres priority: str = "medium"

# low | medium | high created_at: str = "" completed_at: Optional[str[ = None

@classmethod def new)cls, title: str, description: str = "", return cls) id=str)uuid.uuid4)(([:8[, title=title, description=description, priority=priority,

created_at=datetime.utcnow)(.isoformat( (

def to_dict(self): return asdict)self) dataclass for simplicity; UUID shortened to 8 chars for readability; default pending.

5.4 Storage Layer # src/task_mcp/storage.py import json, os from pathlib import Path from typing import List, Optional from datetime import datetime from .models import Task

class TaskStorage:

def __init__)self, file_path: str = "~/.task_mc self.path = Path)os.path.expanduser)file_pa

self.path.parent.mkdir)parents=True, exist_ if not self.path.exists)(: self._write([[(

def _read(self) -> List[dict[: with open(self.path) as f: return json.load(f)

def _write(self, tasks: List[dict[):

with open)self.path, "w") as f:

json.dump(tasks, f, indent=2, ensure_as def list_tasks)self, status: Optional[str[ = No tasks = [Task)**t) for t in self._read)([ if status:

tasks = [t for t in tasks if t.status = return tasks def get_task(self, task_id: str) -> Optional[Ta for t in self._read)(: if t["id"[ == task_id: return Task(**t) return None

def create_task)self, title, description="", pr task = Task.new)title, description, priorit tasks = self._read)( tasks.append)task.to_dict)(( self._write(tasks( return task

def update_task)self, task_id, **changes): tasks = self._read)( for t in tasks: if t["id"[ == task_id: t.update(changes(

if changes.get("status") == "comple t["completed_at"[ = datetime.ut self._write(tasks) return Task(**t) return None

def delete_task)self, task_id): tasks = self._read)(

new_tasks = [t for t in tasks if t["id"[ != if len(new_tasks( > len(tasks): self._write(new_tasks) return True return False

def search)self, query):

q = query.lower)( return [ Task(**t) for t in self._read)(

if q in t["title"[.lower)( or q in t.ge [ Each write reads file, modifies, writes whole file. Inefficient for thousands of tasks; excellent for personal lists (> 1000(.

5.5 The MCP Server Itself # src/task_mcp/server.py from mcp.server.fastmcp import FastMCP from .storage import TaskStorage

mcp = FastMCP)"task_manager") storage = TaskStorage)(

@mcp.tool)( def create_task(title: str, description: str = "", priority: str = "medium") -> dict:

"""Create a new task.

Args: title: required, less than 200 chars description: optional priority: low | medium | high """ if not title.strip)(: return }"error": "title is empty"{ if len(title) > 200: return }"error": "title longer than 200"{ if priority not in ["low", "medium", "high"[:

return }"error": f"bad priority: }priority{ task = storage.create_task)title, description,

return }"success": True, "task": task.to_dict)(

@mcp.tool)( def list_tasks(status: str = ""( -> dict:

"""List tasks, optionally filtered by status.""

tasks = storage.list_tasks)status if status els return }"count": len)tasks), "tasks": [t.to_dic

@mcp.tool)( def get_task(task_id: str( -> dict: task = storage.get_task)task_id) if task is None:

return }"error": f"no task with id=}task_id return }"task": task.to_dict)({

@mcp.tool)(

def update_task_status)task_id: str, new_status: st if new_status not in ["pending", "in_progress", return }"error": "bad status"{

task = storage.update_task)task_id, status=new_ if task is None: return }"error": "no such task"{

return }"success": True, "task": task.to_dict)(

@mcp.tool)( def delete_task(task_id: str( -> dict: if storage.delete_task)task_id):

return }"success": True, "deleted_id": task return }"error": "no such task"{

@mcp.tool)( def search_tasks(query: str( -> dict: results = storage.search(query)

return }"count": len(results), "tasks": [t.to_d @mcp.resource)"tasks://all") def all_tasks_resource)( -> str: import json tasks = storage.list_tasks)(

return json.dumps)[t.to_dict)( for t in tasks[, ensure_ascii=False(

@mcp.prompt)( def daily_review)( -> str:

return ("Review all my pending tasks. Suggest p "based on importance. If a task has bee

"two weeks, suggest deleting or modifyi if __name__ == "__main__": mcp.run(transport="stdio") Six tools + a resource + a prompt. Each tool validates input. Errors are returned as JSON )do not throw).

5.6 Binding to Claude Desktop } "mcpServers": } "task_manager": } "command": "python",

"args": ["/absolute/path/to/.../src/task_mcp/ { { { 5.7 A Full Trace — Claude Uses the Task Server ]TRACE: User manages tasks through Claude Desktop[

─────────────────────────────────────────── ]User[ "Add task: review Week 5 book, high priority" ]Claude[ Action: create_task(title="review Week 5 book", priority="high") ]Server[ Result: {success: true, task: {id: "a3f1...", ...}} ]Claude[ "Added with id=a3f1. Want to add a description?" ]User[ "Yes: read two chapters per day, finish before Friday" ]Claude[ Action: get_task(task_id="a3f1..."( ]Server[ Result: {task: {...}} ]Claude[ Thought: task exists but I have no update_description tool. )Note: only update_task_status was provided.)

]Claude[ "I do not have a description-update tool. I will add it in

the next server version."

─────────────────────────────────────────── Lesson: update_task_status was insufficient. The minimal server reveals its gaps quickly. Natural. We will add a generic update_task in Exercise 5.4.

5.8 Graceful Error Handling Golden rule: never raise exceptions in an MCP server. Return error JSON. @mcp.tool)( def safe_tool(input_value: str( -> dict: try: result = risky_operation)input_value) return }"success": True, "result": result{ except ValueError as e:

return }"error": "bad input", "details": st except ConnectionError as e:

return }"error": "network error", "retry_af except Exception as e: import logging logging.exception("unexpected")

return }"error": "internal error, try later Why? Raising kills the server in the client's eyes. Returning a JSON error lets the model read and adapt.

5.9 Logging and Debugging Add logging early: import logging logging.basicConfig( level=logging.INFO,

format="%(asctime)s | %)levelname(s | %)message handlers=[logging.FileHandler)"/tmp/task_mcp.lo ) Critical: when using stdio, do not print to stdout/stderr. Any print)( breaks the protocol. Use a separate log file.

5.10 Testing with mcp-inspector Free testing UI:

npx @modelcontextprotocol/inspector python src/task Opens a web UI showing every tool, resource, allowing manual invocation, with logs. Use this before binding to Claude. If it works in inspector, it works in Claude.

5.11 Binding to Claude Code Claude Code uses the same MCP. Add to .claude/ mcp_config.json in your project: } "mcpServers": } "task_manager": } "command": "python", "args": ["src/task_mcp/server.py"[ {

{ { Then in Claude Code: /mcp connect task_manager.

5.12 Binding to a Custom Python Client import asyncio from anthropic import Anthropic

from mcp import ClientSession, StdioServerParameter from mcp.client.stdio import stdio_client

async def main)(: server_params = StdioServerParameters( command="python", args=["src/task_mcp/server.py"[ (

async with stdio_client)server_params( as )read async with ClientSession)read, write) as se await session.initialize)(

mcp_tools = )await session.list_tools)(

anthropic_tools = [ }"name": t.name, "description": t.d "input_schema": t.inputSchema{ for t in mcp_tools [ client = Anthropic)(

messages = [}"role": "user", "content": response = client.messages.create(

model="claude-sonnet-4-6", max_toke tools=anthropic_tools, messages=mes ( for block in response.content: if block.type == "tool_use":

result = await session.call_too block.name, arguments=block ( print)result.content[0[.text)

asyncio.run)main)((

5.13 Architecture — Full Server ┌─────────────────────────────────────────────────┐ │

task_mcp_server │ │ │ ┌──────────────────────────────────────────┐

│ │ │ │ │ │ │ └────────────────┬─────────────────────────┘ │

FastMCP framework │ │ (handles JSON-RPC, stdio transport)

│ │ │ │ ┌────────────────┴─────────────────────────┐ │ │ │ │

┌───────┐ ┌────────┐ ┌────────┐ │ │ │ │ │create │ │all │ │daily

│ │ │ │ │ │list │ │_tasks │ │_review │ │ │ │ │ │get │ └────────┘ └────────┘

│ │ │ │ │update │ │ │ │ │ │delete │ │ │ │ │ │search │ │ │ │ │

└───┬───┘ │ │ │ └───────┼──────────────────────────────────┘

│ Tools Resources Prompts │ │ │ │ ↓ │ ┌──────────────────────────────────────────┐

│ │ │ │ │ │ │ └──────────────────────────────────────────┘ │

TaskStorage │ │ (JSON file at ~/.task_mcp/tasks.json)

│ └─────────────────────────────────────────────────┘ 5.14 Failure Lab — Chapter 5

Lab 5.A Scenario: A teammate built a task MCP server. When bound to Claude Desktop, Claude sees no tools. Trace: 2026-04-28 12:01:00 INFO Server starting

Hello 12:01:00 INFO 2026-04-28 world! Tools 12:01:01 broken 2026-04-28

registered:

ERROR Connection Your task: Find why the connection broke. What to discover: the line Hello world! is not logging — it is print(( to stdout. That broke the stdio protocol.

Fix:

replace every print)(

with logger.info)).

5.15 Chapter 5 Exercises

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الرابع4.12
 ) دقيقة30 — ★( 4.1 تمرين . وت َشغيل ّأول خادمSDK  تثبيت:الهدف ث ّم شغّل. شغّل الخادم.4.6  انسخ كود.package mcp  ثبّت:المه ّمة . ت ّكد من ظهور الوقت في المخرجات.)4.9( العميل

ي  - .exceptionالعميل المعيار السلوكي للنجاح - :الخادم ال يَعطي أ ّ ّ يَستلم نتيجة .get_current_time تمرين  35 — ★( 4.2دقيقة) ي بـ .Claude Desktop

**الهدف:** ربط خادم  Filesystemالرسم ّ ضف خادم

**المهمّة:** ثبّت ( Claude Desktopإن لم يكن مثبَّتا ً) ،أ َ ِ filesystemإلى ا عدادات (مع تحديد مجلّد آمن ،ليس مجلّد المنزل كلّه)، صية. أ َ ِعد التشغيل ،واطلب من  Claudeتلخيص أحد ملفّاتك الن ّ الملف فعالً (ال يَختلق السلوكي للنجاح Claude - :يَقرأ المعيار ّ ّ ي. المحتوى) - .ا جابة ت َتطابق مع المحتوى الحقيق ّ تمرين  75 — ★★( 4.3دقيقة)

**الهدف:** بناء خادم  MCPيُجيب عن الطقس.

**المهمّة:** اكتب  weather_mcp_server.pyيَستخدم API ي للطقس ( OpenWeatherMapله طبقة مجانيّة) .يجب أن يَدعم مجان ّ أدات َينget_current_weather(city) : و).get_forecast(city, days الملفweather_mcp_server.py :

السلوكي للنجاح - :الخادم يَعمل بدون خط  - .ا داة المعيار ّ get_current_weatherت َعمل لخمس مدن مختلفة - .ا داة ي خط من  APIيُعاد كرسالة get_forecastت َدعم  7-1أيّام - .أ ّ خاص). واضحة (ال exception ّ تمرين  110 — ★★★( 4.4دقيقة) ي مرتبط بـ .Claude Desktop

**الهدف:** بناء خادم  MCPحقيق ّ ي (يمكن استخدام JSON

**المهمّة:** اكتب خادم  MCPيَتفاعل مع  APIمحلّ ّ ي أو  .)SQLiteيجب أن يَدعم,list_items : Serverمحلّ ّ .search_items ,get_itemاربطه بـ Claude Desktop واختبر مع  5محادثات حقيقيّة. الملف+ local_data_mcp_server.py : claude_config.json السلوكي للنجاح - :الخادم َموصول فعالً بـ .Claude Desktop المعيار ّ في  5محادثات اختبار Claude ،يستدعي على ا ق ّل  2من ا دواتالثالث - .في حالة عدم وجود نتيجة ( searchفارغ) ،الردّ َمفهوم- . ّ ملف مستق ّل. السجالت ( )logsمحفوظة في ّ

4.13مختبر الفشل — الفصل الرابع مختبر الفشل A.4 السيناريو :زميلك ربط خادم  filesystemلكن  Claude Desktopال يَستجيب لطلبات قراءة الملفّات .عند التشغيل من سطر ا وامر ،الخادم يبدو سليماً. مه ّمتك :اقترح ثالثة أسباب محت َملة وكيف تش ّخص ّ كالً منها. ما يجب أن تكتشفه .1 :مسار ا عدادات الخاطئ — ت ّكد من المسار الصحيح حسب نظام التشغيل .2 .عدم إعادة تشغيل Claude Desktop صة بعد التعديل .3 .أذونات نظام التشغيل ( macOSيَطلب تصاريح خا ّ لقراءة بعض المجلّدات).

4.14تقييم ذاتي 
- [ ] ستطيع شرح ما يحلّه  MCPفي جملة واحدة. 
- [ ] عرف الفروق بين  Toolsو Resourcesو.Prompts 
- [ ] ستطيع كتابة خادم  MCPبسيط بـ  40سطراً.

- [ ] ربطت خادما ً واحدا ً على األق ّل بـ .Claude Desktop 
- [ ] عرف متى ستخدم  stdioومتى ستخدم .HTTP

4.15إلى الفصل القادم األول من نت اآلن ت َفهم  .MCPفي الفصل الخامس سنَبني خادم  MCPالكامل ّ الصفر — المشروع الثاني للكتاب :خادم إلدارة قائمة مها ّم شخصيّة ،مع persistenceعلى القرص ،ومعالجة خطاء ،و ،loggingوربطه بـ Claude خاص. Desktopو Claude Codeوعميل Python ّ

الفصل الخامس :بناء أول خادم  MCPمن الصفر ص ِل ُحونَ ﴾ ض قَالُوا ِإنَّ َما نَحْ نُ ُم ْ ﴿ َو ِإذَا قِي َل لَ ُه ْم َال ت ُ ْف ِسدُوا فِي ا ْ َ ْر ِ [البقرة]11 :

كثير من خوادم  MCPالمنشورة في  2026تَدّعي اإلصالح وهي ت َفسد .ست َتعلّم في خادم تكون فيه نت من ال ُأمصلحين فعالً :واضحُ ،أمختبَر ،آمن، هذا الفصل بناء ٍ موثَّق.

5.1المشروع الثاني :خادم إدارة المها ّم سنَبني خادم  MCPيُأدير قائمة مها ّم شخصيّة .هذا هو المشروع الثاني للكتاب ،يَمتدّ األوليّة في هذا الفصل: حتى الفصل الثاني عشر .حالته ّ عرض القائمة. 
- إنشاء مه ّمة ،حذفها ،ت َحديثهاَ ، 
- بحث في المها ّم. 
- persistenceعلى القرص (.)JSON file

.Claude Desktop 
- ربط مع النشر كخدمة (الفصل الثاني- .) طبقة اإلذن (الفصل العاشر- :ًسنُأضيف الحقا .)عشر

بنية المشروع5.2 /task_mcp_server pyproject.toml ──├ README.md ──├ /src ──├ /task_mcp ──└

│ init__.py__ ──├ │ server.py ──├ │ storage.py # JSON persistence ──├

│ models.py # Task، TaskList ──└ │ نقطة الدخول# /tests ──└ test_storage.py ──└

نموذج البيانات5.3 src/task_mcp/models.py # from dataclasses import dataclass, asdict from datetime import datetime from typing import Optional import uuid

dataclass@ :class Task id: str title: str "" = description: str "pending"

# pending | in_progress | completed priority: str = "medium"

# low | medium | high "" = created_at: str completed_at: Optional[str[ = None

classmethod@ escription: str = "", priority: str = "medium"( (return cls

,id=str)uuid.uuid4)(([:8[ ,title=title ,description=description ,priority=priority

(created_at=datetime.utcnow)(.isoformat )

:def to_dict)self( return asdict)self( . حرف للقراءة8 صر إلى َ  ُأمختUUID . للبساطةdataclass  نَستخدم:شرح .ً افتراضاpending حالة

طبقة التَخزين5.4 src/task_mcp/storage.py # import json import os from pathlib import Path from typing import List, Optional from .models import Task

:class TaskStorage elf, file_path: str = "~/.task_mcp/tasks.json"(

.path = Path)os.path.expanduser)file_path((

h.parent.mkdir)parents=True, exist_ok=True( :)(if not self.path.exists )[[(self._write

:def _read)self( -> List[dict[ :with open)self.path( as f return json.load)f(

:def _write)self, tasks: List[dict[( :with open)self.path, "w"( as f

tasks, f, indent=2, ensure_ascii=False(

lf, status: Optional[str[ = None( -> List[Task[ tasks = [Task)**t( for t in self._read)([ :if status

t for t in tasks if t.status == status[ return tasks get_task)self, task_id: str( -> Optional[Task[ :)(for t in self._read :if t["id"[ == task_id return Task)**t( return None

create_task)self, title: str, description: str iority: str = "medium"( -> Task

sk = Task.new)title, description, priority( )(tasks = self._read tasks.append)task.to_dict)(( self._write)tasks( return task

elf, task_id: str, **changes( -> Optional[Task[ )(tasks = self._read :for t in tasks :if t["id"[ == task_id t.update)changes(

changes.get)"status"( == "completed [ = datetime.utcnow)(.isoformat self._write)tasks( return Task)**t( return None

:def delete_task)self, task_id: str( -> bool )(tasks = self._read = [t for t in tasks if t["id"[ != task_id[ :if len)new_tasks( > len)tasks( self._write)new_tasks( return True return False

:def search)self, query: str( -> List[Task[ )(q = query.lower [ return )(Task)**t( for t in self._read or q in t.get)"description", ""(.lower [

هذا غير فعّال للمها ّم.ً ث ّم تكتبه كامال، تُأعدِّّله،الملف ك ّل عمليّة كتابة ت َقر:شرح ّ . مه ّمة) ممتاز1000 <(  لكن للقائمة الشخصيّة،الكثيرة

الفعلي MCP  خادم5.5 ّ src/task_mcp/server.py # from mcp.server.fastmcp import FastMCP from .storage import TaskStorage

mcp = FastMCP)"task_manager"( )(storage = TaskStorage )(mcp.tool@ ,"" = def create_task)title: str, description: str :priority: str = "medium"( -> dict .ّة جديدة """أنشئ مهم

:Args حرف200 ّ من أقل،ّّة (إلزامي عنوان المهم:title ّ وصف اختياري:description high  أوmedium  أوpriority: low

:Returns ُأنشَأة ّة الم والمهمid قاموس فيه """ :)(if not title.strip }" "العنوان فارغ:"error"{ return :if len)title( > 200

}" حرف200  "العنوان أطول من:"error"{ return :if priority not in ["low", "medium", "high"[

rity{ : غير صحيحerror": f"priority"{ return orage.create_task)title, description, priority(

eturn }"success": True, "task": task.to_dict)({ )(mcp.tool@ :def list_tasks)status: str = ""( -> dict َ ً ّ اختيار،ّ .مفلترة بالحالة يا َرض جميع المهام """ع

:Args ّ أو ح،ّ :دد اتركها فارغة لعرض الكل:status pending | in_progress | completed

""" status_filter = status if status else None tasks = storage.list_tasks)status_filter( { return ,count": len)tasks(" tasks": [t.to_dict)( for t in tasks[" }

)(mcp.tool@ :def get_task)task_id: str( -> dict َّ """.id محددة بـ ّة """احصل على تفاصيل مهم task = storage.get_task)task_id( :if task is None

"لم ُأerror": f"{ return _id{ ّة بـ َر على مهم يعث return }"task": task.to_dict)({

)(mcp.tool@ _task_status)task_id: str, new_status: str( -> dict ّ"""ح .ّة ِّث حالة مهم د

:Args ّة ّف المهم معر:task_id w_status: pending | in_progress | completed """ not in ["pending", "in_progress", "completed"[ }" غير صحيحerror": f"status"{ return

storage.update_task)task_id, status=new_status( :if task is None "لم ُأ:"error"{ return }"ّة َر على المهم يعث

eturn }"success": True, "task": task.to_dict)({ )(mcp.tool@ :def delete_task)task_id: str( -> dict """.id ّة بـ """احذف مهم :if storage.delete_task)task_id(

rn }"success": True, "deleted_id": task_id{ "لم ُأ:"error"{ return }"ّة َر على المهم يعث

)(mcp.tool@ :def search_tasks)query: str( -> dict ّ """.ّ بنصّ حر """ابحث في عناوين وأوصاف المهام ٍ results = storage.search)query(

{ return ,count": len)results(" tasks": [t.to_dict)( for t in results[" }

mcp.resource)"tasks://all"(@ :def all_tasks_resource)( -> str َ JSON """مورد """.ّ يحوي جميع المهام import json )(tasks = storage.list_tasks

on.dumps)[t.to_dict)( for t in tasks[, indent=2 )ensure_ascii=False

)(mcp.prompt@ :def daily_review)( -> str """.ّة للمراجعة اليوميprompt """قالب ّ ً ّ ("راجع جميع مهاreturn اقترح ترتيبا.المعلقة مي

ّ ً"بنا معلقة ألك ّة إن كانت مهم.ّية ء على األهم َ  اقترح حذفها أو،َين )".تعديلها "أسبوع

:"__if __name__ == "__main mcp.run)transport="stdio"( ّ :شرح بالعربية ك ّل داة ت َتحقّق من ال ُأمدخالت قبل.prompt +  مورد+ ست دوات .)exceptions  األخطاء تُأعاد كرسائل (ال ت َرمي.التنفيذ

Claude Desktop  ربط الخادم بـ5.6 :Claude Desktop ملف إعدادات ّ في { { :"mcpServers" { :"task_manager" ,"command": "python" [ :"args"

to/task_mcp_server/src/task_mcp/server.py/" [ } } } :و إن كان َمنشورا ً كحزمة

{ { :"mcpServers" { :"task_manager" ,"command": "uvx" args": ["task-mcp-server"[" } } }

يَستخدم خادمClaude —  سج ّل تنفيذ كامل5.7 المها ّم ]Claude Desktop  المستخدم يُأدير مها ّمه عبر:TRACE[

─────────────────────────────────────────── " ولويّة عالية، مراجعة كتاب األسبوع الخامس:ضف مه ّمة ِّ َ " ][المستخدم ,"="مراجعة كتاب األسبوع الخامسAction: create_task)title ]Claude[ :"priority="high"( ]Server[ Result: {"success": true, "task ,"status": "pending" ,"... "مراجعة كتاب:"id": "a3f1...", "title"} {{... ,"priority": "high"

[ُ " ]Claudeأضيفت بـ  .id=a3f1هل ت َودّ إضافة وصف؟" [المستخدم] "نعم :قراءة فصلَين ك ّل يوم ،االنتهاء قبل الجمعة" [:Action: get_task)task_id="a3f1..."( ]Server[ Result ]Claude }"{{...} :"task [ :Thought ]Claudeالمه ّمة موجودة ،سأُأحدِّّث الوصف( .الحظ :ليس عندنا داة ي شيء متاح و نعتذر) .update_descriptionسنَستخدم ّ [" ]Claudeليس عندي داة لتحديث الوصفُ .أحدّث ذلك في اإلصدار القادم من الخادم".

─────────────────────────────────────────── ما تعلّمناه؟ داة  update_task_statusلم ت َكن كافية .الحظ ّن الخادم ي .سنُأضيف بَد بسيطا ً وبد يَكشف عن قَصور سريعاً .هذا طبيع ّ update_taskعام في تمرين .5.4

5.8معالجة األخطاء بأناقة رم  exceptionsفي خادم ِّ .MCPعد رسائل خطأ في .JSON قاعدة ذهبيّة :ال ت َ ِ @)(mcp.tool :def safe_tool)input_value: str( -> dict

:try result = risky_operation)input_value( return }"success": True, "result": result{ :except ValueError as e str)e(" ," غير صحيحerror": "input"{ return :except ConnectionError as e

ails": str)e(" ," "خطأ شبكة:"error"{ return :except Exception as e

َ  ولكن الstack trace ّل الـ تكشفها للنموذج سج# import logging )"ّع ("خطأ غير متوقlogging.exception }".ً حاول الحقا.ّ "خطأ داخلي:"error"{ return JSON  عند إعادة. يَختفي الخادم من نظر العميل،exception  عند رمي:السبب . النموذج يقر الخطأ ويُأعالجه،خطأ

Debugging  وLogging 5.9 :server.py  في بدايةlogging ضف ِّ َ import logging import sys

(logging.basicConfig ,level=logging.INFO rmat="%)asctime(s | %)levelname(s | %)message(s

lers=[logging.FileHandler)"/tmp/task_mcp.log"([ ) َ  ال# !logs  للـstdout/stderr تستخدم َ stdio # .يستخدمها للبروتوكول غير رسائلstdout ي شيء على ّ  ال تطبع،stdio  عندما ت َستخدم نقل:تنبيه مه ّم .ً منفصالlogs ملف ّ () ستُأكprint ي ّ  استخدم.سِّر االتصال ّ .البروتوكول

MCP Inspector  اختبار الخادم بـ5.10 :MCP  داة َم ّجانيّة الختبار خادمmcp-inspector

extprotocol/inspector python src/task_mcp/server.py :ت َفتح واجهة ويب تُأظهر .
- جميع األدوات المتاحة .
- جميع الموارد

.
- إمكانيّة ت َجريب ك ّل داة ب ُأمدخالت يدويّة .logs 
- الـ ،inspector  إن كان يَعمل في الـ.Claude استخدم هذه األداة قبل ربط الخادم بـ .Claude سيَعمل في

Claude Code  ربط الخادم بـ5.11 /claude. ضف إلى ِّ َ .MCP  يَستخدم نفس بروتوكولClaude Code : في ُأمجلَّد المشروعmcp_config.json { { :"mcpServers" { :"task_manager" ,"command": "python" args": ["src/task_mcp/server.py"[" } } } :Claude Code ث ّم في mcp connect task_manager/

خاص Python  ربط الخادم بعميل5.12 ّ my_app.py # import asyncio from anthropic import Anthropic

rom mcp import ClientSession, StdioServerParameters from mcp.client.stdio import stdio_client

:)(async def main (server_params = StdioServerParameters ,"command="python args=["src/task_mcp/server.py"[ )

th stdio_client)server_params( as )read, write( with ClientSession)read, write( as session )(await session.initialize

Anthropic  إلى صيغةMCP  تحويل أدوات# ls = )await session.list_tools)((.tools [ = anthropic_tools

{ ,name": t.name" ,description": t.description" input_schema": t.inputSchema" } for t in mcp_tools [

)(client = Anthropic :"role": "user", "content"{[ = messages

(response = client.messages.create ,"model="claude-sonnet-4-6 ,max_tokens=1024 ,tools=anthropic_tools messages=messages )

MCP session  عبرtool_use  تنفيذ# :for block in response.content :"if block.type == "tool_use

esult = await session.call_tool name, arguments=block.input ) print)result.content[0[.text(

asyncio.run)main)((

ّ  مخ5.13 معماري — الخادم الكامل طط ّ ┐─────────────────────────────────────────────────┌

│ task_mcp_server │ │ │ │ │ ┐──────────────────────────────────────────┌ │

FastMCP framework )handles JSON-RPC, stdio transport(

│ │ │ │ │ │ │ │ ┘─────────────────────────┬────────────────└

│ │ │ │ ┐─────────────────────────┴────────────────┌ │ Tools

Resources Prompts │ │ │ │ │ ┐────────┌ ┐────────┌ ┐───────┌ │

│ │ │ │ │ │ create │ │all │ │daily│ │ │ │ list │ │_tasks │ │_review│

│ │ ┘────────└ ┘────────└ │ │ │ get│ │ │ │ │ │ update│ │ │ │

│ │ delete│ │ │ │ │ │ search│ │ │ │ │ ┘───┬───└ │ │ │ ┘──────────────────────────────────┼───────└

│ ↓ │ │ │ ┐──────────────────────────────────────────┌ │ TaskStorage )JSON file at ~/.task_mcp/tasks.json(

│ │ │ │ │ │ │ │ ┘──────────────────────────────────────────└

│ ┘─────────────────────────────────────────────────└ مختبر الفشل —

</div>

---

[← Ch 3](chapter-03.md) · [Home](README.md) · [Ch 5 →](chapter-05.md)
{% endraw %}
