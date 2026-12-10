# Notes: place-french-revolution-it (with skill)

## What I did
- Read `SKILL.md`, then, following its per-mode table for PLACE + ROADMAP: `references/levels.md` (cards + Placement), `references/bridges.md`, `references/resources.md` (protocol, catalogue, Italian section), `references/domains.md` (humanities family, knowing vs doing), `assets/roadmap_template.md`, `references/tutoring.md` (§6 prompts), `references/learning-science.md` §7 (AI rules), and `references/examples.md` for calibration. I did not open the skill's `evals/` folder or `eval_metadata.json`, to avoid tuning to the grader.
- Mode: PLACE + ROADMAP. This is a one-shot run, so per the "When you can't ask" rule I gave an 8-item self-check (1 L1, 3 L2, 2 L3, 2 L4). Its scoring rule covers every result, including mixed ones. I stated the assumed level and built the plan from it.
- **Assumed level: L1, with faded traces of L2.** The user remembers three iconic episodes "and nothing more", so they have no causal mechanism. levels.md: school knowledge decays by one level.
- **Target: L3.** "Davvero bravo" from an adult who is curious rather than doing research. L4 is offered as optional.
- **Time: about 4 h/week (assumed).** The reply says so.
- The next bridge (L1→L2) is developed in full in the file, and its essentials are in chat. The L2→L3 bridge is also developed in full in the file (§3), because a self-check result of L2 points there and it is the bridge that matters for "davvero bravo". L3→L4 and L4→L5 are compact previews. An L3 result says plainly that the plan changes.
- Choices that come visibly from the profile:
  - The liceo background makes L1→L2 a "reactivation" with pretests, and shorter.
  - The Terror and Robespierre memory becomes the guiding question of the L2→L3 project.
  - Being Italian gives an Italian-language spine and an alternative project on Napoli 1799 / Cuoco, plus the Reggio Emilia tricolour hook.
- Pedagogical design: the B1 spine is Vovelle (classical/social school) and the B2 spine is Furet & Richet (proto-revisionist). The contrast between them teaches the B2 threshold concept, "interpretations in conflict".

## Files produced (all in this folder)
- `response.md`: the chat reply. About 1,700 words, in Italian, with the "In breve" block at about 80 words.
- `rivoluzione-francese-roadmap.md`: the full plan, about 7,000 words. It contains the profile, the self-check, the level map, both bridges in full, previews of later bridges, the AI kit with 5 copy-paste prompts, the first step, and Appendices A (self-check key), B (exit test L1→L2 with keys) and C (rubrics).
- `flashcards-rivoluzione-francese.md`: 38 cards (L1–L2) in Italian.
- `rivoluzione-francese-anki.txt`: generated with `scripts/make_anki_deck.py` (`--deck "Rivoluzione francese::L1-L2" --topic rivoluzione-francese`). It reported 38 cards.
- `piano-ripasso-L1-L2.md` / `.ics`: generated with `scripts/review_schedule.py --lang it --time 18:30 --review-minutes 5`. The plan has 9 sessions (10 Dec 2026 → 7 Jan 2027), skipping 24–26 Dec, 31 Dec, 1 Jan and 6 Jan. Output: 9 study sessions and 45 reviews on 28 days.
  - I then appended the exit-test event (Sat 9 Jan 2027, 10:30) by hand to the .ics and .md. My first append broke the line endings (text-mode read). I normalised the file to CRLF and folded the new lines with the script's own `fold()`; the final check found 0 lines over 75 octets and 38 VEVENTs.
- Time estimates were aligned with the calendar: about 15 h for B1 (11 h of sessions plus about 4 h of reviews).

## Verification log (WebSearch, 16 queries, 9 Dec 2026; WebFetch to coursera.org was blocked by the sandbox)
| Item | How verified | Result |
|---|---|---|
| Vovelle, *La rivoluzione francese 1789-1799*, Guerini Scientifica 2016 | 2 searches (bookseller listings; univ. bibliography) | Exists: ISBN 9788881073986, €19.95, 1st Italian ed. 1993. Page count not confirmed. "First ~45 pages = compact narrative" comes from a review excerpt that may refer to another edition, so the file hedges it ("secondo una recensione"). |
| Barbero, "La bancarotta dello Stato: le cause della Rivoluzione francese" | 2 searches | Lecture of 21 Nov 2019, Intesa Sanpaolo skyscraper, Turin, about 1 h 12'. On YouTube (via an index page) and as episode 76 of the unofficial "Il podcast di Alessandro Barbero". I gave a search query, not a YouTube URL. |
| Coursera "The French Revolution", Peter McPhee, Univ. of Melbourne | 1 search | Exists at coursera.org/learn/french-revolution, beginner level, since 2014. Weekly chapters of McPhee's textbook, interviews with Marisa Linton and Charles Walton, a 1,000-word peer-reviewed essay (per reviews). Free audit and Italian subtitles not verified, so marked "da verificare". |
| Liberty, Equality, Fraternity (Hunt & Censer, RRCHNM) | 1 search | revolution.chnm.org, 600+ primary sources, timeline, glossary. |
| Mike Duncan, *Revolutions* S3 | 1 search | 55 episodes plus 5 supplementals, July 2014 – Aug 2015. |
| Furet & Richet, *La Rivoluzione francese*, Laterza | 1 search | Laterza edition, latest 2020 (orig. 1965–66). |
| Furet, *Critica della Rivoluzione francese*, Laterza 1980; Furet & Ozouf, *Dizionario critico*, Bompiani, ed. Boffa | 1 search | Both exist (Bompiani reprint dates vary; original 1988). The entry names ("Terrore", "Giacobinismo", "Vandea", "Sovranità") are from memory of the French original and are hedged in the file. |
| Jonathan Israel, *La Rivoluzione francese*, Einaudi 2016 | found in a search | Exists (952 pp., €42). |
| Passato e presente, "Robespierre, l'incorruttibile" | 1 search | The episode exists (TheTVDB). Current availability on RaiPlay is not verified and is labelled that way. |
| Cuoco, *Saggio storico…* | 1 search | Full text on it.wikisource.org (Laterza 1913, ed. Nicolini). |
| Greer's Terror statistics | 1 search | About 16,594/16,600 official death sentences; nobles about 8.25%, clergy about 6.5%, peasants 28%, working class 31.25% (secondary sources quoting Greer's Table VI). |
| Frontier 2025–26 (Hesse *The People's Justice*, Princeton, Jul 2026; Popkin *The First Emancipation*, Princeton, Apr 2026; Sonenscher *Events and Ideas*, CUP, pb 2026; Hardman *The French Revolution*, Yale, pb 2026) | 1 search | Existence and dates from publisher and retailer listings. I have not read reviews in depth; one-line characterisations come from listing snippets. |
| Tackett, *The Coming of the Terror* (Harvard 2015) | found in a search | Exists; no Italian translation found. |
| McPhee or Popkin in Italian | 2 searches | No Italian translation of McPhee's or Popkin's general histories found. McPhee's *Robespierre* is in Italian (Il Saggiatore 2015), but I did not use it. Burstin search: no Italian Laterza book found, so not used. |

**Cited from memory and labelled in the file:**
- *Oxford Handbook of the French Revolution* (ed. Andress, OUP 2015)
- Linton, *Choosing Terror* (OUP 2013)
- Colin Jones, *The Fall of Robespierre* (2021)
- Cobban 1955
- AHRF on OpenEdition, *French Historical Studies*, H-France, Stanford/BnF French Revolution Digital Archive (all four labelled "da verificare")
- r/AskHistorians
- Treccani

**Historical facts from memory (standard textbook chronology, high confidence):**
- the dates in the checklists, flashcards and keys
- 7 prisoners in the Bastille
- the apocryphal "brioche" line in Rousseau's *Confessions*
- the first guillotine execution on 25 Apr 1792
- Fleurus, 26 Jun 1794
- the tricolour at Reggio Emilia, 7 Jan 1797
- the abolition of slavery on 4 Feb 1794

I phrased the "terreur à l'ordre du jour" item cautiously ("chiedono"), because historians dispute whether the Convention formally decreed it.

**Link check:** I ran `scripts/check_links.py` on the roadmap. All 5 URLs came back PROXY (the sandbox blocks outbound HTTP), so the result says nothing about the links themselves. Three of them (Wikisource, revolution.chnm.org, coursera.org/learn/french-revolution) appeared verbatim in search results; Treccani and Reddit are canonical.

## Open uncertainties
- The level is assumed (L1) from a short self-description. The self-check exists to correct it.
- The weekly hours (4) and the user's English level are unknown. The plan stays Italian-first, with English options flagged as optional.
- Vovelle's exact length and structure in the Guerini edition are unconfirmed.
- Coursera's audit terms and subtitles are unconfirmed. RaiPlay availability of the Rai episode is unconfirmed.
- The B1 week with Christmas: the calendar keeps 22 Dec and 29 Dec sessions and skips 24–26 Dec, 31 Dec, 1 Jan and 6 Jan. The heaviest week is about 5 h including reviews, slightly above the assumed 4 h. The roadmap says so.
- The frontier list reflects one search on 9 Dec 2026. The reply notes the knowledge cutoff and gives a way to update it (H-France reviews).
