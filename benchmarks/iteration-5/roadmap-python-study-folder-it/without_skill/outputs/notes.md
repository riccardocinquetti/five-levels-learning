# Notes (baseline, no skill)

## Constraints followed
- No Skill tool, no SKILL.md read, no repository file opened outside this output folder.
- The user's auto-memory mentions that their own learning skill is the "learning engine". This run is explicitly the no-skill baseline, so I ignored that preference and did not reference the skill.
- Everything written for the user lives in `outputs/studio-python/` (stands for the folder on the user's PC). `response.md` is the chat reply. Scratch scripts (data generator, snippet checks, test venv) stayed in the session scratchpad.

## Key decisions and why
1. **Level**: I placed the user at level 1 of a 0-5 scale I defined ("reader": reads code, can't write from blank). The scale is task-specific (Python for work automation), each level has a verifiable exit criterion, and I labeled the placement *provisional*: it rests only on self-report, and reading AI-written code tends to overstate understanding. To confirm it without follow-up questions, I wrote a 75-minute self-administered placement test. Parts A and B (reading, debugging) are self-graded, part C (writing from blank) is brought to the tutor, and a table maps results to plan changes. The A/B answers come only after part C, because they contain hints for C.
2. **The biggest finding: CS50P's academic honesty policy names Claude** among the AI tools you may not use on assessments. Only CS50's own Duck is allowed. The user's plan ("use Claude as tutor for the exercises") therefore had to be reshaped. Split: CS50 Duck for problem sets and final project; me for concepts, review, checkpoints, setup, and 8 separate "bridge" exercises that apply each CS50P week to BOM/Excel/API work. Bridge exercises are always scheduled *after* that week's pset is submitted. The `CLAUDE.md` tutor rules make future sessions refuse pset/final-project code. The final project proposal gives only the idea, the official requirements checklist and scope tiers, not a function decomposition: the project page says design and implementation are entirely up to the student.
3. **Timeline**: CS50 FAQ estimates 10-20 h per week's problem set, and the lectures total about 16 h. At 6 h/week that is 2-3 calendar weeks per CS50P week. The course deadline is 30 June 2027 (term began 1 Jan 2026). So the plan is 25 weeks (14 Dec 2026 to 6 Jun 2027, about 150 h) plus 3 buffer weeks, with checkpoints on 7 Feb, 4 Apr and 16 May and explicit behind-schedule rules. PS0 is targeted by 27 Dec, which also satisfies the FAQ condition that work carries into an extension only if something was submitted in the current term. Italian holidays (Easter 28 Mar 2027, 25 Apr, 1 May, 2 Jun) are noted. After CS50P, phase 2 (July 2027+) is outlined at the goal level, since detailed planning depends on where he lands.
4. **Work relevance**: CS50P covers `csv` and `requests` but not Excel files. The bridge exercises and the final-project idea fill the gap: openpyxl, an optional pandas step, Italian-locale CSV (`;`, decimal comma, cp1252 vs UTF-8-with-BOM), a live exchange-rate API, regex validation of part codes, and multi-level BOM quantity explosion. All of these come from his stated goals.
5. **Data**: I generated a fictional 3-level gearbox BOM (20 rows, EUR/USD/CHF prices, a few deliberate errors: 2 invalid codes, 1 missing price, decimal quantity) in three formats: xlsx, cp1252 CSV, UTF-8-BOM CSV. Every "expected result" in the exercises (per-supplier totals 482.67 EUR, exploded mass 17.443 kg, invalid rows 9 and 16, regex matches, etc.) was computed by running code on those files.
6. **Confidentiality**: the user is at a manufacturing company. I added a rule against pasting real company BOM/price/supplier data into AI chats without company approval, and against using real data in the CS50P final project (the video goes on YouTube).

## Verified with web search / fetch (12 Dec 2026)
- cs50.harvard.edu/python: weeks 0-9 titles, final project, cs50.dev, CS50.ai.
- /honesty/: Duck allowed; other AI that suggests or completes answers or code is not reasonable, with Claude named explicitly; exclusion is the usual sanction.
- /faqs/: deadline 30 June 2027; term began 1 Jan 2026; possible 6/12-month extension; carry-over condition; 10-20 h per pset estimate; new-edition rule; Gradebook reset.
- /certificate/: at least 70% on every problem and on the final project.
- /project/: required files, main + at least 3 top-level functions, tests for 3+, requirements.txt, README (~500 words), video of at most 3 min with required intro info, `submit50 cs50/problems/2022/python/project`, deadline; "design and implementation ... entirely up to you".
- /psets/0-8: problem counts per set (5,5,5,4,6,4,4,5,3); no pset for week 9; PS0 enrollment steps.
- Lecture length: freeCodeCamp upload of CS50P is about 16 h; Harvard Online lists 10 weeks at 3-9 h/week.
- python.org: latest stable is 3.15.3 (8 Dec 2026); 3.15.0 released 9 Oct 2026; the Windows install manager is the primary download path (docs: `py install`, `py list`, winget ID 9NQ7512CXL7T).
- Python 3.15 What's New: UTF-8 is the default encoding (PEP 686). Used as a teaching point for Excel CSVs on Windows.
- PyPI: pandas 3.1.2 supports 3.11-3.15 with 3.15 wheels; openpyxl 3.1.5 (pure Python, requires >=3.8).
- Frankfurter API: tested live with curl. `/v2/rate/usd/eur` returns `{"date","base","quote","rate"}`; an invalid currency returns HTTP 422 with a message. No key needed.
- Automate the Boring Stuff 3e is free online (ch. 14 Excel, 18 CSV/JSON). Python for Data Analysis 3e has an open-access HTML edition. Requests quickstart (timeouts, raise_for_status).
- All resource URLs in `06-risorse.md` returned HTTP 200.

## Verified locally
- Placement-test snippets A1-A7 and B1-B3 executed; the answer key matches actual output.
- Data files: byte-level check of encodings (cp1252 Ø = 0xD8; UTF-8 file starts with a BOM), and reading the cp1252 file as UTF-8 raises UnicodeDecodeError as the exercise expects.
- `ponte/prova_setup.py` run in a scratch venv (Python 3.13 here; the user will have 3.15): prints "Tutto pronto." with all libraries present, and degrades gracefully when requests or pytest are missing.

## Could not do / caveats
- Could not observe the user's real level. It stays provisional until the placement test.
- Did not verify CS50P lecture-by-lecture durations; I used the ~16 h total.
- I did not check whether the corporate network allows cs50.dev or the Frankfurter API; the setup file covers both fallbacks (home PC, IT/proxy).
- I did not create the user's `c1.py`-`c3.py` or any exercise solutions: by design, the user writes them.
