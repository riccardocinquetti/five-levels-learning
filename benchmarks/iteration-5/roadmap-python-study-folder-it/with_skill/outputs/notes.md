# Notes: roadmap-python-study-folder-it (with skill)

## Skill files read
- `SKILL.md` (whole).
- ROADMAP mode reads: `references/bridges.md` (whole), `references/resources.md` (whole: §1 protocol incl. the CS50 AI-rule note, §3 mix, §5 catalogue, §6 Italian), `assets/roadmap_template.md`, `references/tutoring.md` (whole, especially §5 log, §6 prompts, §7 exam, §8 study folder + setup checklist), `assets/study_rules_template.md`.
- Optional reads used: `references/learning-science.md` §7 (AI rules), `references/domains.md` (engineering family, knowing vs doing, software-engineering level mapping), `references/levels.md` §3–5 (adults at L1–L2, placement and scoring), `references/examples.md` Part B (bridge-card calibration only).
- Ran `scripts/review_schedule.py`, `scripts/check_links.py`; read `--help` of `make_anki_deck.py` (not run: no session cards exist yet).
- Did not open `evals/`, `benchmarks/` (except this output folder) or anything else in the repo.

## Mode decisions
- Request = "tell me my level" + "prepare everything to start" with a study folder on the PC → PLACE (inferred) + ROADMAP + study-folder setup (tutoring.md §8). The user cannot answer, so: level inferred and stated with evidence, plus a 7-item self-check in chat (labelled L1, L2 lettura, L2 scrittura, L3, L3, L4) with a scoring rule covering every result, mixed ones included; the answer key and outcome table live only in `piano.md` §0.
- Placement: jagged profile, Knowing/Reading ~L2 (fragile) / Doing/Writing L1 (reads AI-written VBA/Python "more or less", cannot write alone). Target L3 (autonomous automation: Excel/CSV reports + web APIs). First bridge targets the lagging axis (writing), per domains.md §2.
- CS50P: checked its academic-honesty page. Outside AI (ChatGPT, Claude, Copilot, Gemini) that suggests or completes answers or code is "not reasonable"; only CS50's own AI (CS50 Duck) is allowed. So it is **not** the spine. It is kept as optional parallel lectures (week ↔ unit mapping) and as an AI-free external check under its own rules (free CS50 certificate at ≥70% on each problem + final project). The rules file forbids the tutor from helping on CS50P graded work.
- Spine: a text the tutor can ground on. *Automate the Boring Stuff with Python*, 3rd ed. (Sweigart, 2025, free online, CC). Its later chapters match the goal exactly (ch. 14 Excel/openpyxl, ch. 18 CSV/JSON, ch. 13 requests + weather API). Italian reference: official Python tutorial in Italian (partial translation). Bridge 2 support: McKinney *Python for Data Analysis* 3E (open access), with a pandas 3.0 caveat.
- Profile-driven choices (visible in plan and reply): BOM / part codes / masses examples with invented data only (company-data rule); the Excel "variable = self-recalculating cell" misconception named as threshold concept 1; Italian-Excel CSV quirks (`;` and decimal comma) brought into bridge 1 (ex02, U09); BOM summary mini-project (U10) and the bridge-2 BOM report project with currency conversion via the Frankfurter API; a "me first" rule for his current at-work AI use; a `.vscode/settings.json` turning off VS Code's built-in AI only in the study folder.
- Delivery: chat reply ≈1,850 words (ROADMAP budget 1,500–2,200) with an "In breve" block of ~70 words, level map, self-check, the CS50P verdict, the next bridge's essentials, this week's sessions only, a 4-line exit test, one line per later bridge, the folder and how to start a session, and today's ≤25-minute step. The full bridge card, the week-by-week table, the later bridges, the AI stack and the off-folder quiz prompt are in `studio-python/piano.md` (~4,300 words).

## Study folder created (`outputs/studio-python/` = the user's PC)
- `CLAUDE.md`: rules file filled in from `study_rules_template.md`, in Italian. It loads five-levels-learning in TUTOR mode (EXAM on request), reads the log, plan and calendar, and grounds on ATBS plus the Python docs. Never writes or edits `soluzione.py`; example code only on different problems; no CS50P help; level changes only after an exam. Closes every session with exit ticket, cards (make_anki_deck.py command), log update and next dates. Exams are prepared in `esami/ponte{n}/` beforehand.
- `piano.md`: roadmap following `roadmap_template.md`: profile with the self-check answer key and scoring table, level map with a professional-equivalent column, full Bridge 1 card with a week-by-week table whose dates are copied from the generated calendar, AI-free exit test, compact Bridges 2–3, AI stack, "How a session runs", first step today.
- `diario.md`: progress log (tutoring.md §5 template); first row = placement.
- `calendario/`: `sessioni.json` (22 sessions, 15 Dec 2026 → 6 Feb 2027, Tue/Thu 75 min, Sat 120 min, two sessions in the Christmas weeks), `calendario.md` and `calendario.ics` generated with `review_schedule.py --lang it --time 21:00 --review-minutes 5 --skip 2026-12-24,25,26,31,2027-01-01,06`. Weekly load works out at about 5.3–5.8 h. The calendar was generated first and the plan's table copied from it. No planned session fell on a skipped day.
- `esercizi/U01_basi/ex01_massa_riga/` and `ex02_numero_da_testo/`: `compito.md` + `test_soluzione.py` (5 tests each, edge cases: rounding / float artefact, return vs print, thousands separator, whitespace, return type). Run with `python -m pytest -v` in the exercise folder.
- `.vscode/settings.json`: `"chat.disableAIFeatures": true` (workspace-only).
- Not created yet, by design: `esami/` and `schede/`. The tutor creates them when they are needed (exam prepared before 6 Feb; cards from each session's errors). No Anki deck yet, because no session has produced cards.

## Verification (web, 12 Dec 2026)
- CS50P: fetched cs50.harvard.edu/python/honesty/ (AI policy quoted above), cs50.harvard.edu/python/ (weeks 0–9 + final project, free OCW), cs50.harvard.edu/python/certificate/ (free certificate at ≥70% per problem + final project).
- ATBS 3e: fetched automatetheboringstuff.com (3rd ed. free online, CC license, full chapter list) and chapters 13, 14 and 18 (section headings: requests/raise_for_status/weather API; openpyxl; csv/JSON). Year 2025 from a web search (No Starch / retailer listings).
- Python on Windows: web search + docs.python.org/3/using/windows.html: Python install manager recommended, `python`/`py` commands, per-user installs. Python 3.15 is current (3.15.0 Oct 2026; Italian docs page shows 3.15.3).
- Italian docs: docs.python.org/it/3/tutorial/ is in Italian, partially translated, Python 3.15.3.
- Frankfurter: frankfurter.dev (free, no key, rate-limited, cache advised, base api.frankfurter.dev).
- McKinney PDA 3E: wesmckinney.com/book (open-access HTML, 2022, chapter list).
- pandas 3.0: web search (released 21 Jan 2026; copy-on-write, str dtype).
- VS Code `chat.disableAIFeatures`: web search hitting the official VS Code docs pages.
- Considered and dropped: the Italian translation of Think Python ("Pensare in Python", Zanella). Green Tea Press links it from a page about the 1st (Python 2) edition, so the edition/version was ambiguous.
- `check_links.py` on `piano.md` + `CLAUDE.md`: 17/17 OK.
- Labelled "classic, cited from memory (link checked)": Python Tutor, Exercism, Anki, requests/openpyxl/pytest docs, Python Packaging User Guide, *Fluent Python* (edition flagged "to verify"), python.it.

## Test verification
- pytest is not installed in this environment, and installing it would mean downloading a package, which the user could not approve. So the tests were written with plain `assert` (no pytest imports) and checked with a small stdlib runner (in the scratchpad, outside the outputs). The runner imports each `test_soluzione.py` next to a candidate `soluzione.py` and calls every `test_*` function.
- Reference solutions (never saved in the folder) pass 5/5 for both exercises. Typical wrong solutions fail as intended: no rounding, print instead of return, round to integer, wrong replace order, comma-only replace, returning a string.
- Self-check answer key outputs (items 2–5) were also checked by running the snippets.

## Could not do / caveats
- Could not run the tests under real pytest (see above). The plain-assert tests are standard pytest tests and should behave the same.
- Could not open a real Claude Code session in the folder to test the start phrase end to end.
- The skill's install path on the user's PC is unknown, so `CLAUDE.md` refers to "the five-levels-learning skill folder" generically for `make_anki_deck.py` / `review_schedule.py`.
- Session times in the .ics use a single floating time (21:00), which the script requires. The plan tells the user to move Saturday sessions if he prefers.
- Python Tutor's own AI features were not verified, so the wording is conditional ("if the site offers AI help, don't use it").
