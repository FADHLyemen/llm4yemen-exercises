# الفصل التاسع · Chapter 9

{% raw %}

**تقييم أنظمة RAG**  
*Evaluating RAG Systems*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 25 min

**Goal:**  build a small golden test set.

**Requirements:**  Arabic PDF.

**Task:**  read the PDF yourself, write 20 questions with answers as

JSON:

]}"q":

"...", "ground_truth":

"..."{[. File: golden_set.json Success test: 
- 20 questions distributed: 10 easy, 6 medium, 4 hard. 
- Each reference answer written from the same text, not from your general knowledge. Hint: read a page, immediately write 3 questions about it. Reference: section 9.4.

### Exercise 2 (★) — 20 min

**Goal:**  run RAGAS on Project 1.

**Requirements:**  Project 1 working + golden_set.json.

**Task:**  modify your project to produce a file with question/ answer/contexts/ground_truth per question. Run RAGAS. Print the scores. File: eval_v1.py + notes/ch09-ex2-scores.md Success test: 
- 4 scores appear, ranging between 0 and 1. 
- Paragraph comment on which metric is weakest. Hint: RAGAS consumes tokens. For 20 questions, expect $0.5–$1. Reference: section 9.3.

### Exercise 3 (★★) — 45 min

**Goal:**  measure the impact of hybrid+rerank on the metrics.

**Requirements:**  Project 1 in two versions )basic + advanced) + golden set.

**Task:**  1. Run RAGAS on the basic version. 2. Run RAGAS on the advanced. 3. Write a report comparing the four scores with improvement percentages. 4. Suggest one next improvement. File: compare_versions.py + report.md Success test: 
- Five-row table (4 metrics + average(. 
- Improvement suggestion grounded in numbers. Hint: store results in DataFrame. Print as markdown. Reference: section 9.8.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a lightweight "agentic evaluator" for Project 2.

**Requirements:**  Project 2 + LLM-as-judge.

**Task:**  build agent_evaluator.py that: 1. Takes Project 2 and a 15-question set. 2. For each question, logs: tools called, count, time, answer. 3. Uses LLM-as-judge to evaluate: (a( the answer, (b) tooluse efficiency (did it need 5 calls when 2 sufficed?). 4. Produces a CSV report + summary. File: agent_evaluator.py + agent_eval.csv. Success test: 
- The report has an "extra_tools" column )yes/no). 
- Average tools per question computed. 
- At least one question reveals "agent over-use".

Hint:

AgentExecutor returns intermediate_steps containing each call. Reference: the full chapter + Chapter 8.

Self-assessment ☐ I know the difference between faithfulness and answer relevance in three sentences. ☐ I build a golden set of 30 questions in 90 minutes. ☐ I run RAGAS and read the results correctly. ☐ I diagnose any low metric and why. ☐ I know LLM-as-judge's risks and avoid them (different model, no length bias). And success is from God.

Chapter 10 — Building a RAG System for Islamic Content "Indeed, this Quran guides to that which is most upright." — Quran 17:9

10.1 Introduction Islamic text is unlike any other text. The Quran is revealed with letters preserved with full vocalization. Hadith have narrators with continuous chains. Tafsir has layers. Fiqh has schools and branches. Whoever builds RAG on these texts carries a trust: 
- Scholarly trust: not to invent transmission. 
- Religious trust: not to issue rulings (fatwa).

- Academic trust: to attribute every saying to its sayer. This chapter builds a respectful RAG system for Islamic text. Students who master it will find many clients: Islamic centers, academies, dhikr apps, religious-research assistants.

10.2 The unique challenges 10.2.1 Tashkeel (vocalization) " "علمcan be:  ِع ْل ٌم,علَ ٌم ُأ,علَّ َم َ ,ع ِل َم َ ,ع ِل َم َ . Without tashkeel, the language model guesses, and in religious text, guessing is dangerous. Technical decision: 
- In the Quran: always preserve tashkeel. 
- In hadith: tashkeel preferred, but unavoidable if sources are without it. 
- In tafsir and fiqh: tashkeel is optional (modern text(.

10.2.2 Recitation marks and letter forms ( ﷲAllah ligature), ) ﷺpeace and blessings be upon him), ﷻ. These may differ between fonts. Unify before embedding, or keep them as-is.

10.2.3 Citation traditions A correct Quranic citation: ﴿ِ﴾و َ ْوفُأوا بِ ْالعَ ْهد َ ]Al-Israa: 34[. A correct hadith citation: »Actions are by intentions«, Bukhari 1, Muslim 1907. Your system must generate these citations in the proper form, not in casual phrasing.

10.2.4 Classical Arabic An embedding model trained on modern texts may understand the Quran with only 70% of its quality on a journalistic text. Careful preprocessing + appropriate model choice matter.

10.3 Source formatting 10.3.1 The Quran The best format: JSON with the following fields per ayah: } "surah_no": 17, "surah_name": "Al-Israa", "ayah_no": 9,

ًٌٍََُِّّي ل ْ ا َ ْ َ آن ْي "text_with_tashkeel": "ُ َم ْو َق ًٌٍَُِّيَ أ ًٌٍَُِّي ه ًٌٍَُِّلت هد ُر الق

"text_clean": " إن هذا القرآن يهدي للتي هي أقوم.. "page": 282, "juz": 15 { Open sources: tanzil.net, quran.com (API).

10.3.2 Hadith } "book": "Sahih al-Bukhari", "book_no": 1, "chapter": "Beginning of Revelation", "hadith_no": 1, "narrator": "Umar ibn al-Khattab", "text": "Actions are by intentions...", "grade": "Sahih, agreed upon",

"isnad": ]"Al-Humaydi", "Sufyan", "Yahya ibn Sa'i { Sources: sunnah.com (API(, open-source applications.

10.3.3 Tafsir } "tafsir": "Tafsir Ibn Kathir", "surah_no": 17, "ayah_no": 9, "text": "..." {

10.4 Special preprocessing import re def normalize_islamic(text, keep_tashkeel=True): # remove non-tashkeel diacritics if needed if not keep_tashkeel: text = re.sub(r"]ًٌٍَُِّ [", "", text( ْ # unify certain ligatures text = text.replace)" "ﷲ,"("ﷲ text = text.replace)" "صلى ﷲ عليه وسلم,"("ﷺ # unify alif )only if classical = False)

# in modern tafsir: we unify. In Quran: we don' return text.strip)) A practical approach: store two versions of each ayah: 
- text_pretty — with tashkeel, in displayable form. 
- text_searchable — without tashkeel, for embedding.

When answering, display text_pretty.

Search on text_searchable.

10.5 Index structure # for each ayah: embedding = embed(ayah.text_searchable) metadata = } "type": "quran", "surah_no": ayah.surah_no, "surah_name": ayah.surah_name, "ayah_no": ayah.ayah_no, "text_pretty": ayah.text_with_tashkeel, "page": ayah.page, {

# for each hadith: embedding = embed(hadith.text( metadata = } "type": "hadith", "book": hadith.book,

"hadith_no": hadith.hadith_no, "grade": hadith.grade, "narrator": hadith.narrator, {

10.6 Generating proper citations def format_quran_citation(meta(:

return f"﴿}meta]'text_pretty'[{﴾ ]}meta]'surah_ def format_hadith_citation)meta(:

return )f'«}meta]"text"[{» — }meta]"book"[{ )}m f'grade: }meta]"grade"[{') In the prompt explicitly:

When citing the Quran, use the brackets ﴿ ﴾ then su When citing hadith, use the brackets «» then book n

10.7 Ethical guardrails 10.7.1 When does the system refuse? Fatwa questions: "What is the ruling on X?" Correct answer: "This is for scholars. I recommend the following resources..." Personal interpretations: "Explain this verse for my daily life." Answer: provide transmitted tafsir, avoid personal interpretation. Analogical reasoning: "If X is permissible, is Y permissible?" Refuse the analogy, suggest scholars.

10.7.2 The "trusted scholar" pattern The system answers from transmissions only. Any question requiring ijtihad is referred to a scholar/mufti. The UI shows a button: "Ask a trusted scholar."

fatwa_keywords = ]" "ما الحكم,"ّ "هل يحل," "هل يجوز, def is_fatwa_question(q(: return any(k in q for k in fatwa_keywords(

def answer)q(: if is_fatwa_question)q):

return ("This question is in the realm of f "a religious ruling. I advise you t

"or visit official iftaa websites s "dar-alifta.org.") # ... normal RAG flow

10.7.3 Source transparency Every answer must be accompanied by a source list with names (not free-floating numbers).

10.8 Hands-on: a Quran RAG with tafsir We'll build a small system combining the Quran and a tafsir, answering questions about meanings.

Setup We need: 
- A JSON file with the Quran (114 surahs, 6,236 ayahs). 
- A JSON file with a tafsir (e.g., Ibn Kathir, 6,236 entries). )Download from tanzil.net or quran.com under the appropriate license.)

The code File: quran_rag.py """Quran + Tafsir RAG with proper citations."""

import json, re from openai import OpenAI from langchain_chroma import Chroma

from langchain_openai import OpenAIEmbeddings, Chat from langchain_core.prompts import ChatPromptTempla from langchain_core.documents import Document from dotenv import load_dotenv

load_dotenv((

emb = OpenAIEmbeddings(model="text-embedding-3-smal # 1. Load with open("quran.json", encoding="utf-8") as f: quran = json.load(f( with open)"tafsir.json", encoding="utf-8"( as f: tafsir = json.load)f(

# 2. Build documents def strip_tashkeel)t(: return re.sub)r"]ًٌٍَُِّ [", "", t( ْ

quran_docs = ] Document)

page_content=strip_tashkeel(a]"text_with_ta metadata=} "type": "quran", "surah_no": a]"surah_no"[, "surah_name": a]"surah_name"[,

"ayah_no": a]"ayah_no"[, "text_pretty": a]"text_with_tashkeel"[, {, ) for a in quran [ tafsir_docs = ] Document( page_content=t]"text"[, metadata=} "type": "tafsir", "tafsir_name": t]"tafsir"[, "surah_no": t]"surah_no"[, "ayah_no": t]"ayah_no"[, {, ( for t in tafsir [

vs = Chroma.from_documents) quran_docs + tafsir_docs, emb, persist_directory="./quran_chroma", (

retriever = vs.as_retriever)search_kwargs=}"k": 8{)

# 3. Prompt prompt = ChatPromptTemplate.from_template)"""You ar

Strict rules: 1. Answer from the context only. Do not invent.

2. When citing the Quran, use ﴿ ﴾ with surah name a 3. When citing tafsir, name the tafsir. 4. Do not issue religious rulings. If the question

Context: }context{ Question: }question{ Answer:"""(

llm = ChatOpenAI(model="gpt-4o", temperature=0(

def format_ctx)docs(: out = ][ for d in docs: m = d.metadata if m]"type"[ == "quran":

out.append)f"]Quran - }m]'surah_name'[{ f"}m]'text_pretty'[{"( else: out.append)f"]}m]'tafsir_name'[{ - "

f"}m]'surah_no'[{:}m]'ayah_n f"}d.page_content]:400[{"( return "\n\n".join)out(

fatwa_kw = ]"ّ "هل يحل," "حالل أم حرام," "هل يجوز,"كم def ask)q(: if any)k in q for k in fatwa_kw(:

return )"This question is in the realm of f "you to consult a trusted scholar o docs = retriever.invoke(q) ctx = format_ctx(docs(

return )prompt | llm(.invoke)}"context": ctx, "

if __name__ == "__main__": while True: q = input("\nQuestion: ").strip)( if not q: break print(ask)q))

Sample run Question: What ayahs talk about justice? Answer: Many ayahs speak of justice, including: ْ ُ ب ًٌٍََُِّّ ْ َ َْ َ ََّن ا ُْ ﴿ًٌٍَُِّْسَان ًٌٍَُِّح اإل ًٌٍَُِّ و دل ًٌٍَُِّالع مر يأ ] ﴾إAn-Nahl: 90[ ْ ُوا ب َ َن َْ َ ُم ﴿ًٌٍَُِّ دل ًٌٍَُِّالع ُم ْك تح َّاسًٌٍَُِّ أ َ الن ْن بي ْت َم َك َا ح ًٌٍَُِّذ َإ ] ﴾وAn-Nisaa: ...

Question: Is it permissible to combine prayers in r Answer: This question is in the realm of fatwa. I a

10.9 Architecture diagram User question │ ▼ ┌──────────────────┐ │ Fatwa detector

│ │ (keyword + LLM)

│ └─────────┬────────┘ │ ┌───────────┴────────────┐ ▼ ▼ "fatwa"

"research"

│ │ ▼ ▼ ┌──────────┐ ┌──────────────┐ │ refer to │ │ │ scholar

│ Quran+Tafsir │ │ └──────────┘ RAG: search │ │ +hadith DBs │

└───────┬──────┘ │ ▼ ┌────────────────┐ │ Citation-aware │ │ LLM answer

│ └────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل التاسع
 تمرين  ٢٥ — )★( ١دقيقة

**الهدف:** بناء مجموعة اختبار ذهبية صغيرة. المتطلبات PDF :عربي.

**المهمّة:** اقر  PDFبنفسك ،اكتب  20سؤاالً مع إجاباتها كـ :"q"{[ :JSON ".]}"..." :"ground_truth" ,"... الملفgolden_set.json : اختبار النجاح: 
- 20سؤاالً ّ موزعة 10 :بسيطة 6 ،متوسطة 4 ،صعبة. النص ،ال من معرفتك العامة. 
- كل إجابة مرجعية مكتوبة من نفس ّ تلميح :اقر صفحة ،اكتب  3سئلة عنها فوراً. المرجع :فقرة .٩.٤

تمرين  ٢٠ — )★( ٢دقيقة

**الهدف:** تشغيل  RAGASعلى مشروع .١ المتطلبات :مشروع  ١يعمل .golden_set.json +

**المهمّة:** عدّل مشروعك ليُأولّد ملفا ً بـ /question/answer/contexts ground_truthلكل سؤال .نفّذ  .RAGASاطبع الدرجات. الملفnotes/ch09-ex2-scores.md + eval_v1.py :

اختبار النجاح: 
- 4درجات تظهر ،تتراوح بين  0و .1 ي مقياس ضعف. 
- تعليق فقرة عن ّ تلميح RAGAS :يستهلك توكنات .لـ  20سؤاالً ،توقّع .1$–0.5$ المرجع :فقرة .٩.٣

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** قياس تأثير  hybrid+rerankعلى المقاييس. المتطلبات :مشروع  ١نسختان (.golden set + )basic + advanced

**المهمّة:**  .1شغّل  RAGASعلى النسخة البسيطة. .2شغّل  RAGASعلى المتقدّمة. .3اكتب تقريرا ً يقارن األربعة درجات بنسب التحسّن. .4اقترح تحسينا ً واحدا ً تالياً.

الملفreport.md + compare_versions.py : اختبار النجاح: 
- جدول من  5صفوف ( 4مقاييس  +المتوسّط). 
- اقتراح تحسين مدعوم باألرقام. تلميحّ : خزن النتائج في  .DataFrameاطبع بـ .markdown المرجع :فقرة .٩.٨

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء  lightweight »evaluatorوكالئي» لمشروع .٢ المتطلبات :مشروع .LLM-as-judge + ٢ ابن  agent_evaluator.pyيفعل: المهمةِ : .1يأخذ مشروع  ٢ومجموعة  15سؤاالً. .2لك ّل سؤال ،يس ّجل :األدوات المستدعاة ،عددها ،الزمن ،اإلجابة. .3يستخدم  LLM-as-judgeلتقييم ) ( :اإلجابة( ،ب) كفاءة استخدام األدوات (هل احتاج  5استدعاءات لما يكفي 2؟).

.4يُأنتج تقرير  + CSVمل ّخص. الملف.agent_eval.csv + agent_evaluator.py : اختبار النجاح: 
- التقرير يحوي عمود « دوات_زائدة» (.)yes/no 
- متوسّط األدوات لك ّل سؤال محسوب. 
- على األقل سؤال واحد يكشف «إفراط الوكيل». تلميح AgentExecutor :يُأرجع  intermediate_stepsفيها كل استدعاء. المرجع :كامل الفصل  +فصل .٨

التقييم الذاتي ☐ عرف الفرق بين  faithfulnessو  answer relevanceبثالث جمل. ☐ بني  golden setمن  30سؤاالً في  90دقيقة. ☐ شغّل  RAGASو قر النتائج بصورة سليمة. ي مقياس منخفض ولماذا. ☐ ُأش ّخص ّ

☐ عرف خطر  LLM-as-judgeو تجنّبه (نموذج مختلف ،عدم تحيّز للطول). وهللا الموفّق.

الفصل العاشر — بناء نظام  RAGللمحتوى اإلسالمي ٰ ِي أ َ ْق َو ُم﴾ — اإلسراء٩ : ﴿ ِإ َّن َهذَا ْالقُ ْرآنَ يَ ْهدِي ِللَّ ِتي ه َ

١٠.١مقدمة نص .القرآن ّ منزل بألفاظ محفوظة بالتشكيل الكامل. ي ّ ّ النص اإلسالمي ليس كأ ّ الحديث له رواة بأسانيد متّصلة .التفسير له طبقات .الفقه له مذاهب وفروع. من يبني  RAGعلى هذه النصوص يحمل مانة: 
- األمانة العلمية :ال يخترع نقالً. 
- األمانة الشرعية :ال يُأفتي. 
- األمانة األكاديمية :ن يُأسند كل قول لقائله.

هذا الفصل يبني نظام  RAGمحترما ً للنص اإلسالمي .الطالب الذين يُأتقنونه ّ سيجدون عمالء كثر :المراكز اإلسالمية ،األكاديميات ،تطبيقات األذكار ،مساعدي البحث الديني.

١٠.٢التحديات الفريدة ١٠.٢.١التشكيل ()Tashkeel علَ ٌمِ ،ع ْل ٌم .بدون التشكيل ،النموذج اللغوي يخ ّمن، علَّ َمُ ،أ ع ِل َمَ ، ع ِل َمَ ، «علم» قد تكونَ : النص الديني الخمين خطر. وفي ّ القرار التقني: 
- في القرآن :احفظ التشكيل دائماً. 
- في الحديث :يفضّل التشكيل ،لكن ال غنى عنه إذا كانت المصادر بدونه. (النص الحديث). 
- في التفسير والفقه :التشكيل اختياري ّ

١٠.٢.٢عالمات التالوة وأشكال الحرف ﷲ ( ،)Allah ligatureﷺ (صلى هللا عليه وسلم) ،ﷻ .هذه قد تختلف بين الخطوط. و ّحد قبل التضمين ،و احفظها كما هي.

١٠.٢.٣تقاليد االقتباس ﴿و َ ْوفُأوا بِ ْالعَ ْهدِ﴾ [اإلسراء.]٣٤ : اقتباس قرآني صحيحَ : اقتباس حديثي صحيح« :إنما األعمال بالنيّات» ،البخاري  ،١ومسلم .١٩٠٧ نظامك يجب ن يولّد هذه االقتباسات بالشكل الصحيح ،ال بصياغة عادية.

١٠.٢.٤العربية الكالسيكية نموذج تضمين د ُّأرب على نصوص حديثة قد يفهم القرآن بـ  %70فقط من جودته نص صحفي .المعالجة المسبقة الحذرة  +اختيار النموذج المناسب يه ّم. على ّ

١٠.٣تنسيق المصادر ١٠.٣.١القرآن الكريم فضل صيغة JSON :بالحقول التالية لكل آية: { ",surah_no": 17 "" :"surah_nameاإلسراء", ",ayah_no": 9

ًٌٍَُِّي لَّ َٰ ذا ْ ْ َ ًٌٍََُِّّ آن َ ن َ يْ ًٌٍَُِّي ه ًٌٍَُِّلت هد ُر الق ه "" :"text_with_tashkeelإ ًٌٍَُِّيَ

"" :"text_cleanإن هذا القرآن يهدي للتي هي أقوم .. ",page": 282 "juz": 15 } مصادر مفتوحة.)API( quran.com ،tanzil.net :

١٠.٣.٢الحديث { "" :"bookصحيح البخاري", ",book_no": 1 "" :"chapterبدء الوحي", ",hadith_no": 1 "" :"narratorعمر بن الخطاب", ّات,"... "" :"textإنما األعمال بالني "" :"gradeصحيح متفق عليه",

""[ :"isnadالحميدي"" ,سفيان"" ,يحيى بن سعيد"" ,مح } مصادر ،)API( sunnah.com :تطبيقات مفتوحة المصدر.

التفسير١٠.٣.٣ { ," "تفسير ابن كثير:"tafsir" ,surah_no": 17" ,ayah_no": 9" "..." :"text" }

صة ّ  معالجة مسبقة خا١٠.٤ import re :def normalize_islamic(text, keep_tashkeel=True) remove non-tashkeel diacritics if needed # :if not keep_tashkeel text = re.sub(r"]ًٌٍَُِّ [", "", text) ْ unify certain ligatures # (" "ﷲ,")"ﷲtext = text.replace (" "صلى ﷲ عليه وسلم,")"ﷺtext = text.replace unify alif (only if classical = False) #

ُ  ال: في القرآن.ّد .ّد نوح نوح: في التفسير الحديث# ()return text.strip ّ :نهج عملي :خزن نسختين من ك ّل آية . بشكل قابل للعرض، — مع التشكيلtext_pretty 
- . للتضمين، — بدون تشكيلtext_searchable 
- ابحث على.text_pretty  عرض،عند اإلجابة .text_searchable

بنية الفهرس١٠.٥ :ّ آية لكل# embedding = embed(ayah.text_searchable) { = metadata ,"type": "quran" ,surah_no": ayah.surah_no" ,surah_name": ayah.surah_name" ,ayah_no": ayah.ayah_no" ,text_pretty": ayah.text_with_tashkeel" ,page": ayah.page"

} :ّ حديث لكل# embedding = embed(hadith.text) { = metadata ,"type": "hadith" ,book": hadith.book" ,hadith_no": hadith.hadith_no" ,grade": hadith.grade" ,narrator": hadith.narrator" }

توليد االقتباسات الصحيحة١٠.٦ :def format_quran_citation(meta)

y'[{﴾ ]}meta]'surah_name'[{: }meta]'ayah_no'[{[ :def format_hadith_citation(meta)

text"[{» — }meta]"book"[{ (}meta]"hadith_no"[{) ('}meta]"grade"[{ :'الدرجةf

في المو ّجه ( )promptصراحة:

عند االقتباس من القرآن ،استخدم القوسين ﴿ ﴾ ثم اسم ال عند االقتباس من الحديث ،استخدم القوسين »« ثم اسم الك

١٠.٧الحدود األخالقية ١٠.٧.١متى يرفض النظام؟ أسئلة الفتوى« :ما حكم كذا؟» .اإلجابة الصحيحة« :هذا مما يُأسأل عنه هل العلم. ُأر ّ شح لك الموارد التالية.»... التأويالت الشخصية« :اشرح لي معنى هذه اآلية في حياتي اليومية» .اإلجابة :نقدّم تفسيرا ً نقلياً ،نتجنّب التأويل الذاتي. القياس« :إذا كان كذا حالالً ،فهل كذا حالل؟» .نرفض القياس ،نقترح علماء.

١٠.٧.٢نمط «العالم الموثوق» ي سؤال يحتاج اجتهاداً ،يُأحال على عالم/مفتي .واجهة النظام يُأجيب بنقوالت فقطّ . زراً« :اسأل عالما ً موثوقاً». المستخدم تعرض ّ

ّ"" ,م "[ = fatwa_keywordsما حكم"" ,هل يجوز"" ,هل يحل ):def is_fatwa_question(q )return any(k in q for k in fatwa_keywords

):def answer(q ):if is_fatwa_question(q ") returnهذا السؤال من باب الفتوى ،وال أستطي

"أنصحك بالتواصل مع عالم موثوق أو زي "الرسمية مثل  islamqa.infoأو ta.org normal RAG flow ... #

١٠.٧.٣شفافية المصادر كل إجابة يجب ن تُأصاحبها قائمة المصادر بأسمائها (ال رقام مرسلة).

١٠.٨ورشة RAG :قرآني مع تفسير سنبني نظاما ً صغيرا ً يجمع القرآن وتفسيرا ً واحداً ،يجيب عن سئلة بمعنى اآليات.

اإلعداد :نحتاج .) آية6,236 ، سورة114(  بالقرآنJSON 
- ملف .) إدخال6,236 ، بتفسير (مثالً ابن كثيرJSON 
- ملف .) مع موافقة الترخيصquran.com  وtanzil.net (تنزيل من

الكود quran_rag.py :ملف """.Quran + Tafsir RAG with proper citations"""

import json, re from openai import OpenAI from langchain_chroma import Chroma

angchain_openai import OpenAIEmbeddings, ChatOpenAI om langchain_core.prompts import ChatPromptTemplate from langchain_core.documents import Document from dotenv import load_dotenv

()load_dotenv = OpenAIEmbeddings(model="text-embedding-3-small")

Load .1 # :with open("quran.json", encoding="utf-8") as f quran = json.load(f) :with open("tafsir.json", encoding="utf-8") as f tafsir = json.load(f)

Build documents .2 # :def strip_tashkeel(t) return re.sub(r"]ًٌٍَُِّ [", "", t) ْ

[ = quran_docs )Document ent=strip_tashkeel(a]"text_with_tashkeel"[) {=metadata ,"type": "quran" ,surah_no": a]"surah_no"[" ,surah_name": a]"surah_name"[" ,ayah_no": a]"ayah_no"["

,text_pretty": a]"text_with_tashkeel"[" ,} ( for a in quran ] [ = tafsir_docs )Document ,page_content=t]"text"[ {=metadata ,"type": "tafsir" ,tafsir_name": t]"tafsir"[" ,surah_no": t]"surah_no"[" ,ayah_no": t]"ayah_no"[" ,} ( for t in tafsir ]

)vs = Chroma.from_documents ,quran_docs + tafsir_docs, emb ,"persist_directory="./quran_chroma

(

){retriever = vs.as_retriever(search_kwargs=}"k": 8 Prompt .3 #

""")prompt = ChatPromptTemplate.from_templateأنت مس قواعد صارمة: .1أجب من السياق فقط .ال تخترع. .2عند االقتباس من القرآن ،استخدم ﴿ ﴾ مع اسم السورة .3عند االقتباس من التفسير ،اذكر اسم التفسير.

.4ال ُ ً شرعية .إن كان السؤال فتوى ،اذكر أن تصدر أحكاما السياق: {}context

السؤال}question{ : اإلجابة(""":

)llm = ChatOpenAI(model="gpt-4o", temperature=0 ):def format_ctx(docs

][ = out :for d in docs m = d.metadata :"if m]"type"[ == "quran

:}m]'surah_name'[{ - "[قرآنout.append(f ("f"}m]'text_pretty'[{ :else " - out.append(f"]}m]'tafsir_name'[{

]'surah_no'[{:}m]'ayah_no'[{ ("f"}d.page_content]:400[{ return "\n\n".join(out)

"هل," "حالل أم حرام," "هل يجوز," = ["ما حكمfatwa_kw :def ask(q) :if any(k in q for k in fatwa_kw)

أنصحك با. )"هذا السؤال من باب الفتوىreturn ("."زيارة موقع إسالمي رسمي docs = retriever.invoke(q) ctx = format_ctx(docs)

invoke(}"context": ctx, "question": q{).content :"__if __name__ == "__main :while True n\")q = inputسؤالك()strip.(" : if not q: break ))print(ask(q

مثال تشغيل سؤالك :ما اآليات التي تتحّ دث عن العدل؟ اإلجابة:

وردت آيات كثيرة عن العدل ،منها: ُ ب ْ ًٌٍََُِّّ َ ْ َْ ن اََّ َ ُْ ْسَانًٌٍَُِّ﴾ [النحل]٩٠ : ًٌٍَُِّح اإل ًٌٍَُِّ و دل ًٌٍَُِّالع مر يأ ﴿إ ُوا ب ْ َن َ َْ ُم َ ًٌٍَُِّ﴾ [النساء٥٨ : دل ًٌٍَُِّالع ُم ْك تح َّاسًٌٍَُِّ أ َ الن ْن بي ْت َم َك َا ح ًٌٍَُِّذ َإ ﴿و ...

سؤالك :هل يجوز الجمع بين الصالتين في المطر؟

اإلجابة :هذا السؤال من باب الفتوى .أنصحك باستشارة عا ّ  مخ١٠.٩ طط معماري User question │ ▼ ┐──────────────────┌ │

Fatwa detector │ │ (keyword + LLM) │ ┘────────┬─────────└ │ ┐────────────┴───────────┌ ▼

▼ "fatwa"

"research"

│ │ ▼ ▼ ┐──────────────┌ ┐──────────┌ │ refer to │ │ │ scholar

│ Quran+Tafsir │ │ │ hadith DBs+ │ RAG: search │ ┘──────────└

┘──────┬───────└ │ ▼ ┌────────────────┐ │ │ Citation-aware │ LLM answer

│ └────────────────┘

</div>

---

[← Ch 8](chapter-08.md) · [Home](README.md) · [Ch 10 →](chapter-10.md)
{% endraw %}
