#!/usr/bin/env python3
"""Turn Q/A flashcards into an Anki-importable text file (File > Import in Anki).

Input formats (auto-detected from content):
  * JSON  : [{"front": "...", "back": "...", "level": "L2", "tags": ["x", "y"]}, ...]
  * Markdown table with a header row containing Front/Back (or Question/Answer,
    Domanda/Risposta) and optional Level/Livello and Tags columns
  * TSV / CSV with columns: front, back[, level[, tags]]
  * Plain text blocks:  Q: ...  /  A: ...   (also D: / R: in Italian)
  * Plain lines:        question ; answer

Output: a UTF-8 .txt file with Anki file headers (#separator, #html, #notetype,
#deck, #tags column), so Anki picks the right options automatically.

Usage:
  python make_anki_deck.py cards.md --deck "Inflation::L2-L3" --topic inflation -o inflation_anki.txt
  python make_anki_deck.py cards.json --deck "Jazz harmony" --default-level L3
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import json
import re
import sys
from pathlib import Path

FRONT_KEYS = {"front", "question", "q", "domanda", "fronte"}
BACK_KEYS = {"back", "answer", "a", "risposta", "retro"}
LEVEL_KEYS = {"level", "livello", "lvl"}
TAG_KEYS = {"tags", "tag", "etichette"}
LEVEL_RE = re.compile(r"^L[1-5]$", re.IGNORECASE)


def slug(text: str) -> str:
    text = re.sub(r"[^\w\-]+", "_", text.strip().lower(), flags=re.UNICODE)
    return text.strip("_") or "topic"


def to_field(text: str) -> str:
    """Escape for Anki HTML fields; keep line breaks."""
    text = str(text).strip()
    text = html.escape(text, quote=True)  # a leading " would otherwise be read as a CSV quote by Anki
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)        # **bold**
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)       # `code`
    text = re.sub(r"&lt;br\s*/?&gt;", "<br>", text, flags=re.IGNORECASE)  # <br> typed in Markdown tables
    return text.replace("\r\n", "\n").replace("\n", "<br>").replace("\t", " ")


def norm_tags(raw) -> list[str]:
    if raw is None:
        return []
    if isinstance(raw, (list, tuple)):
        items = raw
    else:
        items = re.split(r"[\s,;]+", str(raw))
    return [slug(t) for t in items if str(t).strip()]


def parse_json(text: str) -> list[dict]:
    data = json.loads(text)
    if isinstance(data, dict):
        data = data.get("cards", [])
    cards = []
    for item in data:
        low = {str(k).lower(): v for k, v in item.items()}
        front = next((low[k] for k in FRONT_KEYS if k in low), None)
        back = next((low[k] for k in BACK_KEYS if k in low), None)
        if front is None or back is None:
            continue
        level = next((low[k] for k in LEVEL_KEYS if k in low), None)
        tags = next((low[k] for k in TAG_KEYS if k in low), None)
        cards.append({"front": front, "back": back, "level": level, "tags": norm_tags(tags)})
    return cards


def split_md_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    # allow escaped pipes \| inside cells
    cells = re.split(r"(?<!\\)\|", line)
    return [c.replace("\\|", "|").strip() for c in cells]


def parse_md_table(text: str) -> list[dict]:
    lines = [l for l in text.splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return []
    header = [h.lower().strip("* ") for h in split_md_row(lines[0])]
    try:
        fi = next(i for i, h in enumerate(header) if h in FRONT_KEYS)
        bi = next(i for i, h in enumerate(header) if h in BACK_KEYS)
    except StopIteration:
        fi, bi = 0, 1
    li = next((i for i, h in enumerate(header) if h in LEVEL_KEYS), None)
    ti = next((i for i, h in enumerate(header) if h in TAG_KEYS), None)
    cards = []
    for line in lines[1:]:
        cells = split_md_row(line)
        if all(re.fullmatch(r":?-{2,}:?", c or "--") for c in cells):
            continue  # separator row
        if len(cells) <= max(fi, bi):
            continue
        cards.append({
            "front": cells[fi],
            "back": cells[bi],
            "level": cells[li] if li is not None and li < len(cells) else None,
            "tags": norm_tags(cells[ti]) if ti is not None and ti < len(cells) else [],
        })
    return cards


def parse_qa_blocks(text: str) -> list[dict]:
    cards, front, back, level = [], None, None, None
    mode = None
    for raw in text.splitlines():
        line = raw.strip()
        m_q = re.match(r"^(?:Q|D|Question|Domanda)\s*[:.)]\s*(.*)$", line, re.IGNORECASE)
        m_a = re.match(r"^(?:A|R|Answer|Risposta)\s*[:.)]\s*(.*)$", line, re.IGNORECASE)
        m_l = re.match(r"^(?:Level|Livello)\s*[:.)]\s*(L[1-5])\b", line, re.IGNORECASE)
        if m_q:
            if front is not None and back is not None:
                cards.append({"front": front, "back": back, "level": level, "tags": []})
            front, back, level, mode = m_q.group(1), None, None, "q"
        elif m_a and front is not None:
            back, mode = m_a.group(1), "a"
        elif m_l:
            level = m_l.group(1)
        elif line and mode == "q":
            front += "\n" + line
        elif line and mode == "a":
            back += "\n" + line
    if front is not None and back is not None:
        cards.append({"front": front, "back": back, "level": level, "tags": []})
    return cards


def parse_delimited(text: str) -> list[dict]:
    sample = text[:4096]
    if "\t" in sample:
        delim = "\t"
    elif sample.count(";") >= sample.count(","):
        delim = ";"
    else:
        delim = ","
    cards = []
    reader = csv.reader(io.StringIO(text), delimiter=delim)
    for row in reader:
        row = [c.strip() for c in row]
        if len(row) < 2 or not row[0] or row[0].startswith("#"):
            continue
        if row[0].lower() in FRONT_KEYS and row[1].lower() in BACK_KEYS:
            continue  # header
        level = row[2] if len(row) > 2 and LEVEL_RE.match(row[2]) else None
        tags = norm_tags(row[3]) if len(row) > 3 else []
        cards.append({"front": row[0], "back": row[1], "level": level, "tags": tags})
    return cards


def parse(text: str) -> list[dict]:
    stripped = text.lstrip()
    if stripped.startswith("[") or stripped.startswith("{"):
        try:
            return parse_json(text)
        except (json.JSONDecodeError, AttributeError, TypeError):
            pass  # e.g. a Markdown file that starts with a [link]
    if re.search(r"^\s*\|.*\|\s*$", text, re.MULTILINE):
        cards = parse_md_table(text)
        if cards:
            return cards
    if re.search(r"^\s*(Q|D|Question|Domanda)\s*[:.)]", text, re.MULTILINE | re.IGNORECASE):
        return parse_qa_blocks(text)
    return parse_delimited(text)


def build(cards: list[dict], deck: str, topic: str | None, default_level: str | None) -> str:
    out = [
        "#separator:tab",
        "#html:true",
        "#notetype:Basic",
        f"#deck:{deck}",
        "#tags column:3",
    ]
    topic_tag = slug(topic) if topic else None
    seen = set()
    for c in cards:
        front, back = to_field(c["front"]), to_field(c["back"])
        if not front or not back or (front, back) in seen:
            continue
        seen.add((front, back))
        tags = list(c.get("tags") or [])
        level = (c.get("level") or default_level or "").strip().upper()
        if LEVEL_RE.match(level):
            tags.append(f"level::{level}")
        if topic_tag:
            tags.append(topic_tag)
        tags.append("five_levels")
        out.append(f"{front}\t{back}\t{' '.join(dict.fromkeys(tags))}")
    return "\n".join(out) + "\n"


def safe_console() -> None:
    """Print what the console cannot encode as \\uXXXX instead of crashing.

    A redirected stdout on Windows uses the ANSI code page (e.g. cp1252), and
    PYTHONIOENCODING / PYTHONUTF8 are ignored under `python -I`."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")


def main(argv=None) -> int:
    safe_console()  # the output path may hold characters the code page lacks
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="cards file (json, md, tsv, csv, txt) or - for stdin")
    ap.add_argument("--deck", default="Five Levels", help="Anki deck name (use :: for subdecks)")
    ap.add_argument("--topic", help="topic tag added to every card")
    ap.add_argument("--default-level", help="L1..L5 used when a card has no level")
    ap.add_argument("-o", "--output", help="output .txt path (default: <input>_anki.txt)")
    args = ap.parse_args(argv)

    text = sys.stdin.buffer.read().decode("utf-8-sig") if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
    cards = parse(text)
    if not cards:
        print("No cards found. Check the input format (see --help).", file=sys.stderr)
        return 1
    result = build(cards, args.deck, args.topic, args.default_level)
    out = Path(args.output) if args.output else Path(
        "anki_cards.txt" if args.input == "-" else Path(args.input).with_suffix("").as_posix() + "_anki.txt")
    out.write_text(result, encoding="utf-8")
    n = result.count("\n") - 5
    print(f"Wrote {n} cards to {out}  (Anki: File > Import, the headers set the options)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
