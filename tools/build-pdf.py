#!/usr/bin/env python3
"""Build the designed HTML for one ai-learning-log entry.

usage: python3 tools/build-pdf.py 01-python/day-03-functions.md /tmp/day-03.html

Prints the entry title on the last line of stdout. print-pdf.mjs turns the HTML
into the PDF, using Google Chrome over the DevTools protocol (no extra packages).
"""
import html
import re
import sys

STAGES = {
    "01-python": (1, "Python"),
    "02-math": (2, "Math for ML"),
    "03-data-analysis": (3, "Data analysis"),
    "04-machine-learning": (4, "Machine learning"),
    "05-deep-learning": (5, "Deep learning"),
    "06-computer-vision": (6, "Computer vision"),
    "07-nlp-and-transformers": (7, "NLP and transformers"),
    "08-generative-ai": (8, "Generative AI"),
    "09-deployment-and-mlops": (9, "Deployment and MLOps"),
}

SECTION_KINDS = {
    "what it says": "summary",
    "key ideas": "ideas",
    "what usually trips people up": "pitfalls",
    "what i did not understand": "questions",
    "exercise": "exercise",
    "my answer": "answer",
    "sources": "sources",
}


def inline(text):
    """Escape HTML, then re-apply the markdown marks the log uses, keeping URLs clickable."""
    text = html.escape(text, quote=False)
    tokens = []

    def stash(value):
        tokens.append(value)
        return "\x00%d\x00" % (len(tokens) - 1)

    text = re.sub(r"`([^`]+)`", lambda m: stash("<code>" + m.group(1) + "</code>"), text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        lambda m: stash('<a href="%s">%s</a>' % (m.group(2), m.group(1))),
        text,
    )
    text = re.sub(
        r"<(https?://[^>]+)>",
        lambda m: stash('<a href="%s">%s</a>' % (m.group(1), m.group(1))),
        text,
    )
    text = re.sub(
        r"(https?://[^\s<)\x00]+)",
        lambda m: stash('<a href="%s">%s</a>' % (m.group(1), m.group(1))),
        text,
    )
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w<])_([^_]+)_(?![\w>])", r'<span class="note">\1</span>', text)
    return re.sub("\x00(\\d+)\x00", lambda m: tokens[int(m.group(1))], text)


def parse(md_text):
    lines = md_text.splitlines()
    title, source_text, source_url = "", "", ""
    sections = []
    current = None
    for raw in lines:
        line = raw.rstrip()
        if line.startswith("# ") and not title:
            title = line[2:].strip()
            continue
        m = re.match(r"\*\*Source:\*\*\s*(.+)$", line)
        if m:
            value = m.group(1).strip()
            u = re.search(r"<(https?://[^>]+)>|(https?://\S+)$", value)
            if u:
                source_url = (u.group(1) or u.group(2)).strip()
                value = value[: u.start()].strip(" —-")
            source_text = value.rstrip(" —-")
            continue
        if re.match(r"\*\*Time spent:\*\*", line):
            continue
        m = re.match(r"##\s+(.+)$", line)
        if m:
            heading = m.group(1).strip()
            current = [SECTION_KINDS.get(heading.lower(), "other"), heading, []]
            sections.append(current)
            continue
        if current is not None:
            current[2].append(line)
    return title, source_text, source_url, sections


def blocks(raw_lines):
    out, para, lst = [], [], None
    for line in raw_lines + [""]:
        if not line.strip():
            if para:
                out.append(("p", " ".join(para)))
                para = []
            if lst:
                out.append(lst)
                lst = None
            continue
        m = re.match(r"^\s*[-*]\s+(.*)$", line)
        n = re.match(r"^\s*\d+[.)]\s+(.*)$", line)
        if m:
            if para:
                out.append(("p", " ".join(para)))
                para = []
            if not lst or lst[0] != "ul":
                if lst:
                    out.append(lst)
                lst = ["ul", []]
            lst[1].append(m.group(1).strip())
        elif n:
            if para:
                out.append(("p", " ".join(para)))
                para = []
            if not lst or lst[0] != "ol":
                if lst:
                    out.append(lst)
                lst = ["ol", []]
            lst[1].append(n.group(1).strip())
        else:
            if lst:
                out.append(lst)
                lst = None
            para.append(line.strip())
    return out


CSS = """
@page { size: A4; margin: 16mm 14mm 18mm 14mm; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font-family: "DejaVu Sans", sans-serif; font-size: 9.6pt; line-height: 1.55; color: #1f2937; }
.kicker { display: flex; gap: 2.5mm; align-items: center; font-size: 7.6pt; letter-spacing: .13em;
  text-transform: uppercase; color: #4338CA; font-weight: 700; }
.kicker .sep { color: #c7d2fe; }
h1 { font-family: "Quicksand", "DejaVu Sans", sans-serif; font-weight: 700; font-size: 20pt;
  line-height: 1.2; color: #111827; margin: 3mm 0 4mm; }
.rule { height: 3px; border-radius: 2px; margin-bottom: 5mm;
  background: linear-gradient(90deg, #4338CA 0%, #6366F1 55%, #F59E0B 100%); }
.source { background: #EEF2FF; border: 1px solid #c7d2fe; border-radius: 6px; padding: 3mm 3.5mm; margin-bottom: 4mm; }
.source .label { font-size: 7.2pt; letter-spacing: .12em; text-transform: uppercase; color: #4338CA; font-weight: 700; margin-bottom: 1mm; }
.source .value { font-size: 9.4pt; color: #1e1b4b; }
.source .url { margin-top: 1mm; font-size: 8pt; color: #4338CA; word-break: break-all; font-family: "DejaVu Sans Mono", monospace; }
.meta { display: flex; gap: 6mm; font-size: 8pt; color: #6b7280; padding-bottom: 3mm; border-bottom: 1px solid #e5e7eb; margin-bottom: 6mm; }
section { margin-bottom: 5.5mm; break-inside: auto; }
section.answer, section.questions, section.exercise { break-inside: avoid; }
h2 { font-family: "Quicksand", "DejaVu Sans", sans-serif; font-size: 12.5pt; font-weight: 700; color: #111827;
  margin: 0 0 2.5mm; display: flex; align-items: center; gap: 2.5mm; break-after: avoid; }
h2 .num { font-family: "DejaVu Sans Mono", monospace; font-size: 8.4pt; font-weight: 700; color: #fff;
  background: #4338CA; border-radius: 4px; padding: 0.7mm 1.8mm; letter-spacing: .04em; }
p { margin: 0 0 2.4mm; }
ul { margin: 0 0 1.5mm; padding: 0; list-style: none; }
li { position: relative; padding-left: 5.5mm; margin-bottom: 1.5mm; }
li::before { content: ""; position: absolute; left: 0; top: 1.7mm; width: 2mm; height: 2mm; background: #4338CA; border-radius: 1px; }
.pitfalls { background: #FFFBEB; border-left: 3px solid #F59E0B; border-radius: 4px; padding: 3mm 3.5mm 1.5mm; }
.pitfalls li::before { background: #D97706; }
.pitfalls h2 .num { background: #B45309; }
.exercise { background: #F5F3FF; border: 1px solid #ddd6fe; border-radius: 6px; padding: 3mm 3.5mm 1.5mm; }
ol { margin: 0 0 1.5mm; padding-left: 5mm; }
ol li { padding-left: 1mm; }
ol li::before { content: none; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.4pt; background: #F3F4F6;
  border: 1px solid #e5e7eb; border-radius: 3px; padding: 0 1mm; }
.note { color: #6b7280; font-style: italic; }
a { color: #4338CA; text-decoration: none; }
.lines { border-bottom: 1px solid #e5e7eb; height: 6.5mm; }
.answer-box { border: 1px dashed #c7d2fe; border-radius: 6px; padding: 3mm 3.5mm; background: #fafaff; }
.answer-box p.note { margin-bottom: 2mm; }
.sources { background: #F9FAFB; border: 1px solid #e5e7eb; border-radius: 6px; padding: 3mm 3.5mm 1.5mm; }
.sources h2 .num { background: #6B7280; }
.sources li { font-size: 8.3pt; color: #4b5563; margin-bottom: 1.8mm; }
.sources li::before { background: #9CA3AF; }
.sources a { color: #4338CA; word-break: break-all; }
"""


def render(md_path, out_path):
    md_text = open(md_path, encoding="utf-8").read()
    title, source_text, source_url, sections = parse(md_text)

    parts = md_path.split("/")
    fname = parts[-1]
    folder = parts[-2] if len(parts) > 1 else ""
    stage_no, stage_name = STAGES.get(folder, ("", folder))
    m = re.search(r"day-(\d+)", fname)
    day_no = int(m.group(1)) if m else 0

    parts_html = ['<header class="masthead">']
    parts_html.append(
        '<div class="kicker"><span>AI learning log</span><span class="sep">/</span>'
        f'<span>Day {day_no:02d}</span><span class="sep">/</span>'
        f'<span>Stage {stage_no} &middot; {html.escape(stage_name)}</span></div>'
    )
    parts_html.append(f"<h1>{inline(title)}</h1>")
    parts_html.append('<div class="rule"></div>')
    if source_text or source_url:
        parts_html.append('<div class="source"><div class="label">Source</div>')
        parts_html.append(f'<div class="value">{inline(source_text)}</div>')
        if source_url:
            parts_html.append(f'<div class="url">{html.escape(source_url)}</div>')
        parts_html.append("</div>")
    parts_html.append(
        '<div class="meta"><span>Time spent: ____________ hours</span>'
        f'<span>{html.escape(folder)}</span><span>{html.escape(fname)}</span></div>'
    )
    parts_html.append("</header>")

    num = 0
    for kind, heading, raw in sections:
        num += 1
        cls = kind if kind in ("pitfalls", "exercise", "questions", "answer", "sources") else ""
        parts_html.append(f'<section class="{cls}">')
        parts_html.append(f'<h2><span class="num">{num:02d}</span><span>{inline(heading)}</span></h2>')
        if kind in ("questions", "answer"):
            note = "".join(
                f'<p class="note">{inline(b[1])}</p>' for b in blocks(raw) if b[0] == "p"
            )
            if kind == "answer":
                parts_html.append('<div class="answer-box">')
                if note:
                    parts_html.append(note)
                parts_html.append('<div class="lines-wrap">' + '<div class="lines"></div>' * 7 + "</div>")
                parts_html.append("</div>")
            else:
                if note:
                    parts_html.append(note)
                parts_html.append('<div class="lines-wrap">' + '<div class="lines"></div>' * 3 + "</div>")
        else:
            for b in blocks(raw):
                if b[0] == "p":
                    parts_html.append(f"<p>{inline(b[1])}</p>")
                elif b[0] == "ul":
                    parts_html.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + "</ul>")
                elif b[0] == "ol":
                    parts_html.append("<ol>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + "</ol>")
        parts_html.append("</section>")

    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>{CSS}</style></head>
<body>
{chr(10).join(parts_html)}
</body></html>
"""
    open(out_path, "w", encoding="utf-8").write(doc)
    return title


if __name__ == "__main__":
    print(render(sys.argv[1], sys.argv[2]))
