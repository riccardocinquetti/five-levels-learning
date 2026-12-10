# Notes: roadmap-jazz-guitar-skill (with_skill)

## How I followed the skill
- I read SKILL.md, then all the references it points to for ROADMAP mode: levels.md, bridges.md (the B1 card plus the generic material), domains.md (creative arts, motor skills, knowing vs doing, mapping to existing level systems), resources.md, tutoring.md (§6 prompts, progress log), learning-science.md, examples.md (to calibrate), and assets/roadmap_template.md. I did not open the eval graders.
- **Mode:** PLACE, inferred, followed by ROADMAP. This was a single turn, so I could not ask the placement questions. Instead I inferred the level, stated the assumption, and added a 4-question self-check (the "test lampo") with its answers and a skip rule.
- **Placement (jagged profile):** guitar in general, doing = L2. Jazz harmony, knowing = L1. Jazz harmony, doing = L1→L2. The overall target is L3, meaning "understand and play jazz harmony" = analyse a standard and play it in a jam. I wrote the next bridge, L1→L2, in full. L2→L3, L3→L4 and L4→L5 are compact previews.
- **Bridge card sections:** all the mandatory ones are there: shift, 3 threshold concepts, a checklist with hidden prerequisites marked "PREREQUISITO" (I used a text marker instead of the ⚠ emoji), methods with a reason for each, resources (spine plus supporting), practice and project, a 10-week plan built on the learning loop, an exit test, traps, and a time estimate. I also added an example/non-example classification table, an analogy with its limit, a blues counter-example (F7 as "home"), and a list of misconceptions.
- **Domain adaptation:** this is a creative-arts and motor-skill domain, so I kept both axes (knowing and doing). The bridge targets the lagging axis but stays on the fretboard. I included a listening list, recording yourself, a monthly teacher lesson, and an approximate mapping to Italian conservatory levels.
- **Concrete exercises:** I gave TAB for shell voicings, two ii-V-I fingerings, the jazz blues in F, and the first section of Autumn Leaves. I checked every voicing with a small Python script that computes note names from string and fret in standard tuning. All of them contain the intended notes: R-3-7 or R-7-3 shells, guide tones moving by a semitone or less.
- **Scripts used:**
  - `make_anki_deck.py` → `anki_armonia_jazz_L1-L2.txt` (53 cards, tagged level::L1/L2), with `flashcard_armonia_jazz_L1-L2.md` as the source.
  - `review_schedule.py` → `calendario_armonia_jazz.ics` + `calendario_ripassi_armonia_jazz.md` (12 study events from Mon 2026-12-14 to Fri 2027-02-19, and 60 reviews on 49 days).
  - `check_links.py` on the roadmap: all 5 URLs returned PROXY (the sandbox network policy blocks them). That says nothing about the links themselves; all 5 URLs came from web-search results.

## Tools used
- Bash (reading the skill files, running the scripts, checking the voicings), Write and Edit for the outputs.
- WebSearch: about 25 queries, until the session-wide search budget ran out ("limit 200 per turn, shared by every agent"). After that I made no more searches.
- WebFetch: tried twice (jazzguitar.be, fundamental-changes.com). Both hosts were blocked by the network allowlist, so I stopped fetching.

## What I verified (via web search, 2026-12-09) and how
- **Jody Fisher, *The Complete Jazz Guitar Method: Beginning Jazz Guitar*** (Alfred). Verified from Alfred product pages: a 96-page Standard Notation & TAB edition (00-14114, $10.99), a TAB + CD edition (00-14120, $21.99), and a notation-only edition with online audio (00-40641), described as for beginners who know basic chords and scale fingerings. Not verified: the table of contents. The plan says so.
- **Phil Capone, *Esplora la chitarra jazz*** (Volontè & Co, 2021, ISBN 9788863888225, about €30, audio download, 8 chapters with 2 pieces each, for beginners; covers simple progressions through ii-V-I and turnarounds). Not verified: whether it has TAB. Flagged in the plan.
- **Mark Levine, *The Jazz Theory Book***: Sher Music 1995 (ISBN 1883217040); Italian edition by Curci, 2009 (ISBN 9788863950083). The Italian edition's current availability is unclear (one Italian retailer shows it unavailable). Flagged.
- **Jens Larsen:** Danish-born, Netherlands-based, teaches at the Royal Conservatory in The Hague; YouTube channel with more than 500k subscribers; lessons on jazz chords and ii-V-I; paid courses on jenslarsen.thinkific.com. The exact @handle is unverified, so I gave YouTube search queries instead of a channel URL.
- **jazzguitar.be lesson URLs** ("Shell Jazz Guitar Chords (For Beginners)", "17 Easy Jazz Guitar Chords"): both appear in search results. I could not fetch the pages.
- **iReal Pro:** one-time purchase of about $21.99 on the US App Store, no subscription, price varies by country; 50 styles including swing, bossa and blues; free library of user charts. From memory and not verified this session: that it is also on Android. I named no platform in the plan.
- **Jamey Aebersold Vol. 3, *The ii/V7/I Progression***: ii/V7/I in all major keys and F blues; a guitar edition by Corey Christiansen exists.
- **JustinGuitar** community URL and the "Jazz Chord Tricks" module exist. I used only the community link.
- ***The Real Book Vol. 1, Sixth Edition*** (Hal Leonard), C edition, about 400 songs; a play-along version with online audio exists.
- **Randy Vincent, *Jazz Guitar Voicings Vol. 1: The Drop 2 Book*** (Sher Music; diagrams and notation; audio download).
- **Bret Willmott, *Metodo completo di armonia, teoria e voicing per chitarra jazz*** (Italian edition edited by M. Chiaretti, ISBN 9788863888713).
- **Garrison Fewell, *Improvvisazione jazz per chitarra. Un approccio armonico*** (Volontè, Italian edition 2024).
- **Mick Goodrick, *The Advancing Guitarist*** (Hal Leonard, 1987, ISBN 0881885894).
- **William Leavitt, *A Modern Method for Guitar Vol. 1*** (Berklee Press; standard notation only, no TAB).
- **Siena Jazz:** the 56th International Summer Workshop ran July 21 to August 7, 2026. The plan tells the user to check the 2027 dates on sienajazz.it.
- **The chord-scale vs Barry Harris debate:** Keith Salley's critique of chord-scale theory in the *Journal of Music Theory Pedagogy*; the rest comes from forum and obituary sources. I presented it as a live debate and noted that many see the two as complementary.
- **musictheory.net, Anki/FSRS and Gemini Notebook (ex NotebookLM)** come from the skill's own catalogue, which was checked in December 2026.

## Not verified (labelled in the plan, or canonical items from memory)
- **Listening list:** Kenny Burrell *Midnight Blue* (1963), Count Basie *The Atomic Mr. Basie* (1958), Wes Montgomery *Smokin' at the Half Note* (1965), Cannonball Adderley *Somethin' Else* (1958), Jim Hall & Bill Evans *Undercurrent* (1962), Joe Pass *Virtuoso* (1973). These are canonical recordings; the plan labels them as not checked for editions or links.
- **Tune facts:** the Autumn Leaves changes (G-minor version) and the use of "Tune Up" and "Blue Bossa" as ii-V analysis targets are standard jazz knowledge, not searched.
- **Mapping to Italian levels:** "L3 ≈ conservatory triennio admission, L4 ≈ diploma accademico" is my own approximation and is labelled as such.

## Open uncertainties
- **The placement is inferred, not tested.** The user may already know 7th-chord theory, for example from YouTube. The test lampo and its skip-to-week-4 rule cover that case.
- **The spine's TAB edition and audio:** buyers in Italy may find only the CD or notation-only versions. The plan warns against the notation-only edition.
- **Possibly too long for a chat reply** (about 5,000 words). The user asked for "tutto quello che serve", so I kept the complete plan in the reply and also handed it over as a file.
- **Web search budget:** it ran out before I could check the tables of contents (Fisher, Capone), the TAB in Fundamental Changes' *First 100 Jazz Chords for Guitar* (considered but left out for that reason), and the Hal Leonard *Jazz Guitar* method by Schroedl (80 pages, 99 audio tracks; TAB not explicitly confirmed; left out to keep the list curated).
- **The .ics file** carries emoji in its event titles because the skill's `review_schedule.py` adds them (I did not modify the skill). Times are "floating" at 19:00.
