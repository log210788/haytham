"""Build index.html for Haytham's 15 Dec 2026 lesson from the Sanctuary page.

Template: lesson_12-03-2026.html (same engine). Turns: hand-cleaned opening
(recovered from the audio, Krisp missed it) + Krisp transcript shifted by OFFSET.
Run:  python -I _build/build_1215.py
"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_build"))
import data_1215 as D  # noqa: E402

TEMPLATE = os.path.join(ROOT, "lesson_12-03-2026.html")
OUT = os.path.join(ROOT, "index.html")


def secs(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def fmt(s):
    s = int(s)
    return f"{s // 3600:d}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60:02d}:{s % 60:02d}"


def parse(path, speaker_map):
    turns, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.match(r"^(.+?) \| (\d{1,2}:\d{2}(?::\d{2})?)\s*$", line)
        if m:
            cur = {"speaker": speaker_map.get(m.group(1), m.group(1)), "t": secs(m.group(2)), "text": ""}
            turns.append(cur)
        elif cur is not None and line.strip():
            cur["text"] = (cur["text"] + " " + line.strip()).strip()
    return turns


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


smap = {"Speaker 1": "Haytham", "Luis": "Louie", "Louie": "Louie", "Haytham": "Haytham"}
opening = parse(os.path.join(ROOT, "_build", "opening_1215.txt"), smap)
krisp = parse(os.path.join(ROOT, "transcripts", "12-15-2026_krisp.txt"), smap)
for t in krisp:
    t["t"] += D.OFFSET
turns = opening + krisp

# Merge Krisp's split sentences ("Thank you very." / "Much.") is left as-is; apply ASR fixes.
for f in D.ASR_FIXES:
    if f["find"] is None:
        continue
    hit = None
    for t in turns:
        if f["find"] in t["text"]:
            t["text"] = t["text"].replace(f["find"], f["replace"])
            hit = hit or t
    if not hit:
        print("WARN fix not found:", f["find"])
    else:
        f["time"] = fmt(hit["t"])


def krisp_to_lesson(label):
    m = re.match(r"Krisp (\d{2}:\d{2})", label)
    return "🕒 " + fmt(secs(m.group(1)) + D.OFFSET) if m else label


for s in D.STRENGTHS:
    s["time"] = krisp_to_lesson(s["time"])
for p in D.POLISHES:
    p["time"] = krisp_to_lesson(p["time"])

# chapter start times (lesson seconds)
chap_times = [c[0] for c in D.CHAPTERS if c[0] is not None] + [k + D.OFFSET for k in D.KRISP_CHAPTERS]
assert len(chap_times) == len(D.CHAPTERS)
chap_at = {}
for (start, (_, title)) in zip(chap_times, D.CHAPTERS):
    idx = next(i for i, t in enumerate(turns, 1) if t["t"] >= start)
    chap_at[idx] = f"{title} ({fmt(turns[idx - 1]['t'])})"

# Vocabulary marking
vocab_db, first_seen = {}, {}
out_turns = []
for i, t in enumerate(turns, 1):
    tid = f"turn-{i}"
    html = esc(t["text"])
    for key, v in D.VOCAB.items():
        pat = re.compile(v["re"], re.I)
        def wrap(m, key=key):
            return (f'<span class="vocab-mark" data-vkey="{key}" onclick="inspectVocab(\'{key}\')">'
                    f'{m.group(0)}</span>')
        new, n = pat.subn(wrap, html, count=1)
        if n:
            html = new
            if key not in first_seen:
                first_seen[key] = (tid, fmt(t["t"]), t["speaker"], t["text"])
    chap = chap_at.get(i)
    out_turns.append({
        "id": tid,
        "chapterId": f"chap-{i}" if chap else "",
        "chapterTitle": chap or "",
        "speaker": t["speaker"],
        "time": fmt(t["t"]),
        "html": html,
    })

for key, v in D.VOCAB.items():
    if key not in first_seen:
        print("WARN vocab not found in transcript:", key)
        continue
    tid, tm, spk, text = first_seen[key]
    m = re.search(v["re"], text, re.I)
    a = max(0, m.start() - 70)
    snippet = ("…" if a else "") + text[a:m.end() + 70].strip() + ("…" if m.end() + 70 < len(text) else "")
    vocab_db[key] = {
        "word": v["word"], "ipa": v["ipa"], "pos": v["pos"], "level": v["level"], "cat": v["cat"],
        "def": v["def"], "quote": f'{spk} ({tm}): "{snippet}"', "l1": v["l1"], "turnId": tid, "time": tm,
    }


def js(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2).replace("</", "<\\/")


html = open(TEMPLATE, encoding="utf-8").read()

blocks = {
    "LESSON_CONFIG": D.LESSON_CONFIG,
    "VOCAB_DB": vocab_db,
    "TRANSCRIPT_TURNS": out_turns,
    "STUDENT_STRENGTHS": D.STRENGTHS,
    "GENTLE_POLISHES": D.POLISHES,
    "ASR_FIXES": [{k: f[k] for k in ("time", "speaker", "wrong", "right", "note")} for f in D.ASR_FIXES],
    "CULTURAL_PLACES": D.PLACES,
    "QUIZ_QUESTIONS": D.QUIZ,
}
for name, val in blocks.items():
    pat = re.compile(r"(const " + name + r" = )(.*?)(;\n\s*const |\n\s*// CORE)", re.S)
    html, n = pat.subn(lambda m: m.group(1) + js(val) + m.group(3), html, count=1)
    assert n == 1, name

# Static text swaps
for a, b in D.STATIC_SWAPS:
    assert html.count(a) == 1, a[:60]
    html = html.replace(a, b)

# Reflection prompts section
start = html.index("<!-- 3 Thoughtful Conversation Prompts -->")
end = html.index("</section>", start)
html = html[:start] + D.PROMPTS_HTML + "\n    " + html[end:]

open(OUT, "w", encoding="utf-8", newline="\n").write(html)
print("turns", len(out_turns), "vocab", len(vocab_db), "->", OUT)
