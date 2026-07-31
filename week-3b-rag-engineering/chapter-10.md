# الفصل العاشر · Chapter 10

{% raw %}

**بناء نظام RAG للمحتوى الإسلامي**  
*RAG for Islamic Content*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 30 min

**Goal:**  download and prepare 5 short surahs of the Quran.

**Requirements:**  internet access + tanzil.net or api.quran.com.

**Task:**  download 5 surahs (Al-Fatihah, Al-Ikhlas, Al-Falaq, AlNas, Al-Kawthar) as JSON with the fields from 10.3.1. File: quran_sample.json Success test: 
- 5 complete surahs with all fields. 
- Tashkeel preserved.

Hint: quran-api on github. Reference: section 10.3.

### Exercise 2 (★) — 20 min

**Goal:**  build a normalizer for Islamic text.

**Requirements:**  section 10.4.

**Task:** 

write normalize_islamic that supports a keep_tashkeel mode. Test it on 5 ayahs and 3 hadiths. File: islamic_normalizer.py + notes/ch10-ex2tests.md Success test: 
- Without tashkeel: ""إن هللا مع الصابرين. 
- With tashkeel: " َصابِ ِرين َّ "إِ َّن َّ َ َم َع ال. 
- ﷺalways converts. Hint: test with knowledge of the tashkeel regex range: ً-ْ .

Reference: section 10.4.

### Exercise 3 (★★) — 45 min

**Goal:**  build a small Quran RAG for Juz Amma.

**Requirements:**  quran_sample.json + the code in 10.8.

**Task:**  1. Expand quran_sample to all of Juz Amma )surahs 78-114). 2. Build its index. 3. Run 5 questions about Juz Amma topics. 4. Ensure citations appear as ﴿...﴾ ]Surah: Ayah[. File: juz_amma_rag.py + notes/ch10-ex3-Q&A.md Success test: 
- At least two answers contain two or more ayahs. 
- Each ayah with full tashkeel.

- Citations correct (the question "Which surah talks about Day of Judgment?" pulls verses from Al-Qariah, AzZalzalah, etc.(. Hint: build a small Streamlit app to ease testing. Reference: sections 10.5 — 10.8.

### Exercise 4 (★★★) — 90 min

**Goal:**  build a smart fatwa-detector layer.

**Requirements:**  OpenAI API + working Quran RAG.

**Task:**  instead of a simple keyword list, build a fatwa detector using LLM: 1. Keyword detector (fast). 2. Zero-shot LLM detector (slow, more accurate). 3. Hybrid: if keywords flag, use LLM to confirm. Then create a 30-question set (15 fatwa, 15 research), measure Recall and Precision for each mechanism.

File:

fatwa_detector.py + notes/ch10-ex4- eval.md Success test: 
- 3-row table (keywords / LLM / hybrid) × 2 (precision/ recall). 
- The hybrid model achieves recall ≤0.93 and precision ≤0.85. Hint: for the LLM detector, use a small model gpt-4o-mini )faster and cheaper). Reference: section 10.7.

Self-assessment ☐ I know why tashkeel is semantic and preserve it in displayed text. ☐ I build metadata combining surah number, ayah, grade, isnad.

☐ I write a prompt that forces the model to use Islamic citation format. ☐ I auto-refuse fatwa and route to a scholar. ☐ I appreciate the responsibility of religious text and build a system that respects it. And success is from God.

Chapter 11 — RAG for Arabic Academic Documents "Are those who know equal to those who do not know?" — Quran 39:9

11.1 The problem A real Arabic academic archive contains: 
- Word theses exported as PDF. 
- Bad scans (gray background, skewed text(. 
- Mixed Arabic-English papers (references mostly English). 
- Tables, figures, equations. 
- Citations in varying formats (APA, Chicago, scattered Arabic).

PyPDF fails on half of this. This chapter builds a robust processing pipeline that works on real publications.

11.2 Diagnosing PDFs from pypdf import PdfReader def diagnose_pdf(path): r = PdfReader(path) text = "" for p in r.pages]:3[: text += p.extract_text)( or "" print(f"Pages: }len(r.pages){"(

print)f"Text in first 3 pages: }len(text){ char if len(text( < 200: print)"→ Likely scanned. Need OCR."( elif "?" in text]:500[ or len)set)text)( < 30:

print("→ Encoding issue. Try alternative lo else: print("→ Text-based. PyPDF should work.")

Three types: 1. Text-based clean: PyPDFLoader works. 2. Text-based with encoding issues: try PyMuPDFLoader or unstructured. 3. Scanned )image): OCR is necessary.

11.3 OCR for Arabic 11.3.1 Tesseract Oldest and most famous. Open. Arabic support exists but inconsistent.

sudo apt-get install tesseract-ocr tesseract-ocr-ar pip install pytesseract pdf2image from pdf2image import convert_from_path import pytesseract

def ocr_pdf_tesseract(path(: images = convert_from_path(path, dpi=300(

text = "" for img in images:

text += pytesseract.image_to_string)img, la return text Weaknesses: confuses similar letters (ب/ث/)ت, loses tashkeel, poor on elegant fonts.

11.3.2 PaddleOCR From Baidu. Newer, more accurate on Arabic. pip install paddleocr paddlepaddle from paddleocr import PaddleOCR

ocr = PaddleOCR(lang="arabic", use_angle_cls=True)

def ocr_pdf_paddle(path(: images = convert_from_path)path, dpi=300( text = "" for img in images: result = ocr.ocr)np.array)img(, cls=True)

for line in result]0[: text += line]1[]0[ + " " text += "\n" return text Notably more accurate than Tesseract. Requires more memory.

11.3.3 GPT-4 Vision OCR (most accurate, most expensive) import base64 from openai import OpenAI

oa = OpenAI)(

def ocr_image_gpt(image_path(: with open)image_path, "rb"( as f: b64 = base64.b64encode)f.read))(.decode)( r = oa.chat.completions.create( model="gpt-4o",

messages=]} "role": "user", "content": ] }"type": "text", "text": "Extract all Arabic text from the }"type": "image_url", "image_url":

}"url": f"data:image/jpeg;base64,} [, {[, ( return r.choices]0[.message.content Near-perfect quality. Cost: ~$0.01–0.03 per page. For 100 pages: $1–3. Acceptable.

11.3.4 Decision tree Do you have an API budget )$1-3 per document(? └─ Yes → GPT-4 Vision )most accurate) └─ No

→ Do you have a GPU? └─ Yes → PaddleOCR └─ No → Tesseract )simplest)

11.4 Handling tables Tables in PDF are a source of grief. PyPDF reads them as merged corrupt text. Tools: 
- camelot for clear tables. 
- pdfplumber for simple tables. 
- unstructured detects tables automatically.

from unstructured.partition.pdf import partition_pd elements = partition_pdf("paper.pdf", strategy="hi_

infer_table_structure=True for el in elements: if "Table" in str(type(el)(:

print(f"]TABLE[\n}el.metadata.text_as_html{ else: print(el.text)

Common solution: store the table as HTML in metadata, not as text. Embed the text but display the HTML.

11.5 Academic citations 11.5.1 Citation detection import re # APA pattern: (Smith, 2023( or )Mohammad, 2023( apa_pattern = re.compile) r"\)(]^([+?,\s*\d}4{)\)|" r"\)(]^)[+?،\s*]٩-٠[}4{(\)" (

# references list at end of paper refs_section_pattern = re.compile)

r"(?:|قائمة المراجع|المراجعReferences|Bibliogra re.IGNORECASE )

def extract_refs(text(: m = refs_section_pattern.search)text) if not m: return ][ refs_text = text]m.end)(:[ # split on common patterns

refs = re.split(r"\n(?=\]\d+\[|\d+\.\s|]
- ·-[\s) return ]r.strip)( for r in refs if r.strip)([

11.5.2 Linking citation to reference def link_inline_to_refs(text, refs(: citations = apa_pattern.findall)text( linked = ][ for c in citations: match = c]0[ or c]1[ # search in refs

author = re.split)r",|،", match)]0[.strip)( for r in refs: if author.lower)( in r.lower)(: linked.append)(match, r)(

break return linked 11.6 Full academic pipeline """Academic Arabic preprocessor."""

from unstructured.partition.pdf import partition_pd import re

def preprocess_academic(path(: elements = partition_pdf) path, strategy="hi_res", infer_table_structure=True, languages=]"ara", "eng"[, (

chunks = ][ refs = ][ in_refs = False for el in elements: text = el.text or ""

if re.match)r"^(|قائمة المراجع|المراجعRefer in_refs = True continue if in_refs: refs.append)text( elif "Table" in str(type)el)(: chunks.append(} "type": "table", "html": el.metadata.text_as_html, "text": text, {) else: chunks.append)} "type": "text", "text": text, "page": el.metadata.page_number, {)

return chunks, refs 11.7 Project 2 — extending for academia We integrate these capabilities into Project 2. The Chapter 8 code is updated: # in project2_agent.py from preprocessor import preprocess_academic

# at ingestion all_chunks = ][ for pdf in glob("./papers/*.pdf"(: chunks, refs = preprocess_academic(pdf( for c in chunks:

meta = }"source": os.path.basename)pdf(, "t if c]"type"[ == "text": all_chunks.append)Document( page_content=c]"text"[,

metadata=}**meta, "page": c.get)"pa )(

elif c]"type"[ == "table": all_chunks.append(Document) page_content=c]"text"[,

metadata=}**meta, "html": c]"html"[ )( # store references for r in refs: all_chunks.append(Document( page_content=r,

metadata=}"source": os.path.basename)pd )( Then we add new tools to the agent: @tool

def find_papers_citing(author_or_title: str( -> str """Search for papers citing a particular author q_emb = oa.embeddings.create)

model="text-embedding-3-small", input=]auth (.data]0[.embedding docs = vs._collection.query) query_embeddings=]q_emb[, n_results=10,

where=}"type": "reference"{, ( return "\n".join)docs]"documents"[]0[)

@tool def get_table_from_paper(paper: str, topic: str) -> """Extract a table from a paper about a specifi

# ... filter by where=}"source": paper, "type": ...

11.8 The freelance service: research assistant This product )Project 2) is sellable to: 
- Graduate students: they need to read 100 papers for a literature review. Charge $500 for a comprehensive review. 
- Academics: linking their old references to new projects. $50/month subscription.

- Scientific translation companies: RAG retrieves the term that was translated previously. $1,500 contract. 
- Consulting research offices: sectoral reports built on accumulated documents. $3,000 per report. The Arab market for academic services is hungry. RAG inverts the production economy.

11.9 Architecture PDF papers │ ▼ ┌────────────────┐ │ Diagnoser

│ └────────┬───────┘ │ ┌──────────────┼──────────────┐ ▼ ▼ ┌─────────┐

┌─────────┐ ┌──────────┐ │ PyPDF │ Tesseract│ │ GPT-4 V │ ▼ │

│ (clean( │ │ / Paddle│ │ (scanned)│ └────┬────┘ └────┬────┘

└─────┬────┘ │ │ │ └─────────────┼───────────────┘ ▼ ┌───────────────┐ │

Unstructured │ │ )tables, figs)│ └───────┬───────┘ │ ▼ ┌─────────────────────────┐ │

Splitter + Refs Extr. │ └────────────┬────────────┘ │ ▼ ┌─────────────────────────┐ │

Embeddings + VectorDB │ │ + Refs sub-collection │ └────────────┬────────────┘ │

▼ ┌─────────────────────────┐ │ Agent with: search, │ │ find_citations, tables │

└─────────────────────────┘

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل العاشر
 تمرين  ٣٠ — )★( ١دقيقة

**الهدف:** تنزيل وتجهيز  ٥سور قصيرة من القرآن. المتطلبات :اتصال باإلنترنت  tanzil.net +و .api.quran.com المهمةّ : نزل خمس سور (الفاتحة ،اإلخالص ،الفلق ،الناس ،الكوثر) كـ JSON بالحقول من فقرة .١٠.٣.١ الملفquran_sample.json : اختبار النجاح: 
- 5سور كاملة مع جميع الحقول. 
- التشكيل محفوظ.

تلميح quran-api :على .github المرجع :فقرة .١٠.٣ تمرين  ٢٠ — )★( ٢دقيقة للنص اإلسالمي.

**الهدف:** بناء normalizer ّ المتطلبات :الفقرة .١٠.٤

**المهمّة:** اكتب  normalize_islamicيدعم وضع .keep_tashkeelاختبره على  ٥آيات و ٣حاديث. الملف-notes/ch10-ex2 + islamic_normalizer.py : tests.md اختبار النجاح: 
- بدون تشكيل« :إن هللا مع الصابرين». صابِ ِرينَ ». 
- مع تشكيل« :إِ َّن َّ َ َم َع ال َّ تتحول دائماً. 
- ﷺ ّ ْ.- تلميح :اختبر بمعرفة قاعدة  regexللتشكيلً :

المرجع :فقرة .١٠.٤ تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** بناء  RAGقرآني صغير لجزء ع ّم. المتطلبات + quran_sample.json :الكود في فقرة .١٠.٨

**المهمّة:**  .1وسّع  quran_sampleإلى جزء ع ّم كامالً (سور .)114-78 ابن فهرسه. ِ .2 .3نفّذ  5سئلة عن مواضيع جزء ع ّم. .4تأكد ن االقتباسات تظهر بالشكل ﴿[ ﴾...السورة :اآلية]. الملفnotes/ch10-ex3-Q&A.md + juz_amma_rag.py : اختبار النجاح: 
- إجابتان على األقل تحويان آيتين و كثر. 
- ك ّل آية بالتشكيل الكامل.

ي سورة تتحدث عن يوم القيامة؟» يجلب آيات 
- المراجع صحيحة (سؤال « ّ من القارعة ،الزلزلة ،إلخ). ابن تطبيق  Streamlitصغير لتسهيل االختبار. تلميحِ : المرجع :فقرات .١٠.٨ — ١٠.٥

تمرين  ٩٠ — )★★★( ٤دقيقة

**الهدف:** بناء طبقة  fatwa-detectorذكية. المتطلبات OpenAI API + quran RAG :يعمل. ابن كاشف فتوى يستخدم :LLM

**المهمّة:** عوضا ً عن قائمة كلمات بسيطةِ ، .1كاشف بـ ( keywordsسريع). .2كاشف بـ ( LLM zero-shotبطيء ،دق). .3دمج :لو  keywordsعطت إشارة ،نستخدم  LLMللتأ ّكد. ثم نشئ مجموعة  30سؤاالً ( 15فتوى 15 ،بحث) ،قِس  Recallو Precision لكل آلية.

الملف-notes/ch10-ex4 + fatwa_detector.py : eval.md اختبار النجاح: 
- جدول  3صفوف (/2 )precision × )keywords / LLM / hybrid .)recall 
- النموذج الهجين يحقّق  recall ≤0.93و.precision ≤0.85 تلميح :للـ  ،LLM detectorاستخدم نموذجا ً صغيرا ً ( gpt-4o-miniسريع و رخص). المرجع :فقرة .١٠.٧

التقييم الذاتي عرض. ☐ عرف لماذا التشكيل داللي و حفظه في ّ النص ال ُأم َ ☐ بني  metadataيجمع رقم السورة ،اآلية ،الدرجة ،اإلسناد. ☐ نشئ مو ّجها ً يلزم النموذج بصيغة االقتباس اإلسالمية. حول لعالم. ☐ رفض الفتوى تلقائيا ً و ّ

النص الديني و بني نظاما ً يحترمها. ☐ ُأقدّر مسؤولية ّ وهللا الموفّق.

الفصل الحادي عشر —  RAGللمستندات األكاديمية بالعربية ﴿ه َْل يَ ْست َ ِوي الَّذِينَ يَ ْعلَ ُمونَ َوالَّذِينَ َال يَ ْعلَ ُمونَ ﴾ — الزمر٩ :

١١.١المشكلة رشيف عربي كاديمي حقيقي يحوي: 
- طروحات  Wordمصدّرة لـ .PDF نص منحرف). 
- مسوحات ضوئية رديئة (خلفية رماديةّ ، 
- بحاث مختلطة عربي-إنجليزي (المراجع غالبا ً إنجليزية). 
- جداول ،شكال ،معادالت. متفرقة). متنوعة ( ،APA، Chicagoعربية ّ 
- اقتباسات بصيغ ّ PyPDFيفشل على نصف هذا .هذا الفصل يبني ّ ي يعمل على خط معالجة قو ّ المنشورات الحقيقية.

PDF  تشخيص١١.٢ from pypdf import PdfReader :def diagnose_pdf(path) r = PdfReader(path) "" = text :for p in r.pages]:3[ "" text += p.extract_text() or print(f"Pages: }len(r.pages){")

nt(f"Text in first 3 pages: }len(text){ chars") :if len(text) < 200 print("→ Likely scanned. Need OCR.") :elif "?" in text]:500[ or len(set(text)) < 30

→ Encoding issue. Try alternative loader.") :else print("→ Text-based. PyPDF should work.") :ثالثة نواع . يعملPyPDFLoader :Text-based clean .1

جرب ّ :Text-based with encoding issues .2 .unstructured  وPyMuPDFLoader . ضروريOCR :) (صورةScanned .3

للعربيةOCR ١١.٣ Tesseract ١١.٣.١ . دعمه للعربية موجود لكن متذبذب الجودة. مفتوح.قدم و شهر

udo apt-get install tesseract-ocr tesseract-ocr-ara pip install pytesseract pdf2image from pdf2image import convert_from_path import pytesseract

:def ocr_pdf_tesseract(path) images = convert_from_path(path, dpi=300) "" = text :for img in images

ract.image_to_string(img, lang="ara") + "\n return text رديء على، يفقد التشكيل،)ب/ث/ يُأخطئ في الحروف المتشابهة (ت:نقاط ضعف .الخطوط األنيقة

PaddleOCR ١١.٣.٢ ّ ، حدث.Baidu من .دق في العربية pip install paddleocr paddlepaddle from paddleocr import PaddleOCR

ocr = PaddleOCR(lang="arabic", use_angle_cls=True)

:def ocr_pdf_paddle(path) images = convert_from_path(path, dpi=300) "" = text :for img in images result = ocr.ocr(np.array(img), cls=True) :for line in result]0[ " " + text += line]1[]0[

"text += "\n return text . يتطلّب ذاكرة كبر. بفارق ملحوظTesseract أدقّ من

) األغلى،(األدق GPT-4 Vision OCR ١١.٣.٣ ّ import base64 from openai import OpenAI

()oa = OpenAI :def ocr_image_gpt(image_path) :with open(image_path, "rb") as f ()b64 = base64.b64encode(f.read()).decode )r = oa.chat.completions.create ,"model="gpt-4o {[=messages ,"role": "user" [ :"content" :"type": "text", "text"{ .ّ النصّ العربي من الصورة "استخرج كل

{":"type": "image_url", "image_url {"{: f"data:image/jpeg;base64,}b64 ], }], ( return r.choices]0[.message.content جودة شبه مثالية .التكلفة 0.03–0.01$~ :للصفحة .لـ  100صفحة.3–1$ : مقبول.

١١.٣.٤شجرة قرار هل لديك ميزانية  $1-3) APIللوثيقة(؟ ّ( └─ نعم → ) GPT-4 Visionأدق └─ ال

→ هل لديك GPU؟ └─ نعم → PaddleOCR └─ ال → ) Tesseractاألبسط(

١١.٤معالجة الجداول كنص مدمج فاسد. الجداول في  PDFمصدر إزعاج PyPDF .يقر ها ّ

:دوات . للجداول الواضحةcamelot 
- . للجداول البسيطةpdfplumber 
- .ً يكتشف الجداول تلقائياunstructured 
- rom unstructured.partition.pdf import partition_pdf ments = partition_pdf("paper.pdf", strategy="hi_res

infer_table_structure=True :for el in elements :if "Table" in str(type(el))

int(f"]TABLE[\n}el.metadata.text_as_html{") :else print(el.text) ّ :ح ّل شائع ،النص تضمين.كنص ال،metadata  داخلHTML خزن الجدول كـ ّ ّ .HTML لكن العرض

االقتباسات األكاديمية١١.٥ كشف االقتباسات١١.٥.١ import re (٢٠٢٣ ، أو )محمدAPA: (Smith, 2023)  نمط# )apa_pattern = re.compile "|(\r"\((]^)[+?,\s*\d}4{) "(\(}4{]٩-٠[*s\،?+](^[))\"r (

قائمة المراجع آخر الورقة# )refs_section_pattern = re.compile

erences|Bibliography|قائمة المراجع|المراجع:?)"r re.IGNORECASE (

:def extract_refs(text) m = refs_section_pattern.search(text) :if not m

][ return refs_text = text]m.end():[ split on common patterns #

it(r"\n(?=\]\d+\[|\d+\.\s|]
- ·-[\s)", refs_text) return ]r.strip() for r in refs if r.strip()[

ربط االقتباس بالمرجع١١.٥.٢ :def link_inline_to_refs(text, refs) citations = apa_pattern.findall(text) ][ = linked :for c in citations match = c]0[ or c]1[ بحث في المراجع#

()author = re.split(r",|،", match)]0[.strip :for r in refs :()if author.lower() in r.lower linked.append((match, r)) break return linked

أكاديمي كاملpipeline ١١.٦ """.Academic Arabic preprocessor"""

rom unstructured.partition.pdf import partition_pdf import re

:def preprocess_academic(path) )elements = partition_pdf ,"path, strategy="hi_res ,infer_table_structure=True ,languages=]"ara", "eng"[ (

][ = chunks ][ = refs in_refs = False :for el in elements "" text = el.text or

ences|"^)قائمة المراجع|المراجعr)if re.match in_refs = True continue :if in_refs refs.append(text) :elif "Table" in str(type(el)) {)chunks.append ,"type": "table" ,html": el.metadata.text_as_html" ,text": text" (} :else {)chunks.append ,"type": "text" ,text": text" ,page": el.metadata.page_number" (}

return chunks, refs — توسيع لألكاديميات٢  مشروع١١.٧ : الكود من الفصل الثامن يُأحدَّث.٢ ندمج هذه القدرات في مشروع project2_agent.py  في# from preprocessor import preprocess_academic

ingestion  عند الـ# ][ = all_chunks :for pdf in glob("./papers/*.pdf") chunks, refs = preprocess_academic(pdf) :for c in chunks

: os.path.basename(pdf), "type": c]"type"[{ :"if c]"type"[ == "text )all_chunks.append(Document ,page_content=c]"text"[

=}**meta, "page": c.get("page", 0){ (( :"elif c]"type"[ == "table )all_chunks.append(Document ,page_content=c]"text"[

etadata=}**meta, "html": c]"html"[{ (( ّن المراجع خز# :for r in refs )all_chunks.append(Document ,page_content=r

ath.basename(pdf), "type": "reference"{ (( :ثم نُأضيف دوات جديدة للوكيل tool@

def find_papers_citing(author_or_title: str) -> str """ابحث عن األوراق التي تستشهد بكاتب أو عنوان مع )q_emb = oa.embeddings.create

embedding-3-small", input=]author_or_title[ data]0[.embedding.( )docs = vs._collection.query ,query_embeddings=]q_emb[, n_results=10 ,where=}"type": "reference"{ ( return "\n".join(docs]"documents"[]0[)

@tool get_table_from_paper(paper: str, topic: str) -> str """استخرج جدوالً من ورقة عن موضوع محّ دد""".

... #فلترة بـ {"source": paper, "type": "table ...

الحرة :مساعد البحث ١١.٨الخدمة ّ هذا المنتج (مشروع  )٢قابل للبيع لـ: 
- طالب الدراسات العليا :يحتاجون قراءة  100ورقة لمراجعة األدبيات. تقاض  $500لمراجعة شاملة. َ 
- األكاديميين :ربط مراجعهم القديمة بمشاريع جديدة .اشتراك شهري .$50 
- شركات الترجمة العلمية RAG :يجلب المصطلح الذي تُأرجم سابقاً .عقد .1500$ 
- مكاتب البحث االستشاري :تقارير قطاعية مبنية على وثائق متراكمة. 3000$للتقرير. ّ متعطش RAG .يقلب اقتصاد اإلنتاج. السوق العربي للخدمات األكاديمية

ّ  المخ١١.٩ طط المعماري PDF papers │ ▼ ┐────────────────┌ │ Diagnoser

│ ┘───────┬────────└ │ ┐──────────────┼──────────────┌ ▼ ┐──────────┌ │

PyPDF │Paddle│ │ ▼ ▼ ┐─────────┌ ┐─────────┌ │ Tesseract│ │ GPT-4 V │

│ (scanned) / │ │ (clean) │ ┘────┬─────└ ┘────┬────└ ┘────┬────└

│ │ │ ┘───────────────┼─────────────└ ▼ ┐───────────────┌ │ Unstructured

│ │(tables, figs) │ ┘───────┬───────└ │ ▼ ┐─────────────────────────┌ │ .Splitter + Refs Extr

│ ┘────────────┬────────────└ │ ▼ ┐─────────────────────────┌ │

Embeddings + VectorDB │ │ Refs sub-collection + │ ┘────────────┬────────────└ │ ▼ ┐─────────────────────────┌ │

,Agent with: search │ │ find_citations, tables │ ┘─────────────────────────└

</div>

---

[← Ch 9](chapter-09.md) · [Home](README.md) · [Ch 11 →](chapter-11.md)
{% endraw %}
