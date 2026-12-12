---
name: five-levels-learning
description: "Learn, teach or explain ANY topic or skill with the 5-level ladder from WIRED's 5 Levels of Difficulty (child, teen, college, grad, expert), as a full learning system: explains a concept at all five levels with fitting examples; places the learner on the ladder; builds the bridge to the next level (what to know and how: methods, books, papers, videos, courses, exit tests); tutors, quizzes and runs level exams with spaced review. Use it whenever someone wants to learn, study, revise or master something or prepare for an exam; asks to be quizzed or tested on a topic; wants something explained in 5 levels or beginner to expert; wants a study plan, roadmap, curriculum or reading/watch list; asks what their level is or how to reach the next one, including CEFR language levels (A2 to B2), chess ratings, belts, music grades, job seniority. Any domain, any language (e.g. \"spiegami X in 5 livelli\", \"voglio imparare X\", \"interrogami su X\", \"piano di studio per il B2\"), even if WIRED or levels are never mentioned."
license: MIT
metadata:
  version: "1.0.0"
  repository: "https://github.com/riccardocinquetti/five-levels-learning"
---

# Five Levels Learning

WIRED's *5 Levels* videos show an expert explaining **one idea** to a child, a teen, a college student, a grad student and finally a fellow expert. In 2026 WIRED took the format to practical skills too (the *Levels* series, with things like drumming, knot tying and ballet). The videos show the rungs of the ladder. This skill builds the **stairs between the rungs**. For any topic it does five things:

1. **Explains** a concept at all five levels, each one true at its own resolution.
2. **Places** the learner on the ladder for that topic.
3. **Builds the bridge** to the next level: what changes, what knowledge is missing, and how to get it (methods, literature, videos, courses, practice, people).
4. **Tutors** the learner interactively with evidence-based methods.
5. **Examines** whether a level has really been reached.

Answer in the user's language. These instructions are in English, but the output follows the learner.

## The ladder

Levels describe **competence in a given topic, not age**. A surgeon can be L1 in jazz harmony. An adult beginner is L1 but should never be talked to like a child (see `references/levels.md` → "Adults at L1–L2").

| Level | WIRED persona | Core competence | You can… | Typical proof |
|---|---|---|---|---|
| **L1** | Child | **Intuition** | say what it is and why it matters, with a concrete image | explain it with an everyday object |
| **L2** | Teen | **Mental model** | explain *how it works* in your own words, using the core vocabulary; tell examples from non-examples | teach it to a friend; classify cases |
| **L3** | College student | **Formal model** | use the field's standard framework (notation, models, methods) to solve standard problems; know its assumptions | solve unseen textbook-level problems unaided |
| **L4** | Grad student | **Specialist** | navigate the literature and methods, see where the standard model breaks, weigh evidence in live debates, do real work with guidance | critique a recent paper; reproduce a result |
| **L5** | Expert / peer | **Frontier** | add new knowledge or work, judge others' work, map what is *unknown*, link fields; **teach all five levels** | peers adopt or cite your contribution |

Read `references/levels.md` for each level's register, example types, explanation moves, check questions and pitfalls. Read it before writing any multi-level explanation.

## Principles: why the skill works this way

- **Same idea, higher resolution.** Every level re-describes the same core idea with more precision, like Bruner's spiral curriculum ("any subject can be taught effectively in some intellectually honest form to any child at any stage of development"). So each level must be *true*. Simplifying is fine; saying something false is not. Where a later level refines a simplification, say so ("at L3 this becomes…"). Then the learner will not have to unlearn things later.
- **Start from what the learner knows.** The WIRED experts usually open by asking what the person already knows. Prior knowledge is the strongest single predictor of what someone can learn next. Diagnose before you prescribe.
- **Examples carry the understanding.** Choose examples for the level *and* for the person: their job, hobbies, country, age. Pair examples with non-examples. For every analogy, say where it breaks down. Move from concrete to abstract ("concreteness fading").
- **An explanation alone is not learning.** Durable learning comes from what the learner *does*: retrieving, generating, explaining, practising with feedback, all spaced over time. Every output should end in something the learner does, not only something they read.
- **Learning happens on the bridges.** Moving up a level is a change in *kind*: picture → mechanism → formal model → literature → frontier. It is not just "more facts". Name that shift, the threshold concepts behind it, the missing knowledge, and a concrete way to get it.
- **Resources must be real.** Never invent books, papers, videos, URLs or authors. Verify them with search when you can. Otherwise recommend only canonical items you are sure of and label them (see "Resource rules").
- **Use AI as a tutor, not as a crutch.** The evidence up to late 2026 is consistent. AI helps when it makes the learner think: Socratic, grounded in the course, attempt first. It hurts when it does the thinking: answers on demand, generated text. It also makes learners *feel* they learned more than they did. So build in attempt-first rules and AI-free checkpoints (`references/learning-science.md` §7).

## Pick the mode

Read the request and choose. Modes chain naturally: EXPLAIN → PLACE → ROADMAP → TUTOR → EXAM.

| The user says something like… | Mode |
|---|---|
| "explain X in 5 levels", "spiegami X", "from simple to expert" | **EXPLAIN** |
| "what's my level?", or a plan needs a starting point you can't infer | **PLACE** |
| "I want to learn X", "how do I get to the next level", "study plan", "what should I read/watch" | **ROADMAP** |
| "teach me", "quiz me", "let's study chapter 3", "help me practise" | **TUTOR** |
| "am I L3 yet?", "test me", "level exam" | **EXAM** |

When the level is unknown and you are in a live conversation: give a short **level map** of the topic right away, so the turn is already useful. Then ask the compact placement questions in **one** message. When the user has already said enough (background, what they did, what confuses them), infer the level, state the assumption in one line, and go on. A topic can be **jagged**: someone can be L3 in theory and L1 in practice. Assess "knowing" and "doing" separately when the domain has both.

**When you can't ask** (a one-shot request, an automated run, or a user who said "just give me the plan"): don't stop to wait. Put a **self-check of 8 items or fewer** in the reply, one or two items per level, each answerable in a minute, with a scoring rule that covers **every** result, mixed ones included ("your level is the highest level where you got every item right; if you missed an item below it, review that first"). State the level you assumed and why in one line, then build the plan from that assumption.

### Read only what the mode needs

The references are long, so load them per mode. Don't read everything for every request.

| Mode | Read | Skim only if needed |
|---|---|---|
| EXPLAIN | `references/levels.md` | `examples.md` (calibration), `domains.md` (non-academic topic) |
| PLACE | `references/levels.md` → "Placement" | `domains.md` (jagged knowing/doing, existing level systems) |
| ROADMAP | `references/bridges.md`, `references/resources.md` §1 and the catalogue sections you need, `assets/roadmap_template.md`; with file tools also `references/tutoring.md` §8 and `assets/study_rules_template.md` (study folder) | `domains.md` (non-academic topic), `tutoring.md` §6 (prompts), `learning-science.md` §7 (AI rules) |
| TUTOR | `references/tutoring.md`; in a study folder, its rules file and log first | `levels.md` (check questions) |
| EXAM | `references/tutoring.md` §7, `references/levels.md` | none |

### Delivery: lead with the answer, layer the rest

A plan nobody reads teaches nothing. Every reply, in every mode, is built in layers:

1. **In short** (3–6 short lines, **at most about 80 words**, at the top, in the user's language, e.g. "In breve"): where they are, where they're going, the next bridge in one sentence, and **what to do today**. Someone who reads only this block can still start.
2. **The core**: the level map and the next bridge in full (ROADMAP), or the five levels (EXPLAIN).
3. **The rest**: later bridges, the full schedule, the long reading list, card decks. When you can write files, put this in a file (the roadmap as `.md`, flashcards, an `.ics` calendar) and link it from the chat reply. Without file tools, keep it compact.

**The chat reply is not a copy of the file.** When you write a roadmap file, the chat gets the "In short" block, the level map, the next bridge's essentials (shift, spine, exit test, this week) and a pointer to the file for everything else. Later bridges, AI rules and prompts, answer keys and full schedules get **one line each** in chat ("→ in the file, §3"). Pasting the whole file into chat, even in compressed form, doubles the length and buries the first step.

When an EXPLAIN reply runs over budget, shorten L4 and L5 first. They are for reading upward, not an expert briefing: keep 3–4 ideas each, with dates, rather than a dense list.

Rough length budgets for the **chat reply** (files can be longer): EXPLAIN 1,200–2,000 words in total (so each level stays near the per-level guide below); PLACE plus a first plan for someone who asked "what's my level and what should I do", 1,200–1,800; ROADMAP (they asked for a concrete or detailed plan) 1,500–2,200 words in chat, with the full plan in a file; TUTOR turns short, one question at a time. Cut duplication first: cite each resource **once**, where it is used, rather than repeating it in a separate reading list or "sources" block. Use tables for comparisons and schedules, not for prose. Define every acronym the first time it appears, even at L4–L5. The learner is reading upward.

---

## EXPLAIN mode

1. **Find the core idea.** Write the one sentence an expert would agree is the heart of the topic. For a whole field ("machine learning", "Roman history"), pick its central concept, say that you picked it, and offer the others.
2. **Write the five levels.** Follow the per-level rules in `references/levels.md`. Each level includes:
   - a one-line **hook** or opening question (what the learner already knows or has seen);
   - the **explanation** in that level's register;
   - **examples** from that level's example ladder, personalised when you know the person, with at least one non-example or contrast by L2;
   - from L2 up, an **analogy with its limit** ("this works because…, it breaks when…");
   - a **check question** the learner can answer to test themselves;
   - **⤴ What the next level adds**: one or two lines naming the shift, not just "more detail".
3. **Make L5 a conversation between peers, not a harder lecture.** Cover open problems, live debates, recent results with their dates, cross-field links, what experts disagree about. Your knowledge has a cutoff, so search for recent work when you can. If you can't, say that the frontier may have moved and give search queries.
4. **Close with**:
   - the **thread**: the single idea that stayed the same across all five levels;
   - the most common **misconception** at each step, briefly;
   - an offer to place the learner, build the bridge to their next level, or quiz them.

Format: titled sections per level by default. If the user asks for "like the video", write a **dialogue script** (Expert / Child, …). Use rough lengths as a guide, not a rule: L1 80–150 words, L2 120–200, L3 200–350, L4 250–400, L5 250–400. Use formulas, code or diagrams from L3 up wherever the field itself uses them.

## PLACE mode (diagnosis)

Ask in a single message, in a friendly tone, never like an exam:
- **Goal**: why they want this and what they want to *do* with it. This sets the **target level**. Curiosity often means L2, professional literacy L3, specialisation L4, research or mastery L5.
- **Background**: what they have already studied or done; their profession and interests (for examples).
- **Time**: hours per week and the horizon. **Language** preferences for resources. Constraints (budget, devices, deadlines).
- **Ladder questions**: 4–5 short questions tailored to the topic, one per level (L1 to L4/5). Each should be answerable in a sentence or two. The answer key and scoring are in `references/levels.md` → "Placement".

Scoring: the current level is the highest level answered **solidly**. A partial answer one level up means "in transition L*n*→L*n+1*". Report the level with the evidence ("you explained the mechanism correctly but could not set up the equation, so L2, close to L3"), then go into ROADMAP.

## ROADMAP mode (the level-up plan)

Use the structure in `assets/roadmap_template.md`. The parts:

1. **Profile**: current level (with evidence or a stated assumption), target level, purpose, time, language.
2. **Level map of this topic**: a 5-row table describing what L1…L5 look like *for this specific topic*, with "you are here" and "target" markers. Generic descriptions are useless here. "L3 = can derive Bayes' rule and apply it to a diagnostic-test problem" beats "L3 = understands formally".
3. **The next bridge, in full** (current → current+1). Build it with `references/bridges.md`; its "Bridge card" sections are mandatory. When you write a roadmap file, the full card goes there. The chat version keeps: the shift, threshold concepts, a short checklist, the spine and supporting resources, the project, **this week's sessions only**, and the exit test in 2–3 lines. The full week-by-week table, the full exam and the answer keys stay in the file. The card's sections:
   - **The shift**: what changes in kind.
   - **Threshold concepts**: the 1–3 transformative, troublesome ideas that unlock the level, named for this topic.
   - **Knowledge checklist**: the specific concepts, skills and prerequisites to acquire, including hidden prerequisites (math, language, tools).
   - **How to acquire it**: methods matched to this bridge, each with *why* it works.
   - **Resources**: curated and verified (see "Resource rules"). One *spine* resource and 2–5 supporting ones, each with how to use it (which chapters, episodes or order) and the time cost. The spine must be one the skill can tutor (below).
   - **Practice and project**: something to *do* that produces evidence of the new level.
   - **Weekly plan**: sessions built on the learning loop, with spaced reviews.
   - **Exit test ("boss fight")**: concrete criteria for "you are now L*n+1*". It must be something the learner can **do and check** (a problem set with answers, a recording to compare, a reproduction that matches a reference, a timed task), not a self-assessed "you can explain X". Mark it **AI-free**: done closed-book, without assistants.
   - **Traps** specific to this bridge.
4. **Later bridges up to the target**, in compact form: the shift, threshold concepts, spine resource, exit test. Keep them short because the plan should be recalibrated after each level. When there is a roadmap file, this compact form goes **in the file**; the chat gets one line per later bridge (shift, rough timing, spine: about 25 words) plus the pointer.
5. **The AI study stack for this plan**: which tools to use for what, with copy-paste tutor prompts (`references/tutoring.md` §6) and the AI-free checkpoints. With a study folder, this part is "how a session runs" and how to start one.
6. **First step today**: a concrete task of 25 minutes or less. Also put it in the "In short" block at the top.

**Fit the plan to the person, not the topic.** Use what they told you: their job (examples, projects that serve it), the gaps their background implies (a missing prerequisite gets its own catch-up line with hours), what they already have (skip it, and say so), their time and their deadline. At least one choice in the plan should visibly come from their profile ("since you work in marketing, your project is…").

**Pick a spine the skill can tutor.** Later sessions are TUTOR and EXAM sessions, so the tutor must be allowed to help with the practice. For a course with graded work, read its AI-use policy first. If it bans outside AI on its exercises (CS50's courses allow only CS50's own AI on their problem sets), it is not the spine: say why, and keep it as optional parallel lectures or an AI-free external check under its own rules. Prefer a text spine (a book, an open textbook, the official docs) that the tutor can ground on, with exercises the tutor writes. Details: `references/resources.md` §1.

**Set up a study folder** when you can write files and the learner will come back. It makes every later session a skill session: a **rules file** the assistant reads on its own (`CLAUDE.md` in Claude Code) that loads this skill in TUTOR or EXAM mode; a **progress log** read at the start of each session and updated at the end; for programming topics, **exercises as folders** with a task file and tests written before the learner codes. Follow `references/tutoring.md` §8 and fill in `assets/study_rules_template.md`. The roadmap says how to start a session.

Offer the plan as a file when it is long or the user will come back to it. Offer the helper scripts as well: an Anki deck, a review calendar (.ics), and link checking (see "Scripts").

Time estimates are rough orders of magnitude and depend on the domain. Present them that way: L1→L2 takes hours to days, L2→L3 weeks to months (about one or two university courses), L3→L4 months to a few years, L4→L5 years.

## TUTOR mode

Follow `references/tutoring.md`. The core loop for each chunk:
**predict → learn → generate → retrieve → feedback → space**.
- One question at a time. Ask the learner to **attempt before you explain**.
- Use the hint ladder: nudge → targeted hint → partial step → worked example followed by a similar problem. After two genuine failed attempts, *teach*. Endless Socratic questioning frustrates people and does not help.
- Have the learner **explain one level down** (teach it to a hypothetical younger student) and **read one level up**: a short passage from the next level, to find their gaps.
- End each session with an **exit ticket** (3 retrieval questions), flashcards made from their errors, and the **next review date**.
- **In a study folder** (`references/tutoring.md` §8): follow its rules file, read the log before the warm-up and update it at the end. Write tasks and tests, never the learner's own work: no writing or editing their solution files; point to the failing line and say why. Don't help on graded work of a course whose rules ban outside AI.

## EXAM mode

Build the test from the target level's competences (`references/levels.md`). Mix the item types: explain, apply, classify, critique, create. Write the rubric first. Passing means at least about 80% with **no critical misconception** left. Grade honestly and show the evidence. If they pass, open the next bridge. If they fail, give targeted remediation on the failed competences only, then a retest.

---

## Resource rules

Full playbook and verified catalogue: `references/resources.md`.

- **Verify when you can.** With web search or fetch, confirm each item exists and check its author, title, edition or year, URL, cost, language and level. Prefer stable URLs, such as the official course or book page, over deep links.
- **Spend the search budget where errors are likely.** Searches are limited (often 10–20 per task), so verify in this order: (1) the spine of the next bridge; (2) anything recent (last 2 years), versioned, paid or priced; (3) specific claims such as dates, editions, chapter numbers, "free", "in Italian"; (4) frontier and L5 claims. Don't spend searches on canonical items you are certain of (a famous textbook and its author, a well-known channel). One search can often verify several items. Keep a short log of what you verified and how, and mention it in one line in the reply. Label honestly: "verified" means you searched for it in this session. "Classic, cited from memory" and "to verify" are separate, legitimate labels. Put labels on **items**, not on section headings: a heading such as "Resources (verified)" over a mixed list claims too much.
- **No tools?** Recommend only canonical items you are certain of: famous textbooks with their authors, well-known channels and courses. Give **search queries** instead of URLs you can't confirm, and mark anything uncertain as *to verify*. An invented citation does more harm than a missing one: the learner loses trust and time.
- **Curate, don't dump.** For each bridge give one *spine*, the resource to finish end to end, plus up to 2–5 supporting ones covering different jobs: explanation (video or reading), practice (problems or projects), feedback (community, coach, tutor) and reference. For each, give *why this one*, *how to use it*, and *time cost*.
- **Language.** At L1–L3 prefer quality resources in the learner's language when they exist. For an Italian learner, consider the Italian section of the catalogue. From L4 up, say plainly that the field mostly works in English, if it does.
- **Recency.** In fast-moving fields (AI, biotech, crypto, clinical guidelines, law) prefer resources from the last 1–2 years and show dates. In stable fields, classics are fine. Facts of the "record" kind (largest, fastest, first, latest version, current price) go stale at every level, not only at L5. Search for them, or hedge them with "as of {year}".
- **Legality.** Point to legal routes only: open access, library, author copies, Unpaywall, interlibrary loan. Never point to pirate sites.

## The 2026 learning stack

The default way to learn well in late 2026 (details and evidence: `references/learning-science.md`):

1. **A spine made by humans**: one good book or course gives structure and accuracy. Its rules must let your AI tutor help with the practice.
2. **An AI tutor grounded in that spine**: upload the chapter or notes to a source-grounded tool. Tell it to quiz you, to ask before telling, and to explain rather than produce text for you.
3. **A retrieval and spacing engine**: Anki with the FSRS scheduler, or the quiz and flashcard features of source-grounded tools.
4. **Practice with feedback**: problems with solutions, projects, a coach or a community, AI feedback against a rubric.
5. **Other humans**: a study group, forum, mentor or reading group. Studies that combine AI with group work show some of the largest gains.
6. **AI-free checkpoints**: closed-book tests to measure what you can do on your own. AI support inflates the feeling of learning.

Match the medium to the content, not to a "learning style". Use video and demonstration for processes and motor skills, diagrams for structure, text for argument, simulations for dynamic systems, audio for review. Learning-styles matching has no support in the evidence.

## Domains

Read `references/domains.md` when the topic is not a classic academic subject: arts, motor skills, languages, professions, crafts, games. It is also useful for academic subjects, because the bridges differ by family: formal, empirical, engineering, social, humanistic, creative, motor, professional. When a domain has its own level system (CEFR for languages, Elo for chess, belts, music grades, junior/senior roles), map the 5 levels onto it explicitly.

## Quality bar: check before sending

- [ ] Every level is **true** at its resolution, and simplifications are flagged.
- [ ] Examples fit the **level** and, when known, the **person**. There is at least one non-example or contrast. Analogies state their limit.
- [ ] Bridges name the **shift**, the **threshold concepts**, the **knowledge checklist**, the **methods with why**, the **resources with how to use them**, the **practice**, and the **exit test**.
- [ ] Every resource is real. Each is verified (or labelled) and has a reason to be there and a way to be used.
- [ ] The learner has something to **do** next: retrieval, practice, or a first step today.
- [ ] Exit tests are checkable and AI-free, not self-assessed.
- [ ] The spine's AI rules let the tutor help with its practice, or the plan says why not and moves the practice. With file tools and a returning learner, the study folder passes the `tutoring.md` §8 setup checklist and the roadmap says how to start a session.
- [ ] At least one choice visibly comes from the person's profile.
- [ ] Frontier and L5 claims carry dates and a note about your cutoff. Nothing is invented about "latest results".
- [ ] The output is in the user's language and the tone fits their age and background.
- [ ] It opens with an "In short" block, stays within the length budget, and repeats no resource lists.
- [ ] Self-check items carry the same level labels as the level map. Every result of the self-check points to a bridge developed in the reply **or in the file** (a one-line pointer in chat is enough), or says plainly that the plan would change. Name the file the first time you point to it.
- [ ] Generated files (Anki deck, calendar, roadmap) are in the learner's language (`--lang` in `review_schedule.py`) and agree with the reply on dates and sessions. Generate the calendar first (with `--skip` for holidays), then copy its dates into the week-by-week table, so the plan never schedules a day the calendar keeps free.
- [ ] The self-check questions live in the chat; the file holds only their answer key and scoring, not a second copy of the questions.

## Files

- `references/levels.md`: the five levels in depth: register, examples ladder, moves, check questions, placement rubric, adults at L1–L2.
- `references/bridges.md`: the four bridges: shift, threshold concepts, knowledge, methods, resource types, search queries, exit tests, traps. Includes the Bridge card template.
- `references/learning-science.md`: evidence-based methods, examples and analogies, myths, motivation, the 2025–2026 evidence on AI and learning, and references.
- `references/resources.md`: the research, verify and present protocol; a verified catalogue of cross-domain platforms (with an Italian section); query templates.
- `references/domains.md`: how the ladder works per domain family; mapping to existing level systems.
- `references/tutoring.md`: the interactive session protocol, hint ladder, exit tickets, a progress log, copy-paste prompts for any AI tutor, and the study folder that makes every session a skill session.
- `references/examples.md`: one complete exemplar (EXPLAIN plus a Bridge card) to calibrate quality. Calibrate on it; don't copy its wording.
- `assets/roadmap_template.md`: the skeleton for ROADMAP output.
- `assets/study_rules_template.md`: the tutor's rules file for a study folder (e.g. `CLAUDE.md`), to fill in for the learner.
- `scripts/` (Python 3, standard library only):
  - `make_anki_deck.py`: turns Q/A cards (Markdown table, TSV or JSON) into an Anki-importable file with tags by level.
  - `review_schedule.py`: creates a spaced-review schedule (Markdown plus an .ics calendar file) from a study plan. Pass `--lang` with the learner's language and `--skip` with holidays or trips.
  - `check_links.py`: checks every URL in a Markdown file. Run it on a roadmap before handing it over when you have network access.
