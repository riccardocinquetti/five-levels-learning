# Notes: roadmap jazz guitar (with skill)

## What I did / mode
- Read `SKILL.md`. Mode = **PLACE + ROADMAP** (user asked "dimmi a che livello sono" + plan). One-shot, so no questions: assumed level stated in one line + an 8-item self-check with a scoring rule that points to bridges actually developed (L1→L2 in full; L2→L3 in the file §3.1 with spine, repertoire and exit test; L3 → "plan changes, ask me").
- References read, per the skill's per-mode table: `assets/roadmap_template.md`, `references/bridges.md`, `references/resources.md` (§1–6), `references/domains.md` (creative arts + motor skills, knowing vs doing, mapping to existing scales), `references/levels.md` (§3 adults, §4 placement), `references/tutoring.md` §6 (prompts), `references/learning-science.md` §7 (AI rules), `references/examples.md` (calibration only). I did not open the evals folder.
- Placement: jagged profile. Jazz harmony Knowing L1 / Doing L1; general guitar Doing ≈ L2–L3. Target L3. Next bridge L1→L2, named "dalle forme alle funzioni".
- Profile-driven choices: (1) week 1 uses **his own blues in A**, re-voiced with shells; (2) the jazz blues is presented as "your blues + ii-Vs"; (3) week 8 moves him **from pentatonic to arpeggios**, with a project chorus comparing the two; (4) all voicings are written in **tab-style fret strings**, since he reads tab, not notation; (5) **reading notation** is flagged as a hidden prerequisite for L3 and gets a 15'/week parallel track now; (6) the 5 h/week are split into a concrete weekly template.

## Tools used
- **WebSearch**: 16 searches. Details below.
- **WebFetch**: one attempt on halleonard.com, blocked by the sandbox network policy (host not allowed). I made no further fetch attempts.
- **Bash / Python**:
  - a small script (`scratchpad/voicings.py`) checked the pitch content of every voicing in the reply and the file (35 shapes; all correct, e.g. Dm7 x-5-3-5-x-x = D F C; Cm7b5 x-3-4-3-4-x = C Gb Bb Eb; B°7 x-2-3-1-3-x = B F Ab D);
  - computed weekdays and dates (today Wed 2026-12-09; plan Mon 14 Dec 2026 → Sun 21 Feb 2027; checkpoint Sat 16 Jan; exam Sat 20 Feb).
- **Skill scripts**:
  - `make_anki_deck.py`: 47 Italian cards → `armonia_jazz_L1-L2_anki.txt` (deck "Armonia jazz chitarra::L1-L2", level tags);
  - `review_schedule.py --lang it`: run 4 times, then merged with a small script into one `calendario_armonia_jazz.ics` (91 events) and `calendario_armonia_jazz.md`:
    - Monday concept sessions with spaced reviews (+1, +3, +7, +14, +30 days, 5' each);
    - Wed/Fri 19:15, Sat 10:00 and Sun 18:00 sessions with no reviews (`--intervals ""`);
    - CRLF line endings preserved.
  - `check_links.py` on the roadmap: all 7 URLs returned **PROXY** (sandbox policy). This says nothing about the links themselves. Every URL in the file came from search results.

## Verification log (WebSearch, 9 Dec 2026)
| Item | Verified | Not verified / caveat |
|---|---|---|
| *The First 100 Jazz Chords for Guitar*, Joseph Alexander (Fundamental Changes; ISBN 9781911267621; Kindle ASIN B0752MPLY3, so ~2017) — **spine** | Exists; publisher page URL; "starts from basic principles", reduces chords to 4 essential types, drop voicings and inversions; free audio on publisher download page; on Amazon.it; reviews mention good chord diagrams and players coming from pop/rock/blues | Exact year (inferred ~2017), price, table of contents, presence of TAB (diagrams confirmed by reviews; TAB not confirmed). The reply says "check the index in the preview" |
| *Hal Leonard Jazz Guitar Method*, Jeff Schroedl | 80 pp, TAB, audio online, real standards incl. Autumn Leaves; topics: chords and progressions, comping, chord-melody, soloing, gear | Whether it covers ii-V-I explicitly (not claimed); year |
| *Esplora la chitarra jazz*, Phil Capone (Volontè & Co., 2021, Italian edition ed. Massimiliano Chiaretti, ISBN 9788863888225) | Exists; beginners; audio download; 8 chapters × 2 pieces; Italian version of *Exploring Jazz Guitar* | **TAB not confirmed**: flagged in reply and file |
| Mark Levine, *The Jazz Theory Book* (Sher Music 1995); Italian edition Curci, ISBN 9788863950083 (2009 per listing) | Italian edition exists | Translator; current availability |
| Jens Larsen YouTube (@JensLarsen) | Handle, ~580k subscribers (Nov 2026 trackers), teaches at Royal Conservatory The Hague | Specific videos (I give search queries, not deep links) |
| jazzguitar.be: *Shell Jazz Guitar Chords (For Beginners)*, *Jazz Blues Chord Progressions* (Dirk Laukens) | Pages exist (URLs from results); Cmaj7 shell x3,2,4,xx matches mine | Page content beyond snippets |
| musictheory.net lessons, incl. /lessons/46 "Diatonic Seventh Chords" | Exists | Exercise pages (not cited specifically) |
| teoria.com *Seventh Chord Ear Training* (help page c4e) | Exists; chord types selectable | — |
| iReal Pro | One-time purchase, no subscription; $21.99 US App Store; extra styles are paid in-app purchases | Local Italian price; Android price |
| Functional Ear Trainer | Free on iOS (IAP) and Android, updated 2026 | — |
| Siena Jazz summer workshop | 56th edition, 21 Jul – 7 Aug 2026 | 2027 dates and guitar faculty (the file says to check) |

**Canonical, not searched** (labelled as such in the file): William Leavitt, *A Modern Method for Guitar* Vol. 1 (Berklee Press); Ted Greene, *Chord Chemistry* (1971); The Real Book Vol. 1 (Hal Leonard); *Undercurrent* (Bill Evans & Jim Hall, 1962); Count Basie/Freddie Green; r/jazzguitar; Anki/FSRS and Gemini Notebook (status taken from the skill's own Dec-2026 catalogue).

**Music-theory content checked by reasoning:**
- jazz blues in F and its analysis;
- Autumn Leaves A section (G minor: ii-V-I in Bb, then iiø-V-i in Gm);
- Blue Bossa (16 bars: C minor, with ii-V-I to Db in bars 9–12);
- the answer key for the 12 chord spellings and the harmonized scales of F and Bb;
- the cycle of fourths;
- guide-tone voice leading in the "today" exercise (C→B, F→E; B stays as maj7);
- moving that exercise down 2 frets gives Cm7–F7–Bbmaj7, the opening of Autumn Leaves.

## Open uncertainties / judgement calls
- **Level assumption.** The user mentioned no theory at all, so I assumed L1 knowing. A self-taught player could know some chord construction, which is why the self-check has a "Knowing L2 / Doing L1" branch.
- **Spine choice.** A chord-focused book (First 100 Jazz Chords) rather than an all-round method, because the goal is *harmony* and the user reads diagrams/tab. Hal Leonard (TAB confirmed) is offered as the alternative if he also wants soloing. Phil Capone is the Italian option, with the TAB caveat.
- **Time estimate.** ~50 h for L1→L2 is above the skill's generic B1 range (2–15 h), because this bridge includes motor automation in 12 keys. Labelled as a rough estimate.
- **Conservatory mapping** (L2 ≈ propedeutico entry, L3 ≈ Triennio entry, L4 ≈ end of Triennio/Biennio) is approximate and labelled so.
- **Feedback.** Budget unknown, so two teacher lessons are optional, with a free forum alternative.
- **Holidays.** The plan runs through Christmas. Both reply and calendar say to shift by a week if needed.
- **Length.** The chat reply is ~2,050–2,100 words by `wc` (which counts tab strings and symbols as words). That is within the ROADMAP budget (1,500–2,200) and above the PLACE+plan budget (1,200–1,800); the full plan is in the file and not pasted into chat.

## Output files
- `response.md`: chat reply (Italian).
- `roadmap_armonia_jazz_chitarra.md`: full roadmap, with voicings, chord charts, exam answer key, later bridges, AI prompts and progress log.
- `flashcards_armonia_jazz_L1-L2.md` + `armonia_jazz_L1-L2_anki.txt`: 47 cards.
- `calendario_armonia_jazz.ics` + `calendario_armonia_jazz.md`: 50 sessions + spaced reviews, 14 Dec 2026 → 17 Mar 2027 (last reviews).
