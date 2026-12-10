# Notes — roadmap-jazz-guitar-skill (with_skill)

## Process
- The run was interrupted by a rate limit after the first directory listing. On resume, the outputs folder was empty, so the task restarted cleanly.
- I did **not** open the skill's `evals/` folder, the workspace `eval_metadata.json`, or the `without_skill` outputs.
- I did not modify any skill file.

## Skill files read (per the SKILL.md mode table: PLACE without being able to ask, then ROADMAP)
- `SKILL.md`
- `assets/roadmap_template.md`
- `references/bridges.md`
- `references/domains.md`: creative arts and motor family, knowing vs doing, level-system mapping
- `references/resources.md`: protocol and catalogue
- `references/levels.md` §3–5: placement and scoring
- `references/tutoring.md` §4–7: prompts, exit ticket, exam
- `references/learning-science.md` §7: AI evidence and rules
- `references/examples.md`: for calibration only

## Mode decisions
- **Mode: PLACE (one-shot) → ROADMAP.** The user cannot answer follow-ups, so I inferred the level and stated the assumption in one line. I added an 8-item self-check labelled L1–L4, with a scoring table that covers every result, mixed ones included. Each result points to a bridge in the reply or the file, or says plainly that the plan would change.
- **Placement:** Knowing L1 / Doing L1→L2 (jagged profile). The user gave no sign of seventh chords, intervals or functional harmony, but has barre technique and pentatonic blues soloing.
  - Next level: L2.
  - Assumed final target: L3, from "capire e suonare l'armonia jazz"; L4 only if professional.
- **Next bridge in full:** L1→L2, "dalle forme alle funzioni", ~50 h / 10 weeks at 5 h/week. Later bridges are compact in the file, with one line each in chat.
- **Personalisation:**
  - Blues → the first jazz tune is jazz blues in F, and the week-1 exercise uses his A blues with shells.
  - Pentatonic → "A minor pentatonic contains Am7" as the bridge to arpeggios.
  - Tab-only reader → staff notation is not required for L2; it is flagged as an L3 prerequisite with a catch-up line (~20–25 h).
  - 5 h/week → 5 × 60' sessions.
- **Delivery:** "In breve" block of 79 words. Chat reply ~2,170 words including tab and tables, within the 1,500–2,200 ROADMAP budget. The full bridge card, 10-week plan, exam with answer keys, later bridges, AI prompts and log are in the roadmap file.

## Files produced
| File | Content |
|---|---|
| `response.md` | The chat reply |
| `roadmap_armonia_jazz_chitarra.md` | Full roadmap in Italian |
| `flashcard_armonia_jazz_anki.txt` | 45 Italian cards, made with `scripts/make_anki_deck.py`; deck "Armonia jazz chitarra::L1-L2"; level tags |
| `calendario_armonia_jazz.md` / `.ics` | See below |

**How the calendar was built:**
- `scripts/review_schedule.py --lang it`, with weekly Monday kick-offs (50') from 14/12/2026 to 15/2/2027.
- Review intervals 1, 3, 7, 14, 28 days. I chose them instead of the default 1, 3, 7, 14, 30 so that reviews land on session days (Mon/Tue/Thu).
- `--skip` for 24–26/12, 31/12, 1/1, 6/1.
- A small post-processing script in the scratchpad added the two AI-free mini-tests (Sat 9/1, Sat 6/2) and the boss fight (Sat 20/2/2027) to both the `.md` and the `.ics`.
- I checked the ICS: CRLF line endings, lines ≤75 octets, 46 balanced VEVENTs. An earlier pass broke the CRLF endings; I regenerated and fixed it.
- The dates in the reply, the roadmap and the calendar agree.

## What I verified and how
**Web searches (13, via WebSearch):**
- *The First 100 Jazz Chords for Guitar* (Joseph Alexander, Fundamental Changes) — 3 searches. Confirmed it exists, plus the publisher page URL, "four essential chord types", audio examples, jazz sequences with alterations and substitutions, and a Goodreads beginner-level review. **Not confirmed:** whether it uses tab, the year, the price. All are labelled in the outputs.
- WIRED "Jacob Collier Explains Music in 5 Levels of Difficulty ft. Herbie Hancock". Confirmed it is about harmony, from January 2018, ~15 min.
- Jens Larsen: confirmed the videos/pages "Jazz Chord Essentials – Shell Voicings" and "The Easy Jazz Chords Every Beginner Should Start With" on jenslarsen.nl and YouTube.
- jazzguitar.be: confirmed the lesson "Shell Jazz Guitar Chords (For Beginners)" exists. Its tab content is assumed, not confirmed.
- Mark Levine, *The Jazz Theory Book*: confirmed an Italian edition (Curci, 2009, ISBN 9788863950083) via a Booko listing. Current availability is not confirmed.
- Italian jazz guitar books: found Phil Capone, *Esplora la chitarra jazz* (Volontè & Co., 2021, Italian edition of *Exploring Jazz Guitar*, Schott/Hal Leonard, 192 pp. in English, audio online), and Fabio Mariani, *Corso professionale di chitarra jazz/pop*. Retailers disagree on Capone's level (beginner vs intermediate); tab not confirmed.
- No verifiable Italian YouTube channel for jazz guitar at this level. In the outputs I said so plainly and gave search queries instead.
- iReal Pro: confirmed a one-time purchase at $21.99 on the US App Store, built-in swing/bossa styles, and community charts. The Android and EUR prices are not confirmed.
- teoria.com "Seventh Chord Ear Training": confirmed.
- musictheory.net fretboard quiz and chord-quality exercise: confirmed only indirectly (a forum post and a university page cite them). Labelled that way.

**Direct fetch:** WebFetch could not reach fundamental-changes.com or musictheory.net (hosts not allowed in this sandbox), so I made no further fetches.

**Link check:** `scripts/check_links.py` on the roadmap gave 5 URLs, all marked PROXY (sandbox policy) and 0 BROKEN. The links are therefore unchecked by HTTP. All 5 URLs appeared in search results.

**Music content checked by script (not by search):**
- All 26 tab voicings in the files (ii–V–I patterns A and B in F, B♭, C, E♭; minor ii–V–i in G minor; blues in A; jazz blues in F) were checked by a Python script. It computes the pitch of each fret against the chord formula, with root in the bass and 3rd plus 7th present. All 26 passed.
- The answer keys were checked the same way: 8 chord spellings, F major harmonized, and the *Autumn Leaves* A-section guide-tone lines.
- I corrected two errors in my own draft before finalising:
  - a malformed E♭ pattern-A line (pattern A does not fit in low position for E♭), replaced with pattern B: `x868xx – 6x67xx – x657xx`;
  - a mislabelled "ii–V" in bar 8 of the jazz blues (D7→Gm7 is a V/ii, not a ii–V).

**Cited from memory (labelled [M]):**
- Kenny Burrell, *Midnight Blue* (1963)
- Cannonball Adderley, *Somethin' Else* (1958, *Autumn Leaves*)
- *The Real Book* Vol. 1 (Hal Leonard)
- William Leavitt, *A Modern Method for Guitar* Vol. 1 (Berklee Press)
- Ted Greene, *Chord Chemistry* (1971)
- Siena Jazz summer workshops (2027 dates to verify)
- r/jazzguitar
- *Blue Bossa* (Kenny Dorham) chord structure

**From the skill's own catalogue, not re-searched:** Anki/FSRS, Gemini Notebook (ex NotebookLM, renamed July 2026), AI learning-mode names, and the AI-evidence summary.

## Open uncertainties
- Whether the spine book uses tab. Mitigation in the outputs: chord diagrams are readable by a tab reader; "check the preview before buying".
- Its price and year.
- Current availability of the Italian Levine edition.
- Tab in Capone's Italian edition.
- iReal Pro EUR and Android pricing.
- The mapping of levels to the Italian conservatory path (propedeutico / triennio / biennio) is approximate and labelled as such.
- The time estimates are rough: L1→L2 ~50 h; L2→L3 150–300 h ≈ 7–14 months at 5 h/week.
- The 18:30 session time in the calendar is arbitrary; the outputs say to change it.
