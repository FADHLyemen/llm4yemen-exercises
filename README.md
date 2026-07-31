# LLM4Yemen — All Chapter Exercises

{% raw %}

Chapter Actions / تمارين الفصل / Practical Exercises extracted from all LLM4Yemen textbooks,
formatted as bilingual Markdown ready for GitHub Pages.

**Author:** د. فضل محمد الأكوع · Dr. Fadhl Mohammed Alakwaa
**Program:** LLM4Yemen · 2026 Cohort

---

## What's inside

| Folder | Week | Track | Chapters | Book |
| --- | --- | --- | --- | --- |
| `week-1-prompt-engineering/` | 1 | A+B | 10 | Prompt Engineering · هندسة الأوامر |
| `week-3b-rag-engineering/`   | 3B | B | 12 | RAG Engineering · التوليد المعزّز بالاسترجاع |
| `week-5b-ai-agents-mcp/`     | 5B | B | 12 | AI Agents & MCP · الوكلاء الأذكياء |
| `week-6-freelancing/`        | 6 | A | 12 | AI-Powered Freelancing · العمل الحرّ |
| `_extractor/`                | — | — | — | Reusable extractor + JSON configs |

Each week folder contains:
- `README.md` — landing page with chapter index
- `_config.yml` — Jekyll theme for GitHub Pages rendering
- `chapter-01.md` … `chapter-NN.md` — bilingual exercise files

Each chapter file has both language sections (English first, then RTL Arabic),
structured with headings, bold labels, and `- [ ]` checkboxes for the self-check items.

---

## Not included

Two books don't have discrete end-of-chapter exercise sections in their PDFs:

- **Week 4A · AI Content Creators**
- **Week 5A · No-Code Automation**

These books integrate practice inline in the chapter body rather than in a dedicated
"Chapter Actions" block. Options:

1. Keep "coming soon" stubs on the site (current state).
2. Author separate exercises using the lecture-deck material as a starting point.
3. If the source Markdown for these books exists (pre-PDF), a light manual pass could
   pull the inline practice moments into a dedicated exercise page.

Two more books in the curriculum weren't uploaded in this session — configs can be
added to `_extractor/configs/` once their PDFs are available:

- **Week 3A · AI Tools for the Arabic Knowledge Worker**
- **Week 4B · Claude Code**

---

## Deployment

### Option A — one repo per week

```bash
cd week-1-prompt-engineering
git init && git add . && git commit -m "Add Week 1 exercises"
git remote add origin https://github.com/fadhlyemen/llm4yemen-w1-exercises.git
git push -u origin main
```

Then enable GitHub Pages on the repo (Settings → Pages → main / root).
Live at `https://fadhlyemen.github.io/llm4yemen-w1-exercises/`.

Repeat for each week.

### Option B — all under the main llm4yemen site

Copy the four week folders into `docs/exercises/` in your existing site repo:

```
llm4yemen-site/
└── docs/
    └── exercises/
        ├── week-1-prompt-engineering/
        ├── week-3b-rag-engineering/
        ├── week-5b-ai-agents-mcp/
        └── week-6-freelancing/
```

They'll be available at
`https://llm4yemen.fadlwork.workers.dev/exercises/week-1-prompt-engineering/`, etc.

---

## Re-running the extractor

If you regenerate any PDF and want to re-extract:

```bash
cd _extractor
python extract.py configs/week-1-prompt-engineering.json path/to/new-book.pdf
```

Output lands in `_extractor/configs/output/week-1-prompt-engineering/` — copy it back to
the corresponding week folder.

If line numbers changed after regeneration (they usually do), update the ranges in the
JSON config first. Find new ranges with:

```bash
pdftotext book.pdf book.txt
grep -n "تمارين\|Exercises\|Chapter Actions\|Practical" book.txt
```

---

## On extraction quality

- **English sections** extract cleanly — publish-ready.
- **Arabic sections** are faithful but may have minor line-order artifacts inside long
  paragraphs (a fundamental limitation of `pdftotext` on WeasyPrint-generated bilingual
  PDFs; the words are right, sometimes joined in slightly different order).
- **Range boundaries** are approximate — occasionally the last few lines of a chapter's
  exercises may bleed into the next chapter's opening paragraph. Trim manually if it
  bothers you, or refine the `en_range` end value in the config.

The definitive-quality path would be extracting from the Cowork source Markdown
(pre-PDF) — if you have those `.md` files somewhere, a five-line `sed` between the
exercise headers gives perfect output without any of these caveats.

---

*جميع الحقوق محفوظة للمؤلف — All rights reserved.*
*Dr. Fadhl Mohammed Alakwaa · LLM4Yemen · 2026*

{% endraw %}
