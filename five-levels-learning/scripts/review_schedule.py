#!/usr/bin/env python3
"""Build a spaced-review schedule (Markdown + .ics calendar) from a study plan.

Each study session gets follow-up review events at expanding intervals
(default +1, +3, +7, +14, +30 days). Reviews of different sessions that land
on the same day are merged into one calendar event, so the daily load stays visible.

Plan input (pick one):
  --plan plan.json   [{"date": "2026-12-14", "title": "Fisher equation", "minutes": 60}, ...]
  --plan plan.csv    date,title[,minutes]
  --start 2026-12-14 --titles "Index numbers|Fisher equation|Phillips curve" --gap-days 3

Usage:
  python review_schedule.py --start 2026-12-14 --titles "A|B|C" --gap-days 2 \
      --time 18:30 --lang it --out-md schedule.md --out-ics schedule.ics

--lang sets the language of every generated label (en, it, es, fr, de, pt).
--skip "2026-12-24,2026-12-25,2026-12-31,2027-01-01" keeps those dates (holidays,
trips) free: study sessions, from --plan or generated, and reviews that fall on
them move to the next day that is not skipped. Moved --plan sessions are listed.
Use the learner's language so the files match the rest of the plan.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path


L10N = {
    "en": {"title": "study & spaced-review schedule", "intervals": "Intervals after each session",
           "days": "days", "rule": "Review = closed-book retrieval (quiz yourself first, then check).",
           "cols": ("Date", "Study", "Reviews (closed-book)", "Est. minutes"),
           "loop": "Loop: predict → learn → generate → retrieve → feedback → schedule.",
           "closed": "Closed-book first, then check.", "review": "Review", "rev_n": "review",
           "cal": "5 levels", "wd": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")},
    "it": {"title": "piano di studio e ripasso distanziato", "intervals": "Intervalli dopo ogni sessione",
           "days": "giorni", "rule": "Ripasso = richiamo a libro chiuso (prima ti interroghi, poi controlli).",
           "cols": ("Data", "Studio", "Ripassi (a libro chiuso)", "Minuti stimati"),
           "loop": "Ciclo: prevedi → impara → genera → richiama → feedback → pianifica.",
           "closed": "Prima a libro chiuso, poi controlla.", "review": "Ripasso", "rev_n": "ripasso",
           "cal": "5 livelli", "wd": ("lun", "mar", "mer", "gio", "ven", "sab", "dom")},
    "es": {"title": "plan de estudio y repaso espaciado", "intervals": "Intervalos tras cada sesión",
           "days": "días", "rule": "Repaso = recuperación a libro cerrado (primero te examinas, luego compruebas).",
           "cols": ("Fecha", "Estudio", "Repasos (libro cerrado)", "Minutos est."),
           "loop": "Ciclo: predice → aprende → genera → recupera → feedback → programa.",
           "closed": "Primero a libro cerrado, luego comprueba.", "review": "Repaso", "rev_n": "repaso",
           "cal": "5 niveles", "wd": ("lun", "mar", "mié", "jue", "vie", "sáb", "dom")},
    "fr": {"title": "plan d'étude et de révision espacée", "intervals": "Intervalles après chaque séance",
           "days": "jours", "rule": "Révision = rappel à livre fermé (d'abord s'interroger, puis vérifier).",
           "cols": ("Date", "Étude", "Révisions (livre fermé)", "Minutes est."),
           "loop": "Boucle : prédire → apprendre → produire → rappeler → feedback → planifier.",
           "closed": "D'abord à livre fermé, puis vérifier.", "review": "Révision", "rev_n": "révision",
           "cal": "5 niveaux", "wd": ("lun", "mar", "mer", "jeu", "ven", "sam", "dim")},
    "de": {"title": "Lern- und Wiederholungsplan", "intervals": "Abstände nach jeder Einheit",
           "days": "Tage", "rule": "Wiederholung = Abruf mit geschlossenem Buch (erst selbst abfragen, dann prüfen).",
           "cols": ("Datum", "Lernen", "Wiederholungen (Buch zu)", "Min. geschätzt"),
           "loop": "Zyklus: vorhersagen → lernen → erzeugen → abrufen → Feedback → planen.",
           "closed": "Erst mit geschlossenem Buch, dann prüfen.", "review": "Wiederholung", "rev_n": "Wiederholung",
           "cal": "5 Stufen", "wd": ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")},
    "pt": {"title": "plano de estudo e revisão espaçada", "intervals": "Intervalos após cada sessão",
           "days": "dias", "rule": "Revisão = recuperação de livro fechado (primeiro testa-te, depois confere).",
           "cols": ("Data", "Estudo", "Revisões (livro fechado)", "Minutos est."),
           "loop": "Ciclo: prever → aprender → gerar → recuperar → feedback → agendar.",
           "closed": "Primeiro de livro fechado, depois confere.", "review": "Revisão", "rev_n": "revisão",
           "cal": "5 níveis", "wd": ("seg", "ter", "qua", "qui", "sex", "sáb", "dom")},
}


def parse_skip(text: str | None) -> set:
    return {date.fromisoformat(x.strip()) for x in (text or "").split(",") if x.strip()}


def bump(d: date, skip: set) -> date:
    """Move a date forward past any skipped day."""
    while d in skip:
        d += timedelta(days=1)
    return d


def load_plan(args) -> list[dict]:
    sessions = []
    skip = parse_skip(args.skip)
    if args.plan:
        p = Path(args.plan)
        text = p.read_text(encoding="utf-8-sig")
        if p.suffix.lower() == ".json" or text.lstrip().startswith("["):
            for item in json.loads(text):
                sessions.append({
                    "date": date.fromisoformat(item["date"]),
                    "title": item["title"],
                    "minutes": int(item.get("minutes", args.study_minutes)),
                })
        else:
            for row in csv.reader(text.splitlines()):
                if not row or row[0].strip().lower() in ("date", "data") or row[0].startswith("#"):
                    continue
                sessions.append({
                    "date": date.fromisoformat(row[0].strip()),
                    "title": row[1].strip(),
                    "minutes": int(row[2]) if len(row) > 2 and row[2].strip() else args.study_minutes,
                })
        for s in sessions:  # a plan date on a skipped day moves like everything else
            moved = bump(s["date"], skip)
            if moved != s["date"]:
                s["moved_from"], s["date"] = s["date"], moved
    elif args.start and args.titles:
        d = bump(date.fromisoformat(args.start), skip)
        for title in (t.strip() for t in args.titles.split("|") if t.strip()):
            sessions.append({"date": d, "title": title, "minutes": args.study_minutes})
            d = bump(d + timedelta(days=args.gap_days), skip)
    else:
        raise SystemExit("Provide --plan FILE or --start DATE --titles 'A|B|C'")
    return sorted(sessions, key=lambda s: s["date"])


def ics_escape(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
            .replace("\r\n", "\\n").replace("\n", "\\n"))


def fold(line: str) -> str:
    """Fold ICS content lines at 75 octets (RFC 5545 §3.1)."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    parts, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        limit = 75 if not parts else 74  # continuation lines start with a space
        if len(cur) + len(b) > limit:
            parts.append(cur.decode("utf-8"))
            cur = b""
        cur += b
    parts.append(cur.decode("utf-8"))
    return "\r\n ".join(parts)


def review_summary(label: str, topic: str, items: list) -> str:
    """Readable title: the topics being reviewed, not a bare count."""
    names = [t for t, _ in items]
    shown = ", ".join(names[:3]) + (f" +{len(names) - 3}" if len(names) > 3 else "")
    return f"🔁 {label} {topic}: {shown}"


def event(uid: str, start: datetime, minutes: int, summary: str, description: str) -> list[str]:
    end = start + timedelta(minutes=minutes)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{stamp}",
        f"DTSTART:{start.strftime('%Y%m%dT%H%M%S')}",
        f"DTEND:{end.strftime('%Y%m%dT%H%M%S')}",
        fold(f"SUMMARY:{ics_escape(summary)}"),
        fold(f"DESCRIPTION:{ics_escape(description)}"),
        "END:VEVENT",
    ]


def safe_console() -> None:
    """Print what the console cannot encode as \\uXXXX instead of crashing.

    A redirected stdout on Windows uses the ANSI code page (e.g. cp1252), and
    PYTHONIOENCODING / PYTHONUTF8 are ignored under `python -I`."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")


def main(argv=None) -> int:
    safe_console()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan")
    ap.add_argument("--start")
    ap.add_argument("--titles")
    ap.add_argument("--gap-days", type=int, default=2)
    ap.add_argument("--intervals", default="1,3,7,14,30", help="days after each session")
    ap.add_argument("--time", default="18:00", help="local start time HH:MM (floating time)")
    ap.add_argument("--study-minutes", type=int, default=50)
    ap.add_argument("--review-minutes", type=int, default=10, help="minutes per reviewed session")
    ap.add_argument("--topic", default="Study")
    ap.add_argument("--skip", help="comma-separated YYYY-MM-DD dates to keep free; sessions "
                                   "(--plan ones too) and reviews on them move to the next day")
    ap.add_argument("--lang", default="en", choices=sorted(L10N), help="language of the generated labels")
    ap.add_argument("--out-md", default="review_schedule.md")
    ap.add_argument("--out-ics", default="review_schedule.ics")
    args = ap.parse_args(argv)

    sessions = load_plan(args)
    intervals = [int(x) for x in args.intervals.split(",") if x.strip()]
    hh, mm = (int(x) for x in args.time.split(":"))
    T = L10N[args.lang]
    skip = parse_skip(args.skip)

    reviews = defaultdict(list)  # date -> [(title, n-th review)]
    for s in sessions:
        prev = s["date"]
        for k, gap in enumerate(intervals, 1):
            # never two reviews of the same item on one day, even after skipping dates
            rd = bump(max(s["date"] + timedelta(days=gap), prev + timedelta(days=1)), skip)
            reviews[rd].append((s["title"], k))
            prev = rd

    # Markdown
    md = [f"# {args.topic} — {T['title']}", "",
          f"{T['intervals']}: {', '.join('+' + str(i) for i in intervals)} {T['days']}. {T['rule']}", "",
          "| " + " | ".join(T["cols"]) + " |", "|---|---|---|---|"]
    all_days = sorted(set([s["date"] for s in sessions]) | set(reviews))
    for d in all_days:
        study = [s for s in sessions if s["date"] == d]
        rv = reviews.get(d, [])
        minutes = sum(s["minutes"] for s in study) + args.review_minutes * len(rv)
        md.append(f"| {d.isoformat()} ({T['wd'][d.weekday()]}) | "
                  f"{'; '.join(s['title'] for s in study) or '—'} | "
                  f"{'; '.join(f'{t} (#{k})' for t, k in rv) or '—'} | {minutes} |")
    Path(args.out_md).write_text("\n".join(md) + "\n", encoding="utf-8")

    # ICS
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//five-levels-learning//review_schedule//EN",
             "CALSCALE:GREGORIAN", fold(f"X-WR-CALNAME:{ics_escape(args.topic)} — {T['cal']}")]
    for s in sessions:
        start = datetime.combine(s["date"], datetime.min.time()).replace(hour=hh, minute=mm)
        uid = hashlib.sha1(f"study|{s['date']}|{s['title']}".encode()).hexdigest() + "@five-levels"
        lines += event(uid, start, s["minutes"], f"📘 {args.topic}: {s['title']}",
                       T["loop"])
    for d, items in sorted(reviews.items()):
        start = datetime.combine(d, datetime.min.time()).replace(hour=hh, minute=mm)
        if any(s["date"] == d for s in sessions):
            start -= timedelta(minutes=args.review_minutes * len(items))  # reviews before new study
        uid = hashlib.sha1(f"review|{d}".encode()).hexdigest() + "@five-levels"
        desc = T["closed"] + " " + "; ".join(f"{t} ({T['rev_n']} #{k})" for t, k in items)
        lines += event(uid, start, args.review_minutes * len(items),
                       review_summary(T["review"], args.topic, items), desc)
    lines.append("END:VCALENDAR")
    # bytes, not text mode: on Windows text mode would turn every \r\n into \r\r\n
    Path(args.out_ics).write_bytes(("\r\n".join(lines) + "\r\n").encode("utf-8"))

    for s in sessions:
        if "moved_from" in s:
            print(f"Moved {s['title']!r}: {s['moved_from']} -> {s['date']} (--skip)")
    # ASCII only in fixed text: titles and paths are covered by safe_console()
    print(f"{len(sessions)} study sessions, {sum(len(v) for v in reviews.values())} reviews on "
          f"{len(reviews)} days -> {args.out_md}, {args.out_ics}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
