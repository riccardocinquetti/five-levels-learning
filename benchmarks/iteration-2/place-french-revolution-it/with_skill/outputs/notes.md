# Notes: place-french-revolution-it (with skill)

## How the skill was applied
- Read `SKILL.md`, then the files it assigns to PLACE + ROADMAP: `references/levels.md` (level cards and the "Placement" section), `references/bridges.md` (B1, B2, Bridge card template), `references/resources.md` (§1 protocol, catalogue, Italian section), `assets/roadmap_template.md`, `references/domains.md` (humanities family: interpretive threshold concepts, source analysis, essay practice), `references/tutoring.md` §6 (prompts) and `references/learning-science.md` §7 (AI rules). I skimmed `references/examples.md` to calibrate depth.
- Mode: PLACE + ROADMAP. This is a single-turn run, so I did not ask questions. I stated an assumed level (L1 with faded L2 traces, from "ricordo la Bastiglia, Robespierre e il Terrore, ma niente di più") and an assumed time budget (about 4 h/week). I added an 8-item self-check, one or two items per level, with a scoring rule that sends each result to a bridge the plan develops: L1 → section 3 of the reply and section 2 of the file; L2 → the L2→L3 bridge, developed in section 4 and in full in file section 3; L3 → "the plan changes" plus the L3→L4 preview in file section 4.
- Target: I read "davvero bravo" as L3, with L4 as an optional horizon, and said so in the reply.
- Personalisation, from a thin profile (Italian, studied the topic at liceo):
  - Resources in Italian come first at L1–L3: Vovelle, Barbero, Furet & Richet, Cuoco, Treccani.
  - The L1→L2 bridge is framed as a 15-hour reactivation sprint, because the learner already did the liceo syllabus.
  - Today's task starts from his three memories (Bastille, Robespierre, Terror), and threshold concept 2 targets the school misconception "Terror = Robespierre".
  - The L3 project is Naples 1799 with Vincenzo Cuoco's *Saggio storico*, and the Anki deck links the Revolution to the Italian tricolore (Reggio Emilia, 1797).
- Layered delivery: the chat reply has the "In breve" block, the self-check, the level map, the next bridge's essentials, a short version of the following bridge, AI rules, today's task, and the files. The full plan, answer keys, rubrics, later bridges and prompts are in the roadmap file. Chat length is about 1,720 words, counting only tokens with letters or digits: inside the 1,200–1,800 budget for PLACE plus a first plan.
- Exit tests are AI-free and checkable: an answer key for the chronology, a causal-chain checklist, a true/false key, card answers, an essay rubric written in advance (10/12 to pass), and historian-thesis matching with a key.

## Tools used
- `Read` / `Grep` on the skill files. I did not open the eval graders or the without_skill outputs.
- `WebSearch`: 17 searches. `WebFetch` failed on the two hosts I tried (univr.it and libreriauniversitaria.it are not allowed by the sandbox network policy), so I relied on search-result snippets.
- `scripts/make_anki_deck.py` turned `rivoluzione-francese-carte.md` into `rivoluzione-francese-anki.txt` (31 cards, deck "Rivoluzione francese::L1-L2", level tags).
- `scripts/review_schedule.py --lang it --review-minutes 5 --time 19:00` built `rivoluzione-francese-ripassi.md` and `.ics` from a 9-session plan (10 Dec 2026 to 2 Jan 2027, Christmas week left for short reviews only). The dates match the table in the roadmap and the summary in the reply.
- `scripts/check_links.py` on the roadmap: all 9 URLs returned PROXY (the sandbox blocks outbound HTTP), so it says nothing about the links themselves. Every URL used was either seen in search results (revolution.chnm.org, oyc.yale.edu/history/hist-202, the it.wikisource Cuoco page) or is a catalogue/canonical site (treccani.it, raiplay.it, notebooklm.google.com, apps.ankiweb.net, h-france.net, reddit.com/r/AskHistorians).

## What was verified, and how (web search, 9 Dec 2026)
| Item | Verified facts | Source of the check |
|---|---|---|
| Vovelle, *La rivoluzione francese 1789-1799* | Guerini Scientifica 2016, ISBN 9788881073986, €19.95; earlier Guerini eds 1993/2003 | bookseller listings (Maremagnum, Libreria Universitaria), a Udine teaching file |
| Doyle, *The French Revolution: A Very Short Introduction* | OUP 2nd ed. Nov/Dec 2019, 176 pp, ISBN 9780198840077, chapter titles | OUP Australia, Schweitzer, The Nile |
| Barbero, *La bancarotta dello Stato: le cause della rivoluzione francese* | video exists; part of a 2019 Intesa Sanpaolo series of three Barbero economic-history lessons in Turin | video-index page; Intesa Sanpaolo project page (Nov 2019). The exact YouTube URL was not confirmed, so the reply says "cerca il titolo su YouTube" |
| Open Yale HIST 202 | John Merriman, Fall 2008; lecture 6 "Maximilien Robespierre and the French Revolution" | oyc.yale.edu, videolectures.net |
| *Liberty, Equality, Fraternity* | revolution.chnm.org; Lynn Hunt and Jack Censer; RRCHNM (GMU) + ASHP; 12 essays, 600+ sources, timeline, glossary | rrchnm.org, ashp.cuny.edu, AHA page |
| Popkin, *A New World Begins* | Basic Books 2019, 640 pp, paperback 2021 | Hachette, Project MUSE review, TAMU catalogue |
| Furet & Richet, *La Rivoluzione francese* | Laterza, latest edition 2020 | bookseller page (sololibri / illibraio) |
| Lefebvre, *La rivoluzione francese* | Einaudi 1958 | AbeBooks, rare-book listing |
| Mike Duncan, *Revolutions* S3 | French Revolution, July 2014 to Aug 2015, 55 episodes; 3.1 "The Three Estates" | TV Tropes / TheTVDB / Wikipedia |
| Cuoco, *Saggio storico* | full text on it.wikisource (Laterza 1913 ed., Nicolini) | Wikisource search result |
| Furet & Ozouf, *Dizionario critico della Rivoluzione francese* | Bompiani, 2 vols, ed. Massimo Boffa | cited in a Trieste thesis |
| Burstin, *Rivoluzionari. Antropologia politica della Rivoluzione francese* | 2016 | Verona bibliography, Florence review |
| Tackett, *The Coming of the Terror* | Belknap/Harvard 2015 | Cambridge review |
| Baker, *Jean-Paul Marat: Prophet of Terror* | University of Chicago Press 2025, 952 pp | worldhistory.org review |
| Sonenscher, *The French Revolution: Events and Ideas* | Cambridge UP, June 2026 (publisher blurb only) | cambridge.org |
| Biard & Linton, *Terror: The French Revolution and Its Demons* | exists, reviewed 2023 and 2025 | Cambridge / Annual of French Studies reviews |
| *Passato e presente*, "Robespierre, l'incorruttibile" | episode exists | TheTVDB |

Written from my own knowledge without a search, judged canonical or high-confidence: the dates and facts of the Revolution (cross-checked against my own knowledge only), Sieyès, the Declaration, Robespierre's speech of 5 Feb 1794, Olympe de Gouges, Burke, the historiographical positions (Aulard, Mathiez, Lefebvre's "four revolutions", Soboul, Cobban, Furet, Hunt, Baker), Jean-Clément Martin *La Terreur. Vérités et légendes* (2017), Annie Jourdan's civil-war framing (2018; the French edition date appeared in the search), AHRF and the Société des études robespierristes, H-France, AskHistorians, Anki/FSRS, Gemini Notebook (rename per the skill's catalogue, July 2026).

## Open uncertainties
- The learner's real level, time budget and English reading level are all assumed. The self-check and the "if you have 2 h/week, double the weeks" rule cover this.
- Flagged "da verificare" in the file: RaiPlay availability of the *Passato e presente* Robespierre episode; the current Italian Laterza edition of Furet's *Critica della Rivoluzione francese* (the title is from memory, high confidence); the Italian publisher of Burstin's *Rivoluzionari* (the ISBN prefix suggests Laterza, not confirmed, so the publisher is left out).
- Biard & Linton's year (2021, Polity) comes from memory; the searches confirmed only that the book exists and was reviewed.
- Prices, stock and editions of the Italian books can change. The reply tells the learner to recheck them before buying.
- Frontier items stop at December 2026 (searches plus knowledge). The L5 section says to look for newer work after that date.
- The Vovelle page count is not confirmed for the Guerini edition (240 pp on Goodreads, 186 pp for the French original), so the reply gives an approximate reading time ("circa 8 ore") and no page count.
