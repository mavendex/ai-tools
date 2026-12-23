#!/usr/bin/env python3
"""The Knowing Slater — David's order, 2026-12-22 ("slide that gear in").

Reads fresh knowings from the sources that actually exist in this cell,
wonks each one mechanically (grade + collide), and slates the keepers to
~/workspace/corps/substrate/SLATE.md with a proposed lane and a proposed
application. Everything proposed lands UNSETTLED — David rules; the gear
never applies anything itself (Gleaner discipline).

Honesty contract (SPARK's): the machine prepares, it does not know. Every
grade is a labeled MECHANICAL PRE-GRADE: PRESSED only when the knowing's
own text carries a verifiable anchor (number, path, stamp, URL, dated
record); otherwise UNSETTLED. IMAGINED is never assigned by this tool.

Spec: ~/workspace/forge/KNOWING-SLATER-SPEC-2026-12-22.md
State: ~/workspace/forge/knowing-slater-state.json (per-source byte
offsets; a re-run over unchanged sources slates nothing).
Stdlib only.
"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Chicago")
except Exception:
    TZ = None

HOME = os.path.expanduser("~")
FORGE = os.path.join(HOME, "workspace", "forge")
SUBSTRATE = os.path.join(HOME, "workspace", "corps", "substrate")
STATE_PATH = os.path.join(FORGE, "knowing-slater-state.json")
SLATE_PATH = os.path.join(SUBSTRATE, "SLATE.md")

LANES = ["Books", "Apps", "Machines", "Inventions", "Business", "Story"]
LANE_FILES = {lane: os.path.join(SUBSTRATE, lane.upper() + ".md") for lane in LANES}

APPLICATIONS = {
    "Books": "Candidate material for the Books lane — David to rule: harvest toward a book or slate entry, park, or drop.",
    "Apps": "Candidate for the Apps lane — David to rule: route to the named app's queue, park, or drop.",
    "Machines": "Candidate for the Machines lane — David to rule: attach to the machine/run record, park, or drop.",
    "Inventions": "Candidate for the Inventions lane — David to rule: attach to an invention note, park, or drop.",
    "Business": "Candidate for the Business lane — David to rule: attach to the money/entity work, park, or drop.",
    "Story": "Candidate for the Story lane — David to rule: attach to the story/teaching record, park, or drop.",
    None: "No lane proposed — David to rule a lane for it, or drop it.",
}

LAPTOP_RE = re.compile(r"CURSOR\s*=\s*(\d+)\s*\|\s*KNOWING\s*=\s*(.+?)\s*$")
ANCHOR_PATTERNS = [
    ("stamp", re.compile(r"\b600\.\d{3}\b|\bsp_[0-9a-f]{8,}\b")),
    ("URL", re.compile(r"https?://\S+")),
    ("path", re.compile(r"(?:~/|/home/hatch/)[\w./\-]+|\b[\w\-]+(?:\.md|\.py|\.log|\.json)\b")),
    ("date", re.compile(r"\b20\d{2}-\d{2}-\d{2}\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},?\s+20\d{2}\b")),
    ("number", re.compile(r"\$[\d,]+(?:\.\d+)?|\b\d{1,3}(?:,\d{3})+(?:\.\d+)?\b|\b\d+\.\d+\b|\b\d+%\b")),
]
WORD_RE = re.compile(r"[a-z][a-z\-]{3,}")
STOPWORDS = set("""that this with from have been were they them then than into about would there their these those where which while being david muse house words word same only also just like more most other over under each made makes make filed live state notes note page lane lanes corps
""".split())


def today_str():
    now = datetime.now(TZ) if TZ else datetime.now()
    return now.strftime("%Y-%m-%d")


def lane_vocabularies():
    """Distinctive vocabulary per lane: words appearing in exactly one lane page."""
    per_lane = {}
    docfreq = {}
    for lane, path in LANE_FILES.items():
        words = set()
        if os.path.exists(path):
            with open(path, encoding="utf-8", errors="replace") as f:
                words = {w.strip("-") for w in WORD_RE.findall(f.read().lower())}
        words = {w for w in words if len(w) >= 4 and w not in STOPWORDS}
        per_lane[lane] = words
        for w in words:
            docfreq[w] = docfreq.get(w, 0) + 1
    return {lane: {w for w in words if docfreq[w] == 1} for lane, words in per_lane.items()}


def find_anchor(text):
    for kind, pat in ANCHOR_PATTERNS:
        m = pat.search(text)
        if m:
            return kind, m.group(0)[:60]
    return None, None


def propose_lane(text, vocabs):
    words = {w.strip("-") for w in WORD_RE.findall(text.lower())}
    scores = {}
    evidence = {}
    for lane in LANES:
        ev = sorted(words & vocabs[lane])
        scores[lane] = len(ev)
        evidence[lane] = ev
    best = max(LANES, key=lambda l: (scores[l], -LANES.index(l)))
    if scores[best] >= 2:
        return best, evidence[best]
    return None, []


def clean(text):
    text = re.sub(r"\s+", " ", text).strip()
    text = text.strip("*_ ").strip()
    return text


def candidates_from_laptop(path, lines, first_line_no):
    out = []
    for i, raw in enumerate(lines):
        m = LAPTOP_RE.search(raw)
        if m:
            out.append({
                "text": clean(m.group(2)),
                "source": "laptop-stream.log",
                "ref": f"line {first_line_no + i} · cursor {m.group(1)}",
                "anchor_text": clean(m.group(2)),
            })
    return out


def candidates_from_sparks(path, lines, first_line_no):
    out = []
    for i, raw in enumerate(lines):
        s = raw.strip()
        if s.startswith("- ") and len(s) > 8:
            text = clean(s[2:])
            if text:
                out.append({
                    "text": text,
                    "source": "SPARKS-LOG.md",
                    "ref": f"line {first_line_no + i}",
                    "anchor_text": text,
                })
    return out


def candidates_from_daylog(path, lines, first_line_no):
    out = []
    for i, raw in enumerate(lines):
        low = raw.lower()
        if "laptop" in low and ("pull" in low or "pending" in low):
            continue
        if "collision" in low or "daily-sparks" in low or "sparks report" in low:
            text = clean(raw.strip().lstrip("- ").strip())
            if len(text) > 20:
                out.append({
                    "text": text,
                    "source": os.path.basename(path),
                    "ref": f"line {first_line_no + i}",
                    "anchor_text": text,
                })
    return out


def read_new_lines(path, state):
    """Return (new_lines, first_line_number) and advance the stored offset."""
    key = path
    entry = state["sources"].get(key, {"offset": 0, "lines": 0})
    if not os.path.exists(path):
        return [], entry["lines"] + 1
    size = os.path.getsize(path)
    if size < entry["offset"]:
        entry = {"offset": 0, "lines": 0}
    with open(path, "rb") as f:
        f.seek(entry["offset"])
        blob = f.read()
    text = blob.decode("utf-8", errors="replace")
    lines = text.splitlines()
    first = entry["lines"] + 1
    state["sources"][key] = {"offset": entry["offset"] + len(blob), "lines": entry["lines"] + len(lines)}
    return lines, first


SLATE_HEADER = """# THE SLATE — knowings awaiting David's ruling

The queue the Knowing Slater files to (spec: `~/workspace/forge/KNOWING-SLATER-SPEC-2026-12-22.md`).
Every entry is a PROPOSAL with a mechanical pre-grade — **UNSETTLED until David rules.**
The gear proposes; it never applies. Lane pages link here; they are not edited by the gear.

"""


def main():
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, encoding="utf-8") as f:
            state = json.load(f)
    else:
        state = {"sources": {}, "next_id": 1, "slated_hashes": []}
    seen_hashes = set(state.get("slated_hashes", []))

    day = today_str()
    daylog = os.path.join(HOME, "memory", day + ".md")
    sources = [
        (os.path.join(FORGE, "laptop-stream.log"), candidates_from_laptop),
        (os.path.join(FORGE, "SPARKS-LOG.md"), candidates_from_sparks),
        (daylog, candidates_from_daylog),
    ]

    vocabs = lane_vocabularies()
    total_read = 0
    slated = []
    unsettled_no_anchor = 0
    duplicates = 0
    lane_dist = {}

    for path, extractor in sources:
        lines, first = read_new_lines(path, state)
        cands = extractor(path, lines, first)
        total_read += len(cands)
        for c in cands:
            h = hashlib.sha256(c["text"].lower().encode()).hexdigest()
            if h in seen_hashes:
                duplicates += 1
                continue
            kind, anchor = find_anchor(c["anchor_text"])
            lane, evidence = propose_lane(c["text"], vocabs)
            if not kind and not lane:
                continue  # read, not slated — stays in its source
            seen_hashes.add(h)
            if kind:
                grade = "PRESSED"
                grade_line = f"PRESSED — mechanical pre-grade: anchor = {kind} `{anchor}`."
            else:
                grade = "UNSETTLED"
                grade_line = "UNSETTLED — mechanical pre-grade: no verifiable anchor in the text."
                unsettled_no_anchor += 1
            lane_line = (f"{lane} — mechanical proposal; evidence words: {', '.join(evidence[:8])}"
                         if lane else "none proposed — no lane evidence at threshold")
            lane_dist[lane or "none"] = lane_dist.get(lane or "none", 0) + 1
            sid = state["next_id"]
            state["next_id"] += 1
            text = c["text"] if len(c["text"]) <= 400 else c["text"][:400] + " …[truncated; full text at source]"
            slated.append(
                f"## S-{sid:04d} · {day} · {grade} — mechanical pre-grade\n"
                f"- **Knowing:** {text}\n"
                f"- **Source:** {c['source']} · {c['ref']}\n"
                f"- **Grade:** {grade_line}\n"
                f"- **Lane:** {lane_line}\n"
                f"- **Proposed application:** {APPLICATIONS[lane]}\n"
                f"- **Status:** UNSETTLED — awaiting David's ruling. The gear proposes; it never applies.\n"
            )

    if slated:
        new_file = not os.path.exists(SLATE_PATH)
        with open(SLATE_PATH, "a", encoding="utf-8") as f:
            if new_file:
                f.write(SLATE_HEADER)
            f.write("\n".join(slated) + "\n")

    state["slated_hashes"] = sorted(seen_hashes)
    state["last_run"] = datetime.now(TZ).isoformat() if TZ else datetime.now().isoformat()
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1)

    print(f"READ = {total_read} candidate knowings")
    print(f"SLATED = {len(slated)}")
    print(f"DUPLICATES SKIPPED = {duplicates}")
    print(f"UNSETTLED (no anchor) among slated = {unsettled_no_anchor}")
    print("LANES = " + (", ".join(f"{k}:{v}" for k, v in sorted(lane_dist.items())) or "none"))
    print(f"SLATE = {SLATE_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
