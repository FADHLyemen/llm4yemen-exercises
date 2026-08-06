"""
Generalized bilingual exercise extractor for LLM4Yemen textbooks.

Usage:
    python extract.py <book-config.json>

Config format (JSON):
{
    "book_id": "week-6-freelancing",
    "book_title_ar": "العمل الحرّ بالذكاء الاصطناعي",
    "book_title_en": "AI-Powered Freelancing",
    "week": 6,
    "track": "A",
    "pdf_path": "/path/to/book.pdf",   # absolute path
    "chapters": [
        {
            "num": 1,
            "title_ar": "...",
            "title_en": "...",
            "ar_range": [533, 631],     # Arabic exercise line range (from pdftotext output, no -layout)
            "en_range": [6302, 6394]    # English exercise line range
        },
        ...
    ]
}
"""
import re
import os
import sys
import json
import shutil
import subprocess

BIDI = ['\u202A', '\u202B', '\u202C', '\u202D', '\u202E',
        '\u2066', '\u2067', '\u2068', '\u2069',
        '\u200E', '\u200F', '\u061C']


def strip_bidi(s):
    for c in BIDI:
        s = s.replace(c, '')
    return s


def is_page_number(line):
    stripped = strip_bidi(line).strip()
    return bool(re.fullmatch(r'[\d\u0660-\u0669]+', stripped))


def prep_text(lines):
    cleaned = []
    for line in lines:
        line = line.replace('\f', '')
        line = strip_bidi(line).rstrip()
        if not line.strip():
            cleaned.append('')
            continue
        if is_page_number(line):
            continue
        cleaned.append(line)
    result, prev_blank = [], False
    for line in cleaned:
        if not line:
            if not prev_blank:
                result.append('')
            prev_blank = True
        else:
            result.append(line)
            prev_blank = False
    text = '\n'.join(result)
    paragraphs = re.split(r'\n\n+', text)
    joined, buf = [], ""
    for p in paragraphs:
        lns = [l.strip() for l in p.split('\n') if l.strip()]
        para = ' '.join(lns)
        buf = (buf + ' ' + para).strip() if buf else para
        if len(buf) >= 60 or buf.rstrip().endswith(('.', '؟', '!', ':', '"', ')', '(')):
            joined.append(buf)
            buf = ""
    if buf:
        joined.append(buf)
    return '\n\n'.join(joined)


def structure_arabic(text):
    """Impose Markdown structure on Arabic exercises. Handles multiple book patterns."""
    out = text
    # Bare-stem "التمارين" header (Claude Code book): strip leading stem, add our own
    had_bare_stem = bool(re.match(r'^\s*التمارين', out))
    out = re.sub(r'^\s*التمارين\s*', '', out, count=1)
    if had_bare_stem:
        out = "## التمارين\n\n" + out
    # Section header (multiple variants across books)
    out = re.sub(r'إجراءات الفصل', '\n\n## إجراءات الفصل\n', out)
    out = re.sub(r'تمارين عملية', '\n\n## تمارين عملية\n', out)
    # Easy / Medium / Hard difficulty labels (Claude Code book pattern)
    out = re.sub(r'\bسهل\s*:', '\n\n### سهل\n\n', out)
    out = re.sub(r'\bمتوسّ?ط\s*:', '\n\n### متوسّط\n\n', out)
    out = re.sub(r'\bصعب\s*:', '\n\n### صعب\n\n', out)
    out = re.sub(r'تمارين الفصل\s+\S+', lambda m: f'\n\n## {m.group()}\n', out)
    out = re.sub(r'\d+\.\d+\s+تمارين الفصل\s+\S+', lambda m: f'\n\n## {m.group()}\n', out)

    # Individual actions/exercises
    out = re.sub(r'(إجراء\s*[—-]?\s*(\d+))\s*الوقت المتوقَّع\s*:?\s*(\d+(?:\s*(?:إلى|و)\s*\d+)?)\s*دقيقة',
                 lambda m: f'\n\n### {m.group(1)} — الوقت المتوقَّع: {m.group(3)} دقيقة\n', out)
    out = re.sub(r'(تمرين\s*(\d+))\s*[)\(]?\s*[★☆]+\s*[)\(]?\s*[—-]\s*(\d+)\s*(?:دقيقة|min)',
                 lambda m: f'\n\n### {m.group(1)} — {m.group(3)} دقيقة\n', out)

    # Section labels
    out = re.sub(r'\s*ما تفعله\s*:', '\n\n**ما تفعله:** ', out)
    out = re.sub(r'\s*لماذا\s*:', '\n\n**لماذا:** ', out)
    out = re.sub(r'\s*الهدف\s*:', '\n\n**الهدف:** ', out)
    out = re.sub(r'\s*التحقّق\s*:', '\n\n**التحقّق:** ', out)
    out = re.sub(r'\s*المتطلّبات?\s*:', '\n\n**المتطلبات:** ', out)
    out = re.sub(r'\s*المه ?ّ?مة\s*:', '\n\n**المهمّة:** ', out)
    out = re.sub(r'\s*مالحظة ها ّمة\s*:', '\n\n**ملاحظة هامّة:** ', out)
    out = re.sub(r'\s*مالحظة هامة\s*:', '\n\n**ملاحظة هامّة:** ', out)

    # Track A / B (Freelancing pattern)
    out = re.sub(r'للمسار\s*\(?\s*أ\s*\)?\s*[—-]?\s*المستخدم المحترف',
                 '\n\n### للمسار (أ) — المستخدم المحترف\n', out)
    out = re.sub(r'للمسار\s*\(?\s*ب\s*\)?\s*[—-]?\s*ال?مطور',
                 '\n\n### للمسار (ب) — المطوّر\n', out)

    # Checklist at end
    out = re.sub(r'تحقّق قبل الفصل التالي', '\n\n## تحقّق قبل الفصل التالي\n', out)
    out = re.sub(r'•\s*☐\s*', '\n- [ ] ', out)
    out = re.sub(r'•\s*', '\n- ', out)

    out = re.sub(r'\n{3,}', '\n\n', out)
    return out.strip()


def structure_english(text):
    """Impose Markdown structure on English exercises. Handles multiple book patterns."""
    out = text
    for _ in range(3):
        out = re.sub(r'\)([^()]{1,200}?)\(', r'(\1)', out)

    # Remove section-header stems (we'll add our own)
    out = re.sub(r'^\s*Chapter Actions\s*', '', out, count=1)
    out = re.sub(r'^\s*Practical Exercises\s*', '', out, count=1)
    out = re.sub(r'^\s*Chapter \d+ [Ee]xercises\s*', '', out, count=1)
    out = re.sub(r'^\s*Exercises\s*', '', out, count=1)
    out = re.sub(r'\bChapter Actions\b', '', out)
    out = re.sub(r'\bPractical Exercises\b', '', out)

    # Add our own section header
    out = "## Exercises\n\n" + out

    # Easy / Medium / Hard difficulty labels (Claude Code book pattern)
    out = re.sub(r'\bEasy\s*:', '\n\n### Easy\n\n', out)
    out = re.sub(r'\bMedium\s*:', '\n\n### Medium\n\n', out)
    out = re.sub(r'\bHard\s*:', '\n\n### Hard\n\n', out)

    # Individual actions/exercises
    out = re.sub(r'Action\s*(\d+)\s*[—-]\s*Estimated time\s*:\s*(\d+(?:\s*(?:to|-)\s*\d+)?)\s*minutes',
                 lambda m: f'\n\n### Action {m.group(1)} — Estimated time: {m.group(2)} minutes\n', out)
    out = re.sub(r'Exercise\s*(\d+(?:\.\d+)?)\s*[)\(]\s*([★☆]+)\s*[)\(]?\s*[—-]?\s*(\d+)\s*(?:minutes?|min)',
                 lambda m: f'\n\n### Exercise {m.group(1)} ({m.group(2)}) — {m.group(3)} min\n', out)
    out = re.sub(r'Exercise\s*(\d+(?:\.\d+)?)\s*[)\(]\s*([★☆]+)\s*[—-]\s*(\d+)\s*(?:minutes?|min)\s*[)\(]?',
                 lambda m: f'\n\n### Exercise {m.group(1)} ({m.group(2)}) — {m.group(3)} min\n', out)

    # Section labels
    out = re.sub(r'\s*What you do\s*:', '\n\n**What you do:** ', out)
    out = re.sub(r'\s*Why\s*:', '\n\n**Why:** ', out)
    out = re.sub(r'\s*Goal\s*:', '\n\n**Goal:** ', out)
    out = re.sub(r'\s*Task\s*:', '\n\n**Task:** ', out)
    out = re.sub(r'\s*Requirements?\s*:', '\n\n**Requirements:** ', out)
    out = re.sub(r'\s*Verification\s*:', '\n\n**Verification:** ', out)
    out = re.sub(r'\s*Important note\s*:', '\n\n**Important note:** ', out)

    out = re.sub(r'For Track\s*\(?A\)?\s*[—-]\s*The Power User',
                 '\n\n### For Track (A) — The Power User\n', out)
    out = re.sub(r'For Track\s*\(?B\)?\s*[—-]\s*The Developer',
                 '\n\n### For Track (B) — The Developer\n', out)

    out = re.sub(r'Self-Check Before the Next Chapter',
                 '\n\n## Self-Check Before the Next Chapter\n', out)
    out = re.sub(r'•\s*☐\s*', '\n- [ ] ', out)
    out = re.sub(r'•\s*', '\n- ', out)

    out = re.sub(r'\n{3,}', '\n\n', out)
    return out.strip()


def trim_arabic_leaks(ar_text):
    m = re.search(r'الفصل ال(?:ثاني|ثالث|رابع|خامس|سادس|سابع|ثامن|تاسع|عاشر|حادي|أوّل)',
                  ar_text[-500:])
    if m:
        cut_pos = ar_text.rfind(m.group())
        ar_text = ar_text[:cut_pos].rstrip()
    return ar_text


def arabic_numeral(n):
    ar_nums = ["", "الأوّل", "الثاني", "الثالث", "الرابع", "الخامس",
               "السادس", "السابع", "الثامن", "التاسع", "العاشر",
               "الحادي عشر", "الثاني عشر"]
    return ar_nums[n] if 0 <= n < len(ar_nums) else str(n)


def format_chapter(ch, book):
    md = []
    md.append(f"# الفصل {arabic_numeral(ch['num'])} · Chapter {ch['num']}")
    md.append("")
    md.append(f"**{ch['title_ar']}**  ")
    md.append(f"*{ch['title_en']}*")
    md.append("")
    md.append(f"> LLM4Yemen · Track {book['track']} · Week {book['week']} · {book['book_title_en']}  ")
    md.append("> — د. فضل محمد الأكوع · *Dr. Fadhl Mohammed Alakwaa*")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 🇬🇧 English")
    md.append("")
    md.append(ch['en_text'])
    md.append("")
    md.append("---")
    md.append("")
    md.append('<div dir="rtl" lang="ar" markdown="1">')
    md.append("")
    md.append("## 🇸🇦 عربي")
    md.append("")
    md.append(ch['ar_text'])
    md.append("")
    md.append("</div>")
    md.append("")
    md.append("---")
    md.append("")
    total = len(book['chapters'])
    nav = []
    if ch['num'] > 1:
        nav.append(f"[← Ch {ch['num']-1}](chapter-{ch['num']-1:02d}.md)")
    nav.append("[Home](README.md)")
    if ch['num'] < total:
        nav.append(f"[Ch {ch['num']+1} →](chapter-{ch['num']+1:02d}.md)")
    md.append(" · ".join(nav))
    return '\n'.join(md)


def build_readme(book):
    L = []
    L.append(f"# LLM4Yemen · Week {book['week']} · Track {book['track']}")
    L.append(f"## {book['book_title_en']} · {book['book_title_ar']}")
    L.append("")
    L.append(f"**Author:** د. فضل محمد الأكوع · Dr. Fadhl Mohammed Alakwaa  ")
    L.append(f"**Edition:** 2026")
    L.append("")
    L.append("---")
    L.append("")
    L.append("## Chapters · الفصول")
    L.append("")
    L.append("| # | Chapter | العنوان |")
    L.append("| --- | --- | --- |")
    for ch in book['chapters']:
        L.append(f"| **{ch['num']}** | [{ch['title_en']}](chapter-{ch['num']:02d}.md) | {ch['title_ar']} |")
    L.append("")
    L.append("---")
    L.append("")
    L.append("Exercises extracted from source PDF. The English version is clean;")
    L.append("Arabic sections may have minor line-order artifacts from PDF extraction.")
    L.append("Open an issue or PR if you spot anything to fix.")
    L.append("")
    return '\n'.join(L)


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract.py <book-config.json> [path/to/book.pdf]")
        print("")
        print("If the PDF path isn't given, the script looks for the PDF next to the")
        print("config file, one folder up, or in a 'pdfs/' sibling folder.")
        sys.exit(1)

    with open(sys.argv[1], encoding='utf-8') as f:
        book = json.load(f)

    # PDF resolution order: 2nd CLI arg > config path > search near config
    if len(sys.argv) >= 3:
        pdf_path = sys.argv[2]
        if not os.path.exists(pdf_path):
            print(f"ERROR: PDF not found at {pdf_path}")
            sys.exit(1)
    else:
        pdf_path = book['pdf_path']
        if not os.path.exists(pdf_path):
            config_dir = os.path.dirname(os.path.abspath(sys.argv[1]))
            pdf_basename = os.path.basename(pdf_path)
            for candidate in [
                os.path.join(config_dir, pdf_basename),
                os.path.join(config_dir, '..', pdf_basename),
                os.path.join(config_dir, '..', 'pdfs', pdf_basename),
                os.path.join(os.getcwd(), pdf_basename),
                os.path.join(os.getcwd(), 'pdfs', pdf_basename),
            ]:
                if os.path.exists(candidate):
                    pdf_path = candidate
                    break
            else:
                print(f"ERROR: could not find PDF '{pdf_basename}'.")
                print(f"Pass it as a second argument:")
                print(f"    python extract.py {sys.argv[1]} \"C:\\path\\to\\{pdf_basename}\"")
                sys.exit(1)

    print(f"Using PDF: {pdf_path}")

    # Convert PDF to text (no-layout produces cleaner joined paragraphs)
    import tempfile
    txt_path = os.path.join(tempfile.gettempdir(), f"{book['book_id']}.txt")
    subprocess.run(['pdftotext', pdf_path, txt_path], check=True)

    with open(txt_path, encoding='utf-8') as f:
        lines = f.readlines()

    out_dir = os.path.join(os.path.dirname(sys.argv[1]) or '.', 'output', book['book_id'])
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)

    for ch in book['chapters']:
        ar_lines = lines[ch['ar_range'][0]-1:ch['ar_range'][1]]
        en_lines = lines[ch['en_range'][0]-1:ch['en_range'][1]]

        ar_raw = prep_text(ar_lines)
        en_raw = prep_text(en_lines)

        ch['ar_text'] = trim_arabic_leaks(structure_arabic(ar_raw))
        ch['en_text'] = structure_english(en_raw)

        md = format_chapter(ch, book)
        outfile = os.path.join(out_dir, f"chapter-{ch['num']:02d}.md")
        with open(outfile, 'w', encoding='utf-8') as f:
            f.write(md)

    with open(os.path.join(out_dir, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(build_readme(book))

    with open(os.path.join(out_dir, '_config.yml'), 'w', encoding='utf-8') as f:
        f.write(f"theme: jekyll-theme-slate\ntitle: LLM4Yemen · Week {book['week']} Exercises\n")

    print(f"✓ {book['book_id']}: {len(book['chapters'])} chapters → {out_dir}")


if __name__ == '__main__':
    main()
