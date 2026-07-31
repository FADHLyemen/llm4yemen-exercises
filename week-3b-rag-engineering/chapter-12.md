# الفصل الثاني عشر · Chapter 12

{% raw %}

**النشر والإنتاج**  
*Deployment & Production*

> LLM4Yemen · Track B · Week 3 · RAG Engineering  
> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*

---

## 🇬🇧 English

## Exercises

### Exercise 1 (★) — 30 min

**Goal:**  deploy FastAPI to Railway.

**Requirements:**  Railway account + chapter code.

**Task:**  deploy the full app.py to Railway. Test with curl. File: notes/ch12-ex1-deploy.md + Railway URL.

Success test: 
- /health returns 200. 
- /ask with valid key returns an answer. 
- With invalid key returns 401. Hint: railway logs for debugging. Reference: section 12.4.

### Exercise 2 (★) — 25 min

**Goal:**  deploy Streamlit on HF Spaces.

**Requirements:**  the frontend from 12.5.

**Task:**  deploy the frontend. Connect it to your API. File: Space link + screenshot. Success test: 
- Frontend opens publicly. 
- An answer renders within 5 seconds.

Hint: secrets in HF Spaces for environment variables. Reference: section 12.5.

### Exercise 3 (★★) — 45 min

**Goal:**  build a cost dashboard.

**Requirements:**  LangSmith or Phoenix logging queries.

**Task:**  build a Streamlit dashboard showing: 1. Today's/week's query count. 2. Average cost. 3. p95 latency. 4. Top 5 most-asked questions. File: cost_dashboard.py Success test: 
- Displays real data from prior 24 hours. 
- Updates dynamically. 
- At least one query is clickable for detail.

Hint: export LangSmith data as JSON, then read it. Reference: section 12.7.

Exercise 4 (★★★( — 4–5 days of work

**Goal:**  the full capstone.

**Requirements:**  all chapters.

**Task:**  execute the 12.10 plan day by day. Don't shortcut steps. Submission: 
- GitHub repo (public). 
- Live demo URL. 
- Comprehensive README. 
- ADR (PDF or MD). 
- RAGAS report )CSV + summary). 
- Cost analysis. 
- Screenshots.

Success test: 
- Works on a user's machine they haven't seen before. 
- 3 of 5 hypothetical questions answered correctly. 
- RAGAS faithfulness ≤ 0.85. Hint: start small (10 docs), expand gradually. Reference: the entire book.

Final self-assessment ☐ I have a live RAG system at a public URL. ☐ I know the per-query cost precisely. ☐ I can write a client contract with reasonable SLA. ☐ My GitHub project is documented and reproducible. ☐ I am ready to land a first client within two months. And success is from God, and to Him be praise for the completion of this book.

Conclusion "It is only those who have knowledge among His servants that fear Allah." — Quran 35:28

Reader, you are now in a place you were not in days or weeks ago. You have built a working RAG system yourself, and you now know why each piece works, where it breaks, and how to fix it. You have accomplished what many engineers spend months learning. Allow me to summarize what you have gained. You understand why hallucination is not an error but the expected behavior of a probabilistic engine asked about what it has not learned. You know that RAG is the engineering answer, and you know the difference between RAG, fine-tuning, and long context. You know when each one wins.

You master the five stages: ingestion, chunking, embedding, storage, retrieval and generation. You know that each stage has strategies and engineering decisions. You no longer use defaults out of ignorance; you use them because you tried alternatives and learned they fit better. You choose a vector database based on real criteria: data size, deployment constraints, budget. You don't rely on the last thing you heard. And you know the difference between HNSW, IVF, and Flat, and when each is used. You master LangChain but don't depend on it. You know what happens beneath the framework, so when something breaks, you don't freeze. You can write by hand whenever you need control. You master advanced RAG: hybrid search, reranking, query rewriting. You know when each technique is worth its complexity, and when the simplest is enough. You understand Agentic RAG and GraphRAG, and you know they are not "the latest is best" but tools for specific problems.

You evaluate your system numerically via RAGAS, not by impression. You see faithfulness and know that under 0.85 is dangerous. You see context precision and know its drop indicates retrieval issues. These numbers make you a professional, not an amateur. You respect religious text: you preserve tashkeel, document isnād, refuse fatwa and route to a scholar. This is not just technique, it is trust. You process Arabic academia with OCR, extract tables, link citations to references. This is a paid market skill. You deploy, monitor, analyze cost, price, write a contract. You have made yourself an engineer and an entrepreneur at once. You hold two real projects, live at a public URL. You have a documented GitHub repository. You have a published RAGAS evaluation. You have an objective cost analysis. These are not course certificates, but works you show your client. —

Allow me a final, personal word. When I started this book, I told you that isnād in our tradition is not just a procedure, but the foundation of building knowledge. Whoever takes a saying without isnād has taken merchandise from an unknown — he doesn't know if it's stolen or lawful. RAG is bringing back this tradition into the era of language models. When you build a system that answers from trusted sources, citing where it found its answer, you carry the trust of knowledge. In an age when fabricated information is cheaper than the real, the one who insists on isnād becomes precious. And you are now qualified to be among them. I leave you with three counsels. First, write at least one serious application for an institution in your country. If you are in Sana'a, the Islamic centers, the universities, the law offices need it. Offer them your service,

even free at first. Nothing matures the engineer like a real client using his system daily. Second, teach a colleague. When you explain, you uncover the gaps in your understanding. There is reward in teaching your colleague, and reward in multiplying engineers in your country. Third, do not forget the source. When you succeed, mention those who helped you: your parents, teachers, friends, the books you read. And remember God in thanks; He is the One who taught with the pen, taught man what he did not know. I ask God that what you have read be a healing for an ignorance that was in you, a cause for lawful earning that suffices you and your family, and that among you may be those who contribute to building a Yemeni generation that builds AI on the foundation of isnād and trust. Pray for me for forgiveness, for this book is human effort, with shortcomings and omissions. Correct my errors, and thank me for what I got right. وهللا علم.

Dr. Fadhl Mohammed Alakwaa Ramadan 1447 AH — April 2026 CE Scientific References Original RAG papers 1. Lewis, P., Perez, E., Piktus, A., et al. (2020(. RetrievalAugmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS 2020. arXiv:2005.11401. 2. Karpukhin, V., Oguz, B., Min, S., et al. (2020). Dense Passage

Retrieval for Open-Domain Question Answering. EMNLP 2020. arXiv:2004.04906. 3. Izacard, G., & Grave, E. (2021). Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering. EACL 2021. arXiv:2007.01282. 4. Borgeaud, S., Mensch, A., Hoffmann, J., et al. (2022). Improving Language Models by Retrieving from Trillions of Tokens (RETRO). ICML 2022. arXiv:2112.04426.

Embeddings 1. Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. EMNLP 2019. arXiv:1908.10084. 2. Wang, L., Yang, N., Huang, X., et al. (2024). Multilingual E5 Text Embeddings: A Technical Report. arXiv:2402.05672. 3. Neelakantan, A., Xu, T., Puri, R., et al. (2022). Text and Code Embeddings by Contrastive Pre-Training. arXiv: 2201.10005. 4. Lee, J., Dai, Z., Ren, X., et al. (2024). Gecko: Versatile Text Embeddings Distilled from Large Language Models. arXiv:2403.20327.

Vector databases and indexing 1. Malkov, Y. A., & Yashunin, D. A. (2020). Efficient and robust approximate nearest neighbor search using

Hierarchical Navigable Small World graphs. IEEE TPAMI. arXiv:1603.09320. 2. Johnson, J., Douze, M., & Jégou, H. (2017). Billionscale similarity search with GPUs (FAISS). arXiv: 1702.08734. 3. Vespa.ai

documentation (2024).

Hybrid search architectures at scale. https://docs.vespa.ai Chunking and retrieval 1. Liu, N. F., Lin, K., Hewitt, J., et al. (2024). Lost in the Middle: How Language Models Use Long Contexts. TACL. arXiv:2307.03172. 2. Yang, Z., Wang, R., Sun, T., et al. (2023). Hierarchical Retrieval-Augmented Generation. arXiv:2310.11511. 3. Cormack, G. V., Clarke, C. L., & Buettcher, S. (2009). Reciprocal Rank Fusion outperforms Condorcet and Individual Rank Learning Methods. SIGIR 2009.

Reranking 1. Nogueira, R., & Cho, K. (2019). Passage Re-ranking with BERT. arXiv:1901.04085. 2. Cohere (2024). Rerank Multilingual v3.0 Technical Report. https://docs.cohere.com/reference/rerank 3. Chen, J., Xiao, S., Zhang, P., et al. (2024). BGE M3Embedding: Multi-Lingual, Multi-Functionality, MultiGranularity Text Embeddings Through Self-Knowledge Distillation. arXiv:2402.03216.

Advanced RAG 1. Gao, L., Ma, X., Lin, J., & Callan, J. (2023). Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE). arXiv:2212.10496. 2. Asai, A., Wu, Z., Wang, Y., et al. (2024). Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. ICLR 2024. arXiv:2310.11511.

3. Edge, D., Trinh, H., Cheng, N., et al. (2024). From Local to Global: A Graph RAG Approach to Query-Focused Summarization. arXiv:2404.16130.

Evaluation 1. Es, S., James, J., Espinosa-Anke, L., & Schockaert, S. (2024). RAGAS: Automated Evaluation of Retrieval Augmented Generation. arXiv:2309.15217. 2. Chen, J., Lin, H., Han, X., & Sun, L. (2024). Benchmarking Large Language Models in RetrievalAugmented Generation. AAAI 2024. arXiv:2309.01431. 3. Saad-Falcon, J., Khattab, O., Potts, C., & Zaharia, M. (2024). ARES: An Automated Evaluation Framework for Retrieval-Augmented

Generation 2024. arXiv:2311.09476.

Systems.

NAACL Arabic NLP 1. Antoun, W., Baly, F., & Hajj, H. (2020). AraBERT: Transformer-based

Model for Arabic Language Understanding. arXiv:2003.00104. 2. Abdul-Mageed, M., Elmadany, A., & Nagoudi, E. M. B. (2021). ARBERT & MARBERT: Deep Bidirectional Transformers for Arabic. ACL 2021. arXiv:2101.01785. 3. Sennrich, R., Haddow, B., & Birch, A. (2016). Neural Machine Translation of Rare Words with Subword Units (BPE). ACL 2016. arXiv:1508.07909.

OCR 1. Smith, R. (2007). An Overview of the Tesseract OCR Engine. ICDAR 2007. 2. Du, Y., Li, C., Guo, R., et al. (2020). PP-OCR: A Practical Ultra Lightweight OCR System (PaddleOCR). arXiv:2009.09941.

Production architectures 1. Khattab, O., Singhvi, A., Maheshwari, P., et al. (2024). DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines. ICLR 2024. arXiv: 2310.03714. 2. Chase, H. (2023). LangChain: Building applications with

LLMs through composability.

https:// python.langchain.com Open sources for Islamic texts 1. Tanzil Quran Text (2025). Multiple recitations and translations. https://tanzil.net 2. Sunnah.com (2025). Hadith collections in multiple languages. https://sunnah.com 3. Quran.com API (2025). Quranic text and translations API. https://api.quran.com

Educational resources 1. Pinecone Learn (2024). RAG Series: An Engineering Perspective. https://www.pinecone.io/learn 2. LlamaIndex Documentation (2024). Advanced RAG Techniques. https://docs.llamaindex.ai 3. Hugging Face NLP Course (2024). Chapter on RAG. https://huggingface.co/learn/nlp-course

Recommended books 1. Manning, C., Raghavan, P., & Schütze, H. (2008). Introduction

to Information Retrieval.

Cambridge University Press. 2. Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the Dangers of Stochastic Parrots. FAccT 2021. 3. Goldberg, Y. (2017). Neural Network Methods for Natural Language Processing. Morgan & Claypool.

4. Jurafsky, D., & Martin, J. H. (2025). Speech and Language Processing. Stanford CS Open Resource. https://web.stanford.edu/~jurafsky/slp3/

All sources above are accessible via: 
- arXiv.org )open): use the arXiv number for direct access. 
- Academic publishers: ACL Anthology, NeurIPS Proceedings, ICML. 
- Google Scholar: search by title for free copies. When citing in your own work, use the full academic format (APA 7th or Chicago). وهللا علم.

Appendix A — Project 1 Complete Code This appendix contains the full Project 1 code, runnable end-to-end. It integrates the evolution from chapters 2 through 7.

A.1 Project structure rag-project-1/ ├── .env # API keys ├── .gitignore ├── requirements.txt ├── README.md ├── docs/

# PDFs you ingest ├── chroma_db/ # built index (gitigno ├── rag/

│ ├── __init__.py │ ├── ingest.py │ ├── chunker.py │ ├── retriever.py

│ ├── generator.py │ └── pipeline.py └── cli.py # entry point

A.2 requirements.txt openai>=1.40.0 langchain>=0.3.0 langchain-openai>=0.2.0 langchain-chroma>=0.1.0 langchain-community>=0.3.0 chromadb>=0.5.0 pypdf>=4.0.0 rank-bm25>=0.2.2 cohere>=5.0.0 python-dotenv>=1.0.0

tiktoken>=0.7.0 numpy>=1.26.0 A.3 .env.example OPENAI_API_KEY=sk-proj-xxxxxxxx COHERE_API_KEY=xxxxxxxx LANGCHAIN_TRACING_V2=false

A.4 rag/ingest.py """Document loading + Arabic preprocessing."""

import re from pathlib import Path from langchain_community.document_loaders import Py

ARABIC_TASHKEEL = re.compile(r"]ًٌٍَُِّ ["( ْ WHITESPACE = re.compile(r"\s+"(

def normalize_arabic)text: str, keep_tashkeel: bool if not keep_tashkeel: text = ARABIC_TASHKEEL.sub("", text) text = re.sub(r"]"[إأآ, ""ا, text( text = re.sub)r" "ي,""ى, text( text = WHITESPACE.sub)" ", text) return text.strip)(

def load_directory(folder: str(:

"""Load all PDFs in a directory. Returns list o docs = ][ for pdf in sorted)Path(folder).glob)"*.pdf")(: try: loader = PyPDFLoader(str)pdf)( for d in loader.load)(:

d.page_content = normalize_arabic(d d.metadata]"source"[ = pdf.name docs.append(d) except Exception as e:

print)f"]WARN[ Failed loading }pdf{: }e return docs A.5 rag/chunker.py """Recursive Arabic-aware chunking."""

from langchain_text_splitters import RecursiveChara ARABIC_SEPS = ]"\n\n", "\n", " "؟,"." ,""۔, "?", "،

def make_splitter(chunk_size: int = 800, overlap: i return RecursiveCharacterTextSplitter( chunk_size=chunk_size, chunk_overlap=overlap, separators=ARABIC_SEPS, (

def chunk_documents(docs, chunk_size=800, overlap=1 splitter = make_splitter(chunk_size, overlap) return splitter.split_documents)docs)

A.6 rag/retriever.py """Hybrid retriever: vector + BM25 + RRF + Cohere r

import os import numpy as np from rank_bm25 import BM25Okapi import cohere from langchain_chroma import Chroma from langchain_openai import OpenAIEmbeddings

class HybridRetriever:

def __init__(self, persist_dir: str, collection use_cohere_rerank: bool = True(:

self.embeddings = OpenAIEmbeddings(model="t self.vs = Chroma( persist_directory=persist_dir, embedding_function=self.embeddings, collection_name=collection, ) self._bm25 = None

self._all = None self._build_bm25)(

self.cohere = cohere.Client(os.getenv("COHE if use_cohere_rerank and os.getenv)"COH

def _build_bm25(self(: self._all = self.vs._collection.get)( if self._all]"documents"[: self._bm25 = BM25Okapi(

]d.lower)(.split)( for d in self._a (

def add_documents)self, chunks(: self.vs.add_documents)chunks) self._build_bm25)(

def search(self, question: str, k_initial: int if self._bm25 is None or not self._all]"doc return ][ # vector qv = self.embeddings.embed_query(question)

v_res = self.vs._collection.query(

query_embeddings=]qv[, n_results=k_init ( v_ids = v_res]"ids"[]0[ # bm25

scores = self._bm25.get_scores)question.low bm_idx = np.argsort(scores)]::-1[]:k_initia

bm_ids = ]self._all]"ids"[]i[ for i in bm_i # RRF rrf = }{ for rank, did in enumerate(v_ids(: rrf]did[ = rrf.get)did, 0( + 1.0 / )60 for rank, did in enumerate(bm_ids): rrf]did[ = rrf.get(did, 0( + 1.0 / )60

fused = sorted(rrf, key=rrf.get, reverse=Tr candidates = ] )self._all]"documents"[]self._all]"ids"

self._all]"metadatas"[]self._all]"ids" for did in fused [ # rerank

if self.cohere and len(candidates( > k_fina r = self.cohere.rerank( model="rerank-multilingual-v3.0", query=question,

documents=]c]0[ for c in candidates top_n=k_final, ) return ])candidates]item.index[]0[, candidates]item.index[]1[) for item in r.results[ return candidates]:k_final[

A.7 rag/generator.py """LLM answer generation with citations."""

from langchain_openai import ChatOpenAI from langchain_anthropic import ChatAnthropic

from langchain_core.prompts import ChatPromptTempla from langchain_core.output_parsers import StrOutput

PROMPT = ChatPromptTemplate.from_template("""You ar If no answer in sources, say explicitly: "Not avail

Sources: }context{ Question: }question{ Answer (cite source number in brackets ][(:"""(

def make_llm)model: str = "gpt-4o-mini", with_fallb primary = ChatOpenAI( model=model, temperature=0, max_retries=3, ) if with_fallback: try: fallback = ChatAnthropic( model="claude-haiku-4-5",

temperature=0, max_retries=2, timeo (

return primary.with_fallbacks)]fallback except Exception: return primary return primary

def format_context(retrieved): return "\n\n".join(

f"]}i+1{[ (source: }meta.get)'source','?'({ for i, (text, meta) in enumerate(retrieved) (

def answer)retriever, question, k=5, model="gpt-4o- retrieved = retriever.search(question, k_initia if not retrieved:

return "No documents indexed yet. Add docum ctx = format_context)retrieved(

chain = PROMPT | make_llm(model( | StrOutputPar text = chain.invoke)}"context": ctx, "question" sources = ]

}"source": meta.get)"source", "?"), "page": for _, meta in retrieved

[ return text, sources A.8 rag/pipeline.py """End-to-end pipeline."""

from .ingest import load_directory from .chunker import chunk_documents from .retriever import HybridRetriever

class Pipeline:

def __init__(self, persist_dir: str = "./chroma collection: str = "rag1"(:

self.retriever = HybridRetriever(persist_di def ingest(self, folder: str, chunk_size=800, o docs = load_directory)folder( chunks = chunk_documents(docs, chunk_size, self.retriever.add_documents(chunks) return len(docs(, len)chunks(

def ask)self, q, k=5, model="gpt-4o-mini"): from .generator import answer return answer)self.retriever, q, k, model)

A.9 cli.py """CLI entry point.

Usage: python cli.py ingest ./docs python cli.py ask "What is the central idea?" python cli.py chat """

import argparse, time from dotenv import load_dotenv from rag.pipeline import Pipeline

load_dotenv((

def cmd_ingest(args): p = Pipeline)( t0 = time.perf_counter)(

n_docs, n_chunks = p.ingest(args.folder, args.c dt = time.perf_counter)( - t0

print(f"Indexed }n_docs{ pages, }n_chunks{ chun def cmd_ask(args): p = Pipeline)(

text, sources = p.ask(args.question, args.k, ar print("\n" + text + "\n") print("--- Sources ---"( for i, s in enumerate)sources, 1(: print)f"

]}i{[ }s]'source'[{ — page }s]'pa def cmd_chat(args): p = Pipeline)( print("Type 'exit' to quit."( while True: q = input)"\nQuestion: ").strip)( if q.lower)( in }"exit", "quit"{: break

text, sources = p.ask(q, args.k, args.model print("\n" + text)

def main)(: parser = argparse.ArgumentParser)( sub = parser.add_subparsers)(

pi = sub.add_parser("ingest"( pi.add_argument)"folder"(

pi.add_argument)"--chunk-size", type=int, defau pi.add_argument("--overlap", type=int, default= pi.set_defaults)func=cmd_ingest(

pa = sub.add_parser("ask"( pa.add_argument)"question"( pa.add_argument)"--k", type=int, default=5(

pa.add_argument)"--model", default="gpt-4o-mini pa.set_defaults(func=cmd_ask)

pc = sub.add_parser("chat"( pc.add_argument)"--k", type=int, default=5(

pc.add_argument)"--model", default="gpt-4o-mini pc.set_defaults(func=cmd_chat)

args = parser.parse_args)( if hasattr(args, "func"(: args.func)args) else: parser.print_help)(

if __name__ == "__main__": main))

A.10 README.md # RAG Project 1 — Q&A over PDF folder ## Setup

1. Clone the repo, `cd rag-project-1`.

2. `python -m venv .venv && source .venv/bin/activa 3. `pip install -r requirements.txt`.

4. `cp .env.example .env` and fill in keys. 5. Put PDFs in `./docs/`.

## Build the index python cli.py ingest ./docs ## Ask one question

python cli.py ask "What is the central idea?"

## Interactive chat python cli.py chat ## How it works - **Ingestion:** PyPDFLoader + Arabic normalization

- **Chunking:** RecursiveCharacterTextSplitter, Ara - **Storage:** Chroma persistent (./chroma_db(.

- **Retrieval:** Hybrid (vector + BM25 + RRF( + Coh - **Generation:** GPT-4o-mini with Anthropic fallba

## Cost estimate For 100 PDF pages )~50K tokens): - One-time embedding: ~$0.001 - Per query: ~$0.04 )5K context + 500 output) - 1000 queries/month: ~$40

A.11 Running from scratch git clone <repo> cd rag-project-1 python -m venv .venv && source .venv/bin/activate pip install -r requirements.txt cp .env.example .env # fill keys

# put PDFs in ./docs/ python cli.py ingest ./docs # Indexed 42 pages, 156 chunks in 18.3s

python cli.py ask "What is the central idea?" # The answer... # --- Sources --#

]1[ book1.pdf — page 5 # ]2[ book1.pdf — page 7 A.12 Possible improvements 1. Add embedding caching (CacheBackedEmbeddings(. 2. Progress bar during ingestion (tqdm). 3. Unit tests for chunker and retriever. 4. Simple Streamlit interface (streamlit_app.py). 5. Dockerfile for easy deployment. وهللا الموفّق.

Appendix B — Project 2 Complete Code This appendix contains the full Project 2 code )Arabic Academic Research Assistant), runnable and deployable. It integrates the evolution from chapters 8 through 12.

B.1 Project structure rag-project-2/ ├── .env ├── .gitignore ├── requirements.txt ├── Dockerfile ├── Procfile

# Railway ├── README.md ├── papers/ # academic Arabic PDFs ├── chroma_p2/

# vector store ├── api/ │ ├── __init__.py │ ├── app.py │ ├── auth.py

│ └── tools.py # FastAPI ├── core/ │ ├── __init__.py │ ├── preprocess.py

│ ├── ingest.py │ ├── retriever.py │ ├── agent.py │ └── eval.py

├── ui/ │ └── streamlit_app.py └── tests/ └── test_pipeline.py

B.2 requirements.txt fastapi>=0.115.0 uvicorn]standard[>=0.30.0 streamlit>=1.40.0 langchain>=0.3.0 langchain-openai>=0.2.0 langchain-anthropic>=0.2.0 langchain-chroma>=0.1.0 langchain-community>=0.3.0 chromadb>=0.5.0 unstructured]pdf[>=0.14.0 pypdf>=4.0.0 pdf2image>=1.16.0 pytesseract>=0.3.10 rank-bm25>=0.2.2 cohere>=5.0.0 ragas>=0.2.0 slowapi>=0.1.9 python-dotenv>=1.0.0 tiktoken>=0.7.0

numpy>=1.26.0 pandas>=2.0.0 requests>=2.31.0 B.3 core/preprocess.py

"""Academic Arabic preprocessing with OCR fallback.

import re from pathlib import Path from pypdf import PdfReader

TASHKEEL = re.compile(r"]ًٌٍَُِّ ["( ْ WS = re.compile(r"\s+"(

def normalize)text: str, keep_tashkeel: bool = Fals if not keep_tashkeel: text = TASHKEEL.sub("", text) text = re.sub(r"]"[إأآ, ""ا, text( text = re.sub)r" "ي,""ى, text( return WS.sub)" ", text).strip)(

def diagnose_pdf(path: str( -> dict: r = PdfReader)path( n_pages = len)r.pages) text = "" for p in r.pages]:3[: text += p.extract_text)( or "" if len(text( < 200: kind = "scanned" elif len)set)text)( < 30: kind = "encoding-issue" else: kind = "text-clean" return }"path": path, "pages": n_pages,

"kind": kind, "preview_chars": len(text def load_text_pdf(path: str): """Fast path for clean text PDFs.""" r = PdfReader(path( pages = ][ for i, p in enumerate)r.pages):

text = p.extract_text)( or "" pages.append(} "text": normalize(text), "page": i + 1, "source": Path(path).name, {( return pages

def load_scanned_pdf)path: str(: """OCR path with Tesseract.""" from pdf2image import convert_from_path import pytesseract images = convert_from_path)path, dpi=300( pages = ][ for i, img in enumerate)images(:

text = pytesseract.image_to_string)img, lan pages.append(} "text": normalize)text(, "page": i + 1, "source": Path(path).name, {(

return pages def load_pdf_smart)path: str(: diag = diagnose_pdf)path( if diag]"kind"[ == "scanned": return load_scanned_pdf)path(, diag return load_text_pdf)path(, diag

def extract_references)text: str( -> list]str[: m = re.search)

r"(?:|قائمة المراجع|المراجعReferences|Bibli text, re.IGNORECASE, ) if not m: return ][ refs_text = text]m.end)(:[

refs = re.split(r"\n(?=\]\d+\[|\d+\.\s|]
- ·-[\s)

return ]r.strip)( for r in refs if r.strip)) an B.4 core/ingest.py """Folder ingestion pipeline."""

from pathlib import Path from langchain_core.documents import Document

from langchain_text_splitters import RecursiveChara from langchain_openai import OpenAIEmbeddings from langchain_chroma import Chroma

from .preprocess import load_pdf_smart, extract_ref ARABIC_SEPS = ]"\n\n", "\n", " "؟,"." ,""۔, "?", "،

def build_index(papers_dir: str, persist_dir: str = collection: str = "p2"(: files = sorted(Path(papers_dir).glob)"*.pdf")( print(f"Found }len(files){ PDFs."(

all_docs = ][ splitter = RecursiveCharacterTextSplitter) chunk_size=900, chunk_overlap=150,

separators=ARABIC_SEPS, (

for pdf in files: pages, diag = load_pdf_smart)str)pdf)( print(f"

}pdf.name{ — }diag]'kind'[{ (}dia full_text = "\n".join)p]"text"[ for p in pa refs = extract_references(full_text( # main content for p in pages: doc = Document( page_content=p]"text"[, metadata=} "source": p]"source"[, "page": "type": "content", {, ( all_docs.append)doc( # references for r in refs: all_docs.append)Document)

page_content=r, metadata=}"source": pdf.name, "type )(

chunks = splitter.split_documents(

]d for d in all_docs if d.metadata.get("typ )

refs = ]d for d in all_docs if d.metadata.get(" chunks.extend(refs)

emb = OpenAIEmbeddings(model="text-embedding-3vs = Chroma.from_documents(

chunks, emb, persist_directory=persist_dir, collection_name=collection, ) return len(files), len)chunks)

B.5 core/retriever.py """Reuse hybrid retriever from project 1."""

import os import numpy as np from rank_bm25 import BM25Okapi import cohere from langchain_chroma import Chroma from langchain_openai import OpenAIEmbeddings

class P2Retriever:

def __init__(self, persist_dir: str, collection self.embeddings = OpenAIEmbeddings(model="t self.vs = Chroma( persist_directory=persist_dir, embedding_function=self.embeddings, collection_name=collection, ( self._refresh)( api_key = os.getenv("COHERE_API_KEY"(

self.cohere = cohere.Client)api_key( if api def _refresh)self): all_data = self.vs._collection.get)(

self._all = all_data if all_data]"documents"[: self._bm25 = BM25Okapi(

]d.lower)(.split)( for d in all_dat ( else: self._bm25 = None

def search)self, query, k=5, filter_type=None(: if not self._bm25: return ][ # vector qv = self.embeddings.embed_query)query(

where = }"type": filter_type{ if filter_typ v_res = self.vs._collection.query)

query_embeddings=]qv[, n_results=20, wh ( v_ids = v_res]"ids"[]0[ # bm25

scores = self._bm25.get_scores)query.lower( bm_idx = np.argsort)scores(]::-1[]:20[

bm_ids = ]self._all]"ids"[]i[ for i in bm_i if not filter_type or

self._all]"metadatas"[]i[.get("ty # RRF rrf = }{ for r, d in enumerate(v_ids): rrf]d[ = rrf.

for r, d in enumerate(bm_ids(: rrf]d[ = rrf fused = sorted)rrf, key=rrf.get, reverse=Tr cands = ][ for did in fused: try: idx = self._all]"ids"[.index(did)

cands.append)(self._all]"documents"

self._all]"metadatas" except ValueError: continue # rerank if self.cohere and len(cands( > k: r = self.cohere.rerank( model="rerank-multilingual-v3.0", query=query, documents=]c]0[ for c in cands[, top_n=k,

)

return ])cands]item.index[]0[, cands]it for item in r.results[ return cands]:k[

B.6 core/agent.py """Agentic research assistant."""

from langchain_openai import ChatOpenAI from langchain.agents import tool, AgentExecutor, c

from langchain_core.prompts import ChatPromptTempla def build_agent(retriever(: @tool def search_papers(query: str( -> str:

"""Search the academic papers. Pass a speci results = retriever.search)query, k=5, filt return "\n\n".join(

f"]}m.get)'source','?'({ p.}m.get('page for t, m in results (

@tool def find_references)topic: str( -> str:

"""Search the reference lists for a topic o results = retriever.search)topic, k=10, fil return "\n".join(t for t, _ in results)

@tool def list_papers)( -> str:

"""List the papers available in the index." all_data = retriever._all sources = sorted(set( m.get)"source", "") for m in all_data]"metadatas"[ if m )( return "\n".join(f"- }s{" for s in sources

@tool def compare_aspect(paper_a: str, paper_b: str, """Compare an aspect between two papers )e.

Pass each paper filename + the aspect."""

a = retriever.search(f"}aspect{ }paper_a{", b = retriever.search(f"}aspect{ }paper_b{",

return (f"=== }paper_a{ (}aspect{( ===\n" + "\n".join(t]:300[ for t, _ in a( +

f"\n\n=== }paper_b{ )}aspect{) ===\ "\n".join)t]:300[ for t, _ in b)(

tools = ]search_papers, find_references, list_p prompt = ChatPromptTemplate.from_messages(] )"system",

"You are an Arabic academic research assis "1. Use search_papers to search content.\n

"2. Use find_references to search referenc "3. When citing, mention paper name and pa "4. Don't fabricate information.\n" "5. If the question is ambiguous, ask for ("human", "}input{"(, ("placeholder", "}agent_scratchpad{"), [(

llm = ChatOpenAI)model="gpt-4o", temperature=0(

agent = create_openai_tools_agent)llm, tools, p return AgentExecutor(agent=agent, tools=tools,

max_iterations=6, return_i B.7 api/auth.py """API key authentication."""

import os from fastapi import HTTPException, Header API_KEYS = set)filter(None, os.getenv("API_KEYS", "

def verify_api_key(x_api_key: str = Header(...)(: if not API_KEYS or x_api_key not in API_KEYS:

raise HTTPException)401, "Invalid API key") return x_api_key

B.8 api/app.py """FastAPI production endpoint."""

import os, time from fastapi import FastAPI, Depends, HTTPException from fastapi.middleware.cors import CORSMiddleware from pydantic import BaseModel from slowapi import Limiter from slowapi.util import get_remote_address from slowapi.errors import RateLimitExceeded from dotenv import load_dotenv

from core.retriever import P2Retriever from core.agent import build_agent from .auth import verify_api_key

load_dotenv((

app = FastAPI(title="RAG P2 — Arabic Research Assis app.add_middleware)

---

<div dir="rtl" lang="ar" markdown="1">

## 🇸🇦 عربي

## تمارين الفصل الثاني
 عشر تمرين  ٣٠ — )★( ١دقيقة

**الهدف:** نشر  FastAPIعلى .Railway المتطلبات :حساب  + Railwayكود الفصل.

**المهمّة:** انشر  app.pyكامالً على  .Railwayاختبره بـ .curl الملف + notes/ch12-ex1-deploy.md :رابط .Railway اختبار النجاح: 
- health/يُأرجع .200 
- ask/مع  keyصالح يُأرجع إجابة. 
- مع  keyخاطئ يُأرجع .401 تلميح railway logs :لتشخيص الفشل. المرجع :فقرة .١٢.٤

تمرين  ٢٥ — )★( ٢دقيقة

**الهدف:** نشر  Streamlitعلى .HF Spaces المتطلبات :الواجهة من .١٢.٥

**المهمّة:** انشر الواجهة األمامية .اربطها بـ  APIالخاص بك. الملف :رابط .Space + screenshot اختبار النجاح: 
- الواجهة تفتح علناً. ثوان. 
- إجابة تُأعرض خالل 5 ٍ تلميح secrets :في  HF Spacesلمتغيّرات البيئة. المرجع :فقرة .١٢.٥

تمرين  ٤٥ — )★★( ٣دقيقة

**الهدف:** بناء  dashboardللتكاليف. المتطلبات LangSmith :و  Phoenixيس ّجل االستعالمات.

ابن  Streamlit dashboardيعرض: المهمةِ : .1عدد االستعالمات اليوم/األسبوع. .2متوسّط التكلفة. p95 .3الزمن. .4على  5سئلة تكراراً. الملفcost_dashboard.py : اختبار النجاح: 
- يعرض بيانات حقيقية من  24ساعة سابقة. 
- يحدّث ديناميكياً. 
- استعالم واحد على األقل قابل للنقر للتفصيل. تلميح :صدّر بيانات  LangSmithكـ  JSONثم اقر ها. المرجع :فقرة .١٢.٧

تمرين  ٥–٤ — )★★★( ٤أيام عمل

**الهدف:** الكابستون كامالً.

المتطلبات :ك ّل الفصول.

**المهمّة:** نفّذ ّ خطة  ١٢.١٠يوما ً بيوم .ال تختصر خطوات. التسليم: 
- (.GitHub repo )public 
- .Live demo URL 
- READMEشامل. 
- PDF( ADRو .)MD 
- تقرير  + CSV( RAGASمل ّخص). 
- تحليل تكلفة. 
- لقطات شاشة. اختبار النجاح: 
- يعمل من جهاز مستخدم لم يره من قبل. 
- 3من  5سئلة افتراضية يجاب عليها صحيحاً. 
- .RAGAS faithfulness ≤ 0.85 تلميح :ابد صغيرا ً ( 10وثائق) ،توسّع تدريجياً. المرجع :ك ّل الكتاب.

التقييم الذاتي النهائي ي على عنوان عمومي. ☐ لد ّ ي نظام  RAGح ّ ☐ عرف تكلفة استعالم واحد بدقّة. ☐ ستطيع كتابة عقد عميل بـ  SLAمعقول. ☐ مشروعي على  GitHubموثّق وقابل للنسخ. ☐ مستعدّ للحصول على عميل ّول خالل شهرين. وهللا الموفّق ،وله الحمد على إتمام هذا الكتاب.

خاتمة الكتاب ﴿ ِإنَّ َما يَ ْخشَى َّ َ ِم ْن ِعبَا ِد ِه ْالعُلَ َما ُء﴾ — فاطر٢٨ :

يها القارئ ،نت اآلن في موضع لم تكن فيه قبل يام و سابيع .لقد بنيت بنفسك نظام  RAGعامالً ،وتعرف اآلن لماذا تعمل كل قطعة ،و ين تنكسر ،وكيف تُأصلح. لقد نجزت ما يتعلّمه كثير من المهندسين بشهور. دعني ُأل ّخص ما اكتسبته: نت تفهم لماذا الهلوسة ليست خطأً ،بل سلوك متوقّع آللة احتمالية تُأسأل ع ّما لم تتعلّم .نت تعرف ن  RAGهو اإلجابة الهندسية ،وتعرف الفرق بين  RAGوالـ fine-tuningوالسياق الطويل .تعرف متى يفوز ك ٌّل منهم. نت تُأتقن المراحل الخمس :االستيعاب ،التقطيع ،التضمين ،التخزين ،االسترجاع والتوليد .وتعرف ن لك ّل مرحلة استراتيجيات وقرارات هندسية .لم تعد تستخدم جربت غيرها وعرفت نها نسب. القيم االفتراضية بنية الجهل؛ تستخدمها ألنّك ّ

نت تختار قاعدة بيانات متجهية بنا ًء على معايير حقيقية :حجم البيانات ،قيود النشر ،الميزانية .ال تعتمد على آخر شيء سمعته .وتعرف الفرق بين HNSW و IVFو ،Flatو يّها يستخدم متى. نت تُأتقن  LangChainلكنك ال تعتمد عليها .تعرف ما يحدث تحت اإلطار ،فإن انكسر شيء ال تتج ّمد .تستطيع الكتابة باليد متى احتجت تح ّكماً. نت تُأتقن  RAGالمتقدّم :البحث الهجين ،إعادة الترتيب ،إعادة كتابة االستعالم. ّ تستحق ك ّل تقنية تعقيدها ،ومتى تكتفي باألبسط. تعرف متى نت تفهم  Agentic RAGو ،GraphRAGوتعرف نّهما ليسا «األحدث فاألفضل» ،بل دوات لمشاكل محدّدة. نت تُأقيّم نظامك عدديا ً عبر  ،RAGASال عبر االنطباع .ترى الـ faithfulness وتعرف ّن تحت  0.85خطر .ترى الـ  context precisionوتعرف ّن النقص يد ّل على الترتيب .هذه األرقام تجعلك مهنياً ،ال هاوياً. تحول إلى نت تحترم ّ النص الديني :تحفظ التشكيل ،توثّق اإلسناد ،ترفض الفتوى ّ عالم .هذه ليست تقنية فقط ،بل مانة. نت تعالج األكاديميات العربية بـ  ،OCRتستخرج الجداول ،تربط االقتباسات بالمراجع .هذه مهارة سوقية مدفوعة األجر.

نت تنشر ،تراقب ،تحلّل التكلفة ،تُأسعّر ،تكتب عقداً .صنعتَ من نفسك مهندسا ً ومتع ّهدا ً معاً. في يدك مشروعان فعليّان ،حيّان على عنوان عمومي .لديك مستودع GitHub موثّق .عندك تقييم  RAGASمنشور .عندك تحليل تكلفة موضوعي .هذه ليست شهادة دورة ،بل عمال تُأريها لعميلك. — اسمح لي بكلمة خيرة ،شخصية. حين بد ت هذا الكتاب ،قلت لك ّ مجرد إجراء ،بل ساس إن اإلسناد في تراثنا ليس ّ بناء العلم .الذي يأخذ كالما ً بال إسناد ،كأنّه خذ بضاعة من مجهول ،ال يعرف هل هي مسروقة م حالل. RAGهو إعادة هذا التقليد إلى عصر النماذج اللغوية .حين تبني نظاما ً يجيب من مصادر موثوقة ،يذكر ين وجد إجابته ،فأنت تحمل مانة العلم. في زمن صبحت فيه المعلومة المخترعة رخص من الحقيقية ،يصبح من يحرص على اإلسناد ثميناً .و نت اآلن مؤ ّهل لتكون من هؤالء. وصيك بثالث:

ّوالً ،اكتب تطبيقا ً جديا ً واحدا ً على األقل لمؤسّسة في بلدك .إن كنت في صنعاء، فالمراكز اإلسالمية ،الجامعات ،المكاتب القانونية محتاجة .اعرض عليهم خدمتك، حتى لو مجانا ً في البداية .ال شيء يُأنضج المهندس مثل عميل حقيقي يستخدم نظامك يومياً. ثانياً ،علّم زميالً .حين تشرح ،تكتشف ثغرات فهمك .وفي تعليم زميلك جر ،وفي تكاثر مهندسي بلدك جر آخر. تنس المصدر .عندما تنجح ،اذكر من عانك :والديك ،ساتذتك ،صدقاءك، ثالثاً ،ال َ الكتب التي قر تها .واذكر هللاَ بالشكر؛ فهو الذي علّم بالقلم ،علّم اإلنسان ما لم يعلم. ويعف سأل هللا ن يجعل ما قر ت شفا ًء لجه ٍل كان فيك ،وسببا ً في ربح حالل يعفّك ّ ي يبني الذكاء االصطناعي هلك ،و ن يكون منكم من يُأسهم في صناعة جي ٍل يمن ّ على ساس اإلسناد واألمانة. ع لي بالغفران ،فهذا الكتاب جهد بشري ،فيه قصور وإغفال .ص ّححوا خطائي، اد ُأ و شكروني على ما صبت. وهللا علم. د .فضل محمد األكوع رمضان  ١٤٤٧هـ — بريل  ٢٠٢٦م

المراجع العلمية األصليةRAG أبحاث -Retrieval .Lewis, P., Perez, E., Piktus, A., et al. )2020( .1 Augmented Generation for Knowledge-Intensive NLP .NeurIPS 2020. arXiv:2005.11401 .Tasks Dense .Karpukhin, V., Oguz, B., Min, S., et al. )2020( .2 Passage Retrieval for Open-Domain Question .EMNLP 2020. arXiv:2004.04906 .Answering Leveraging Passage .Izacard, G., & Grave, E. )2021( .3 Retrieval with Generative Models for Open Domain .EACL 2021. arXiv:2007.01282 .Question Answering .Borgeaud, S., Mensch, A., Hoffmann, J., et al. )2022( .4 Improving Language Models by Retrieving from Trillions .ICML 2022. arXiv:2112.04426 .of Tokens (RETRO)

)Embeddings( التضمينات :Sentence-BERT .Reimers, N., & Gurevych, I. )2019( .1 .Sentence Embeddings using Siamese BERT-Networks .EMNLP 2019. arXiv:1908.10084 .Wang, L., Yang, N., Huang, X., et al. )2024( .2 .Multilingual E5 Text Embeddings: A Technical Report .arXiv:2402.05672 Text and .Neelakantan, A., Xu, T., Puri, R., et al. )2022( .3 :arXiv .Code Embeddings by Contrastive Pre-Training .2201.10005 Gecko: Versatile .Lee, J., Dai, Z., Ren, X., et al. )2024( .4 .Text Embeddings Distilled from Large Language Models .arXiv:2403.20327

قواعد البيانات المتجهية والفهارس Efficient and .Malkov, Y. A., & Yashunin, D. A. )2020( .1 robust approximate nearest neighbor search using

IEEE .Hierarchical Navigable Small World graphs .TPAMI. arXiv:1603.09320 -Billion .Johnson, J., Douze, M., & Jégou, H. )2017( .2 :arXiv .scale similarity search with GPUs (FAISS) .1702.08734 Hybrid search .Vespa.ai documentation )2024( .3 https://docs.vespa.ai .architectures at scale

التقطيع واالسترجاع Lost in the .Liu, N. F., Lin, K., Hewitt, J., et al. )2024( .1 .Middle: How Language Models Use Long Contexts .TACL. arXiv:2307.03172 Hierarchical .Yang, Z., Wang, R., Sun, T., et al. )2023( .2 .arXiv:2310.11511 .Retrieval-Augmented Generation .Cormack, G. V., Clarke, C. L., & Buettcher, S. )2009( .3 Reciprocal Rank Fusion outperforms Condorcet and .SIGIR 2009 .Individual Rank Learning Methods

إعادة الترتيب Passage Re-ranking .Nogueira, R., & Cho, K. )2019( .1 .arXiv:1901.04085 .with BERT Rerank Multilingual v3.0 Technical .Cohere )2024( .2 https://docs.cohere.com/reference/rerank .Report -BGE M3 .Chen, J., Xiao, S., Zhang, P., et al. )2024( .3 -Embedding: Multi-Lingual, Multi-Functionality, Multi Granularity Text Embeddings Through Self-Knowledge .arXiv:2402.03216 .Distillation

المتقدّمRAG Precise .Gao, L., Ma, X., Lin, J., & Callan, J. )2023( .1 Zero-Shot Dense Retrieval without Relevance Labels .arXiv:2212.10496 .(HyDE) :Self-RAG .Asai, A., Wu, Z., Wang, Y., et al. )2024( .2 Learning to Retrieve, Generate, and Critique through .ICLR 2024. arXiv:2310.11511 .Self-Reflection

From Local .Edge, D., Trinh, H., Cheng, N., et al. )2024( .3 to Global: A Graph RAG Approach to Query-Focused .arXiv:2404.16130 .Summarization

التقييم .Es, S., James, J., Espinosa-Anke, L., & Schockaert, S .1 RAGAS: Automated Evaluation of Retrieval .)2024( .arXiv:2309.15217 .Augmented Generation .Chen, J., Lin, H., Han, X., & Sun, L. )2024( .2 -Benchmarking Large Language Models in Retrieval .AAAI 2024. arXiv:2309.01431 .Augmented Generation .Saad-Falcon, J., Khattab, O., Potts, C., & Zaharia, M .3 ARES: An Automated Evaluation Framework for .)2024( NAACL .Retrieval-Augmented Generation Systems .arXiv:2311.09476 .2024

معالجة اللغة العربية :AraBERT .Antoun, W., Baly, F., & Hajj, H. )2020( .1 Transformer-based Model for Arabic Language .arXiv:2003.00104 .Understanding .Abdul-Mageed, M., Elmadany, A., & Nagoudi, E. M. B .2 ARBERT & MARBERT: Deep Bidirectional .)2021( .ACL 2021. arXiv:2101.01785 .Transformers for Arabic Neural .Sennrich, R., Haddow, B., & Birch, A. )2016( .3 Machine Translation of Rare Words with Subword Units .ACL 2016. arXiv:1508.07909 .(BPE)

OCR An Overview of the Tesseract OCR .Smith, R. )2007( .1 .ICDAR 2007 .Engine PP-OCR: A .Du, Y., Li, C., Guo, R., et al. )2020( .2 .Practical Ultra Lightweight OCR System (PaddleOCR) .arXiv:2009.09941

بنى اإلنتاج .Khattab, O., Singhvi, A., Maheshwari, P., et al. )2024( .1 DSPy: Compiling Declarative Language Model Calls :ICLR 2024. arXiv .into Self-Improving Pipelines .2310.03714 LangChain: Building applications .Chase, H. )2023( .2 //:https .with LLMs through composability python.langchain.com

مصادر مفتوحة للنصوص اإلسالمية Multiple recitations and .Tanzil Quran Text )2025( .1 https://tanzil.net .translations Hadith collections in multiple .Sunnah.com )2025( .2 https://sunnah.com .languages Quranic text and translations .Quran.com API )2025( .3 https://api.quran.com .API

مصادر تعليمية RAG Series: An Engineering .Pinecone Learn )2024( .1 https://www.pinecone.io/learn .Perspective Advanced RAG .LlamaIndex Documentation )2024( .2 https://docs.llamaindex.ai .Techniques .Chapter on RAG .Hugging Face NLP Course )2024( .3 https://huggingface.co/learn/nlp-course

كتب موصى بها .Manning, C., Raghavan, P., & Schütze, H. )2008( .1 Cambridge .Introduction to Information Retrieval .University Press & ,.Bender, E. M., Gebru, T., McMillan-Major, A .2 On the Dangers of Stochastic .Shmitchell, S. )2021( .FAccT 2021 .Parrots Neural Network Methods for .Goldberg, Y. )2017( .3 .Morgan & Claypool .Natural Language Processing

Speech and .Jurafsky, D., & Martin, J. H. )2025( .4 .Stanford CS Open Resource .Language Processing /https://web.stanford.edu/~jurafsky/slp3

:كل المصادر السابقة متاحة عبر . للوصول المباشرarXiv  استخدم رقم:) (مفتوحةarXiv.org 
- ،ACL Anthology، NeurIPS Proceedings :
- الناشرين األكاديميين .ICML . ابحث بالعنوان للحصول على نسخ مجانية:Google Scholar 
- السابع وAPA(  استخدم الصيغة األكاديمية الكاملة،عند االقتباس في عملك .)Chicago .وهللا علم

الملحق أ — كود مشروع  ١كامالً هذا الملحق يحوي كود مشروع  ١كام ً ،قابل للتشغيل من البداية للنهاية. تطور الفصول من الثاني إلى السابع. يجمع ّ

أ ١.هيكل المشروع /rag-project-1 env ├── # API keys. ├── gitignore. ├── requirements.txt ├── README.md ├── # PDFs you ingest ├── )# built index (gitignored ├── /rag │

├── __init__.py │ ├── ingest.py docs/ ma_db/ cli.py chunker.py ──├

│ retriever.py ──├ │ generator.py ──├ │ pipeline.py ──└ │ # entry point ──└

requirements.txt ٢.أ openai>=1.40.0 langchain>=0.3.0 langchain-openai>=0.2.0 langchain-chroma>=0.1.0 langchain-community>=0.3.0 chromadb>=0.5.0 pypdf>=4.0.0 rank-bm25>=0.2.2 cohere>=5.0.0 python-dotenv>=1.0.0 tiktoken>=0.7.0 numpy>=1.26.0

env.example. ٣.أ OPENAI_API_KEY=sk-proj-xxxxxxxx COHERE_API_KEY=xxxxxxxx LANGCHAIN_TRACING_V2=false

rag/ingest.py ٤.أ """.Document loading + Arabic preprocessing"""

import re from pathlib import Path chain_community.document_loaders import PyPDFLoader

ARABIC_TASHKEEL = re.compile(r"]ًٌٍَُِّ [") ْ WHITESPACE = re.compile(r"\s+")

abic(text: str, keep_tashkeel: bool = False) -> str :if not keep_tashkeel text = ARABIC_TASHKEEL.sub("", text) (text ," "ا,"]"[إأآr)text = re.sub

(text ," "ي,""ىr)text = re.sub text = WHITESPACE.sub(" ", text) ()return text.strip

:def load_directory(folder: str)

rectory. Returns list of LangChain Documents""" ][ = docs :for pdf in sorted(Path(folder).glob("*.pdf")) :try loader = PyPDFLoader(str(pdf)) :()for d in loader.load = normalize_arabic(d.page_content) d.metadata]"source"[ = pdf.name docs.append(d) :except Exception as e

nt(f"]WARN[ Failed loading }pdf{: }e{") return docs rag/chunker.py ٥.أ """.Recursive Arabic-aware chunking"""

ext_splitters import RecursiveCharacterTextSplitter ،" ,"?" ," "؟,"." ," "۔,"n\n", "\n\"[ = ARABIC_SEPS

splitter(chunk_size: int = 800, overlap: int = 120) )return RecursiveCharacterTextSplitter ,chunk_size=chunk_size ,chunk_overlap=overlap ,separators=ARABIC_SEPS (

chunk_documents(docs, chunk_size=800, overlap=120) splitter = make_splitter(chunk_size, overlap) return splitter.split_documents(docs)

rag/retriever.py ٦.أ d retriever: vector + BM25 + RRF + Cohere rerank"""

import os import numpy as np from rank_bm25 import BM25Okapi import cohere from langchain_chroma import Chroma from langchain_openai import OpenAIEmbeddings

:class HybridRetriever self, persist_dir: str, collection: str = "rag1 :(use_cohere_rerank: bool = True

IEmbeddings(model="text-embedding-3-small") )self.vs = Chroma ,persist_directory=persist_dir ,embedding_function=self.embeddings ,collection_name=collection ( self._bm25 = None

self._all = None ()self._build_bm25 cohere.Client(os.getenv("COHERE_API_KEY"))

d os.getenv("COHERE_API_KEY") else None :def _build_bm25(self) ()self._all = self.vs._collection.get :if self._all]"documents"[ )self._bm25 = BM25Okapi

() for d in self._all]"documents"[[ (

:def add_documents(self, chunks) self.vs.add_documents(chunks) ()self._build_bm25

on: str, k_initial: int = 20, k_final: int = 5)

_bm25 is None or not self._all]"documents"[ ][ return vector # qv = self.embeddings.embed_query(question)

)v_res = self.vs._collection.query ry_embeddings=]qv[, n_results=k_initial ( v_ids = v_res]"ids"[]0[ bm25 #

._bm25.get_scores(question.lower().split())

_idx = np.argsort(scores)]::-1[]:k_initial[ ids = ]self._all]"ids"[]i[ for i in bm_idx[ RRF # }{ = rrf :for rank, did in enumerate(v_ids)

[ = rrf.get(did, 0) + 1.0 / (60 + rank) :for rank, did in enumerate(bm_ids)

[ = rrf.get(did, 0) + 1.0 / (60 + rank)

rrf, key=rrf.get, reverse=True)]:k_initial[ [ = candidates cuments"[]self._all]"ids"[.index(did)[)

tadatas"[]self._all]"ids"[.index(did)[ for did in fused ] rerank #

f self.cohere and len(candidates) > k_final )r = self.cohere.rerank ,"model="rerank-multilingual-v3.0 ,query=question

ocuments=]c]0[ for c in candidates[ ,top_n=k_final ( ,return ](candidates]item.index[]0[ (candidates]item.index[]1[ ]for item in r.results return candidates]:k_final[

rag/generator.py ٧.أ """.LLM answer generation with citations"""

from langchain_openai import ChatOpenAI from langchain_anthropic import ChatAnthropic

om langchain_core.prompts import ChatPromptTemplate angchain_core.output_parsers import StrOutputParser

)"""أنت مسPROMPT = ChatPromptTemplate.from_template ّر في "غير متوف:ُل صراحة ق،إن لم يوجد جواب في المصادر

:المصادر }context{ }question{ :السؤال (""":(][ اإلجابة )مع اإلشارة لرقم المصدر بين قوسين

l: str = "gpt-4o-mini", with_fallback: bool = True) )primary = ChatOpenAI

l, temperature=0, max_retries=3, timeout=30 ( :if with_fallback :try )fallback = ChatAnthropic ,"model="claude-haiku-4-5

rature=0, max_retries=2, timeout=30 (

turn primary.with_fallbacks(]fallback[)

:except Exception return primary return primary :def format_context(retrieved) )return "\n\n".join ,}meta.get('source','?'){ : )مصدرf"]}i+1{[

for i, (text, meta) in enumerate(retrieved) (

swer(retriever, question, k=5, model="gpt-4o-mini")

iever.search(question, k_initial=20, k_final=k) :if not retrieved ًٌٍَُِّف وثائق أض. "ال توجد وثائق مفهرسة بعدreturn ctx = format_context(retrieved)

in = PROMPT | make_llm(model) | StrOutputParser .invoke(}"context": ctx, "question": question{) [ = sources

rce", "?"), "page": meta.get("page", "?")"{ for _, meta in retrieved

] return text, sources rag/pipeline.py ٨.أ """.End-to-end pipeline"""

from .ingest import load_directory from .chunker import chunk_documents from .retriever import HybridRetriever

:class Pipeline __init__(self, persist_dir: str = "./chroma_db :("collection: str = "rag1 = HybridRetriever(persist_dir, collection)

self, folder: str, chunk_size=800, overlap=120) docs = load_directory(folder) chunk_documents(docs, chunk_size, overlap) self.retriever.add_documents(chunks) return len(docs), len(chunks)

:def ask(self, q, k=5, model="gpt-4o-mini") from .generator import answer return answer(self.retriever, q, k, model)

cli.py ٩.أ .CLI entry point"""

:Usage python cli.py ingest ./docs " "ما الفكرة المركزية للكتاب؟python cli.py ask python cli.py chat """

import argparse, time from dotenv import load_dotenv from rag.pipeline import Pipeline

()load_dotenv :def cmd_ingest(args) ()p = Pipeline ()t0 = time.perf_counter

est(args.folder, args.chunk_size, args.overlap) dt = time.perf_counter() - t0

_docs{ pages, }n_chunks{ chunks in }dt:.1f{s.")

:def cmd_ask(args) ()p = Pipeline

</div>

---

[← Ch 11](chapter-11.md) · [Home](README.md)
{% endraw %}
