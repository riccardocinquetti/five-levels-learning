# Notes: roadmap-jazz-guitar-skill (with_skill, iteration 3)

## How I followed the skill
- I read `SKILL.md` first. Mode: **PLACE + ROADMAP**. The user can't answer, so I used the "when you can't ask" rule: I stated an assumed level with one line of evidence, included a 7-item self-check with labels L1–L4 and scoring for every result, and built the plan from the assumption.
- References I read, as the mode table directs:
  - `assets/roadmap_template.md`;
  - `references/bridges.md` (B1 card plus the template);
  - `references/resources.md` (§1 protocol, catalogue, Italian section, no-web rules);
  - `references/domains.md` (creative arts and motor skills, the knowing vs doing split, mapping to external level systems);
  - `references/levels.md` (Placement section and adults at L1–L2);
  - `references/tutoring.md` (§4–§7: prompts, exit ticket, exam);
  - `references/learning-science.md` (§7, rules for using AI);
  - `references/examples.md` (Part B bridge card, for calibration).

  I didn't read the eval graders or other runs' outputs.
- Delivery layering:
  - the chat reply has the "In breve" block (79 words counted with a script), placement, self-check, level map, next-bridge essentials, a one-line pointer for later bridges and AI, and the first step;
  - the full plan is in a file;
  - helper scripts produced the calendar and Anki deck, both in Italian.
- Profile-derived choices, visible in the reply:
  - blues player → the first tune is a jazz blues in F, and the pentatonic is kept with a "land on the 3rd" rule;
  - barre chords → shells taught as "dismantled barre chords", an analogy whose limits I state;
  - reads tab but not notation → the bridge is all in tab, with a catch-up line on notation reading from week 5 because it becomes a prerequisite at L2→L3;
  - thinks in frets → a daily note-name drill as a hidden prerequisite;
  - 5 h/week → 4 sessions of 60' plus micro-reviews.
- Jagged profile: I stated Knowing L1 / Doing L1 in jazz, with general guitar technique near L2.
- Target L3; next bridge L1→L2, which is developed in full.

## Tools used
- **Read / Bash** for the skill files and scripts.
- **WebSearch** (18 queries) to verify resources.
- **WebFetch** was tried twice (fundamental-changes.com, halleonard.com). Both failed with DNS errors because of the session's network policy, so I stopped using it.
- **scripts/review_schedule.py**, run with `--plan plan.json --lang it --intervals 1,3,7,14,30 --review-minutes 2 --time 19:00 --skip <Italian holidays>`. It produced 32 sessions and 160 reviews on 67 days (`armonia-jazz-calendario.md` / `.ics`; 99 VEVENTs). Session dates were chosen by hand to avoid 24, 25, 26 and 31 Dec and 1 and 6 Jan. Reviews take 2–10 min a day, which fits the 5 h/week budget.
- **scripts/make_anki_deck.py** turned 44 Italian cards into `armonia-jazz-anki.txt` (deck "Armonia jazz chitarra::L1-L2", level tags).
- **scripts/check_links.py** on the roadmap: all 7 URLs came back **PROXY**, meaning the sandbox blocked them. This says nothing about the links themselves. Six of the seven URLs came back as existing pages in search results (JustinGuitar ja-027, ja-521 and modules/jazz-chord-tricks; the three jazzguitar.be posts). irealpro.com is the app's canonical official site; I didn't confirm it by search.
- **A custom verification script** (scratchpad `verify_voicings.py`, run with `python3 -I`) computed the pitch classes of all 48 fingerings in the reply, roadmap and flashcards. It checked that each contains the root (lowest note), 3rd and 7th and no foreign notes, and it also checked the Autumn Leaves guide-tone lines and the two arpeggio tabs. **0 errors.**

## What I verified, and how (WebSearch, 9 Dec 2026)
| Item | Result |
|---|---|
| Phil Capone, *Esplora la chitarra jazz* (Volontè & Co, ISBN 9788863888225), the **spine** | It exists. It is the Italian edition of *Exploring Jazz Guitar*, edited by M. Chiaretti, with audio download. It covers harmony from simple changes to II-V-I, turnarounds and secondary dominants. The English edition has 192 pages and an audio-online version from 2021. **Not verified:** the full table of contents and whether the Italian edition has TAB. A catalogue listing mentions "pentagramma, tablature", but possibly for the CD edition. Flagged "da verificare" in both reply and file. |
| JustinGuitar jazz lessons | Verified: the II V I lesson (JA-027), Autumn Leaves [Chords] (JA-521) and [Harmonic Analysis], the "Jazz Chord Tricks" module, and a reference to the "10 Essential Jazz Chords" lesson. |
| jazzguitar.be lessons | Verified: "Shell Jazz Guitar Chords (For Beginners)", "Jazz Blues Chord Progressions", "Autumn Leaves – Easy Jazz Guitar Chords", and the existence of the forum. |
| iReal Pro | One-time purchase, no subscription. US App Store price $21.99, UK £19.99. The community forum offers a library of jazz standards. The euro and Android prices were not found and are marked "da verificare". |
| Randy Vincent, *Three-Note Voicings and Beyond* | Sher Music, 2011, about 200 pp., notation plus guitar grids, ISBN 9781883217662; endorsements from Hall, Monder and Lage. |
| Mark Levine, *The Jazz Theory Book* | Sher Music, 1995, about 520 pp. An Italian edition is listed in a catalogue (Curci, ISBN 9788863950083) but not independently confirmed, so it is marked "da verificare". |
| Jody Fisher, *Beginning Jazz Guitar* (Alfred) | 96 pp.; editions with notation and TAB, but edition 00-40641 is notation only. I put this warning in the file. |
| musictheory.net | A fretboard note identification quiz exists (confirmed indirectly via a forum post). The exact names of the chord ear-training exercises were not confirmed, so I recommend "a trainer with the 4 seventh qualities (e.g. teoria.com / musicca.com), da verificare". |
| Siena Jazz | 56th edition of the summer workshops, 21 Jul – 7 Aug 2026. The 2027 dates are marked "da verificare". |
| Jens Larsen | The channel and the paid courses exist. No specific shell-voicing video was found, so I cite only the channel, for the later bridge. |
| Gemini Notebook (formerly NotebookLM) | Taken from the skill's catalogue, which was checked in December 2026; I didn't search it again. |

**Cited from memory and labelled as such:**
- *The Real Book* (Hal Leonard);
- Ted Greene, *Chord Chemistry* (1971);
- Kenny Burrell, *Midnight Blue* (1963);
- Cannonball Adderley, *Somethin' Else* (1958, with "Autumn Leaves");
- Count Basie / Freddie Green (*The Atomic Mr. Basie*);
- r/jazzguitar.

## Open uncertainties
- **The spine is not fully verified.** I could not see the Italian edition's index or confirm its TAB. The plan is organised by topic, and I give the TAB kit in the file so it works even if the book's chapter order differs. Jody Fisher's book (with TAB) is the English alternative.
- **Level assumption.** L1 is inferred from a self-report, and he might already know seventh-chord construction from blues. The self-check routes every outcome: L1 → this bridge; partial L2 → the same bridge, compressed; full L2 → L2→L3 (compact in the file, with an offer to expand); L3+ → the plan changes.
- **Mapping to Italian conservatory levels** (L3 ≈ Triennio admission, L4 ≈ end of Triennio/Biennio) is approximate and labelled that way.
- **Time estimates** (L1→L2 ≈ 40 h; L2→L3 ≈ 150–250 h) are rough orders of magnitude and are presented that way.
- **Chat length** is about 2,050 tokens with letters or digits (tab strings and chord symbols inflate the count). That is inside the ROADMAP budget (1,500–2,200) but above the PLACE+first-plan budget (1,200–1,800). The request was both ("what's my level" plus a full plan with books, videos and exercises), so I took the ROADMAP budget and moved everything else to the file.
- **iReal Pro standards library:** downloaded from the user forum, chord charts only. I said so, without implying they are licensed lead sheets.

## Output files
- `response.md`: the chat reply, in Italian.
- `roadmap-armonia-jazz-chitarra.md`: the full roadmap. It contains the profile and self-check with answers; the level map; the full L1→L2 bridge card with TAB kit, a 32-session plan with dates, and an AI-free exit test with answer key; compact later bridges; the AI stack with Italian prompts; the first step; a progress log; and a verification log.
- `armonia-jazz-calendario.ics` / `.md`: the sessions and spaced reviews, in Italian.
- `armonia-jazz-flashcards.md` → `armonia-jazz-anki.txt`: 44 cards for Anki, in Italian.
