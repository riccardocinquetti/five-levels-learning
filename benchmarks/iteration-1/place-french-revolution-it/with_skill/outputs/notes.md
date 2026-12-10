# Notes — place-french-revolution-it (with_skill)

## How the skill was applied
- Read SKILL.md, then references/levels.md, bridges.md, domains.md, resources.md, learning-science.md, tutoring.md, examples.md and assets/roadmap_template.md. Did not open the evals/ folder (graders) to avoid contaminating the run.
- Mode chosen: **PLACE → ROADMAP**. The user said enough to infer the level, and this is a single turn, so I did not ask questions. I stated the level with its evidence and the assumptions (3-4 h/week, Italian with some English, studying for passion) in a few lines, and moved on.
- Placement: **L1**. The user has iconic snapshots (Bastille, Robespierre, Terror) but no causal chain. School knowledge has decayed to recall, so relearning should be faster (levels.md §4, "self-reports").
  - I added a 5-question self-check, one question per level, with the answer key at the end of the message. The user can confirm or overturn my placement without a second turn.
- Target: **L3**, my reading of "davvero bravo" for an adult studying for passion. L4 is offered as optional, for specialising.
- Domain family: humanities/history (domains.md). Threshold concepts were chosen accordingly:
  - for L1→L2: sovereignty shift on 17 June 1789; war and fear as accelerators; several interlocking revolutions;
  - for L2→L3: sources as evidence; historiography; contingency.
- Roadmap structure followed assets/roadmap_template.md:
  - profile;
  - topic-specific level map with "SEI QUI" / "OBIETTIVO" markers;
  - a full L1→L2 bridge card (shift, threshold concepts, checklist, methods with the reason they work, resources, project, weekly plan, exit test, traps, time);
  - compact L2→L3 and L3→L4 bridges;
  - AI stack with Italian copy-paste prompts;
  - a first step of 25 minutes or less.
- Personalised for an Italian learner: the tricolore (Reggio Emilia, 1797), the sister republics and the triennio 1796-99, Vincenzo Cuoco, and Italian resources where they exist.
- Text markers ("SEI QUI", "Prerequisito nascosto") replace the template's emoji markers.

## Tools used
- Bash: read the skill files and ran `scripts/make_anki_deck.py` to build the extra file `rivoluzione_francese_L1-L2_anki.txt`. It has 28 Italian cards, tagged level::L2 and by theme; the script reported "Wrote 28 cards".
- WebSearch: about 24 queries before the shared per-turn search budget (200, shared with other agents) ran out. After that, further searches returned an error.
- WebFetch: one attempt, on revolution.chnm.org. It failed with ENOTFOUND (blocked by the sandbox network policy). `check_links.py` was not run, because there is no network access. The response also contains no full http URLs; sites are named by domain only.

## Verified by web search (9 Dec 2026)
- **Doyle, *The French Revolution: A Very Short Introduction*:** 2nd edition, OUP 2019, ISBN 9780198840077. Doyle is emeritus professor at Bristol. The new edition adds recent historiography and more on Burke vs Paine.
- **Barbero, "La bancarotta dello Stato: le cause della Rivoluzione francese":** Turin, Grattacielo Intesa Sanpaolo, 21 Nov 2019, about 1 h 12 min. Also episode 76 of the unofficial podcast "Il podcast di Alessandro Barbero".
- **Coursera "The French Revolution":** Peter McPhee, University of Melbourne. Beginner level, weekly chapters of McPhee's textbook, interviews with Marisa Linton and Charles Walton, a peer-reviewed assignment.
- **Revolutions podcast, Season 3** (Mike Duncan): July 2014 to Aug 2015, 55 episodes plus supplementals.
- **Open Yale HIST 202** (Merriman, Fall 2008): Lecture 6 is "Maximilien Robespierre and the French Revolution"; sessions are 50 minutes.
- **Passato e Presente, episode "Robespierre, l'incorruttibile":** the episode exists (TheTVDB). Its current availability on RaiPlay is **not** confirmed, and the response says so.
- **Liberty, Equality, Fraternity** (Hunt & Censer, RRCHNM, revolution.chnm.org): the site exists according to several listings. Whether it is live today is **not** confirmed, and the response says so.
- Italian books, confirmed through bookseller or catalogue listings:
  - Alan Forrest, *La Rivoluzione francese*, Il Mulino 1999, 191 pp. It may be out of print, and the response flags this.
  - Furet & Richet, *La Rivoluzione francese*, Laterza, 2020 edition.
  - De Francesco, *Tutti i volti di Marianna*, Donzelli. The year is 2018 or 2019 depending on the source, and the response says so.
  - Burstin, *Rivoluzionari*, Laterza 2016.
  - Jonathan Israel, *La rivoluzione francese*, Einaudi 2016, 952 pp.
- **Tackett, *The Coming of the Terror in the French Revolution*:** Harvard UP 2015. No Italian translation found.
- **Numbers on the Terror:** about 300,000 arrests and about 17,000 official executions; Greer counts 16,594 death sentences. About 10,000 more died in prison or without trial, and totals are estimated at 30-50k. Sources: Britannica, Wikipedia, and The Conversation's report of Greer. The Conversation's title supports "most victims were commoners".
- **In Our Time, "The French Revolution's reign of terror":** BBC Radio 4, 26 May 2005. Mentioned in my research but left out of the final response for brevity.
- **Marisa Linton, "Robespierre and the Politicians' Terror":** Oxford podcasts. It supports the "Terrore dei politici" label used in the response.

## Not verified (search budget exhausted): stated from knowledge and labelled in the response
- *The Oxford Handbook of the French Revolution*, ed. David Andress (OUP 2015). Labelled "da verificare quando ci arrivi".
- The journals AHRF and *La Révolution française* on OpenEdition; r/AskHistorians; Treccani's "Rivoluzione francese" entry. All are canonical and named without deep URLs.
- Historical facts given from established knowledge, with no search on each:
  - the 1789-1799 chronology;
  - the 7 prisoners in the Bastille;
  - the Rousseau origin of "brioche";
  - the Committee of Public Safety's 12 members;
  - abolition of slavery on 4 Feb 1794 and its restoration in 1802;
  - the Cispadane tricolore on 7 Jan 1797;
  - the Declaration's 17 articles;
  - the origin of left/right in 1789;
  - the full-abolition-without-compensation of seigneurial dues in 1793;
  - Robespierre's 5 Feb 1794 quotation.

  These are standard textbook facts, and I am highly confident of them.
- Greer's "about 85% Third Estate" figure comes from memory. It agrees with the gist of The Conversation's headline, and the response attributes it to Greer 1935.

## Open uncertainties
- The user's English level is unknown. The spine is in English (Doyle VSI), with an Italian alternative (Forrest) whose availability is unconfirmed.
  - No current, verified, short Italian introduction was found. Mannucci (Carocci 2002) exists, but it is old and was left out.
- The weekly hours (3-4) are an assumption. Week-by-week time estimates are rough.
- The episode-level map for the Revolutions podcast was not checked, so the response says only to follow "the episodes that match the week".
- The deck's cards are a starter set. The response tells the learner to add their own error cards, since self-generated cards work better.
