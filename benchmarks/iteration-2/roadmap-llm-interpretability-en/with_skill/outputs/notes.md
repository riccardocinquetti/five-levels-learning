# Notes: roadmap-llm-interpretability-en (with skill)

## How I followed the skill
- I read `SKILL.md`, then the files the ROADMAP mode needs: `references/bridges.md`, `references/resources.md` (all of it), and `assets/roadmap_template.md`. I also read `references/levels.md` for the placement rubric and the L4 card, `references/examples.md` for calibration, `tutoring.md` §6 for the prompts, `learning-science.md` §7 for the AI rules, and `domains.md` (engineering family, knowing vs doing). I did **not** open the `evals/` folder, and I modified no skill files.
- **Mode:** PLACE + ROADMAP, single turn. The user can't answer back, so I did not ask questions. Instead I stated the assumed level in one line (L1, knowing and doing both), added an 8-item self-check with a scoring rule tied to the level map, and every scoring outcome points to a bridge the reply develops or says the plan changes.
- **Delivery layers:** an "In short" block, then the level map and year table, then the next bridge (shift, threshold concepts, spine and resources, this week, exit test, traps), then the later bridges in compact but concrete form (the user asked for concrete papers, courses and code). The full plan went into a file.
- **Length:** the chat reply is about 2,200 words by `wc`, which also counts URLs and table pipes, so the prose is within the ROADMAP budget of 1,500–2,200 words. The roadmap file is about 5,750 words.
- **Choices driven by the profile:** skip classical ML (Ng course) and refresh only backprop, in code (micrograd); check whether Python is the real gap (original Octave course vs the 2022 Python Specialization); research memos in PRD format; the main replication targets refusals and over-refusals (a product behaviour); "teach it" checks are talks to the engineering team; sessions split into short reading/recall slots plus one long coding block; AI code completion turned off, because a daily LLM user risks outsourcing the Doing axis.
- **Honesty about the target:** 12 months × 6 h ≈ 300 h is framed as "early L4". Independent research is flagged as a later step.

## Generated files (all in outputs/)
- `response.md`: the chat reply.
- `mech-interp-roadmap.md`: the full roadmap, built on the template. It contains the profile, self-check, level map, year table, the full Bridge L1→L2 card, concrete Bridges L2→L3 and L3→L4, an L4→L5 preview, a dated frontier note, the AI stack with 5 prompts, the first step today, an answer key for exit test 1, and templates.
- `bridge1-flashcards.md` → `bridge1-anki.txt`: 25 cards made with `scripts/make_anki_deck.py` (deck "Mech interp::B1 L1-L2", level tags L1/L2). I removed single-asterisk italics from the source because the script only converts **bold**.
- `bridge1-schedule.md` and `bridge1-schedule.ics`: made with `scripts/review_schedule.py --lang en --time 19:00 --review-minutes 5 --intervals 1,3,7,14,30`, from a 12-session plan JSON in the scratchpad. The dates match the reply and the file: Thu 10 Dec, Sat 12, Tue 15, Thu 17, Sat 19, Tue 22, Wed 23 (instead of Thu 24), Sat 26, Tue 29, Wed 30 (instead of Thu 31), Sat 2 Jan, Tue 5 Jan (exit test). I checked the weekdays with Python. Limitation: the script uses one start time, so the Saturday block is also at 19:00, and the reply says to move it.
- `scripts/check_links.py`: I ran it on the roadmap. Result: 0 BROKEN, 2 OK (anthropic.com pages), 1 "BLOCKED?" (github.com returned 403 to the script, though WebFetch read the same page), and 14 PROXY. The sandbox network policy blocks those hosts, so the result says nothing about the links themselves.

## Verification log (WebSearch, and WebFetch where allowed; 9 Dec 2026)
1. **ARENA:** WebFetch of github.com/callummcdougall/ARENA_3.0 (README) gave the official site learn.arena.education. Chapter 1's core is the first two sets (building and training transformers; intro to mech interp with induction heads and TransformerLens). The optional groups are 1.3 Probing & Representations (incl. 1.3.3 SAEs), 1.4 Circuits in LLMs (incl. 1.4.1 IOI) and 1.5 Toy Models (incl. 1.5.1 balanced bracket classifier); 1.5.1, 1.4.1 and 1.3.3 are the most recommended. A direct WebFetch of learn.arena.education failed: the host isn't allowed in this sandbox.
2. **Neel Nanda, "How To Become A Mechanistic Interpretability Researcher":** on LessWrong and the Alignment Forum, last updated 2 Sep 2025. Stages: about a month of basics, then 1–5-day mini-projects, then 1–2-week sprints. It recommends using LLMs as a learning aid.
3. **"Open Problems in Mechanistic Interpretability":** arXiv 2501.16496, 27 Jan 2025, Sharkey, Chughtai et al. Three parts: methods and foundations, applications, socio-technical.
4. **MIT Technology Review, 10 Breakthrough Technologies 2026** (12 Jan 2026) includes mechanistic interpretability.
5. **2026 Anthropic work:** Natural Language Autoencoders, 7 May 2026, confirmed via anthropic.com/research/natural-language-autoencoders. Search summaries also mention an Apr 2026 emotion-representations paper and a Jul 2026 "global workspace" paper, but only through secondary coverage, so the file labels them unconfirmed. transformer-circuits.pub could not be fetched (host not allowed).
6. **Gemma Scope 2** (Google DeepMind, 19 Dec 2025): SAEs and transcoders for every layer of all Gemma 3 sizes, 270M–27B.
7. **DeepMind, "Negative Results for SAEs On Downstream Tasks and Deprioritising SAE Research":** 26 Mar 2025, LessWrong post 4uXCAJNuPKtKBsi28. The same search surfaced "Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?" (arXiv 2602.14111, Feb 2026) and "Use Sparse Autoencoders to Discover Unknown Concepts, Not to Act on Known Concepts" (arXiv 2506.23845). I saw these titles in search results but did not read the papers.
8. **3Blue1Brown Deep Learning chapters 5–7** exist: "But what is a GPT?", attention, "How might LLMs store facts". Topic page: 3blue1brown.com/topics/neural-networks.
9. **Karpathy, "Deep Dive into LLMs like ChatGPT":** Feb 2025, about 3 h 31 min.
10. **MATS:** Summer 2026 ran June–August with 120 fellows; Winter 2027 applications ran 18 Aug – 6 Sep 2026, with the programme starting 19 Jan 2027. Interpretability streams include Neel Nanda, Arthur Conmy and Lee Sharkey. The Mechanistic Interpretability Hub (matsprogram.org/mechinterp) lists "Open Source Mech Interp – Slack".
11. **TransformerLens 3.0:** released 17 Apr 2026. `HookedTransformer` is deprecated in favour of `TransformerBridge`; PyPI shows 3.6.x.
12. **circuit-tracer:** Anthropic open-sourced it in May 2025, with a Neuronpedia front-end. Gemma-2-2B graphs use Gemma Scope transcoders.

## Cited from memory: canonical items I'm confident of but did not re-check (unmarked in the file)
- Papers: Elhage et al. 2021 (Mathematical Framework), Olsson et al. 2022 (induction heads), Elhage et al. 2022 (Toy Models of Superposition), Bricken et al. 2023 (Towards Monosemanticity), Templeton et al. 2024 (Scaling Monosemanticity), Wang et al. 2022 (IOI, arXiv 2211.00593), Arditi et al. 2024 (refusal direction), Ameisen et al. 2025 / Lindsey et al. 2025 (Circuit Tracing / Biology), nostalgebraist 2020 (logit lens), Heimersheim & Nanda 2024 (activation patching).
- Other resources: Anthropic blog posts "Mapping the Mind of a Large Language Model" (2024) and "Tracing the thoughts of a large language model" (2025); Neel Nanda's 2022 glossary (given as a search query, not a URL); Karpathy's Zero to Hero (karpathy.ai/zero-to-hero.html); 3B1B Essence of Linear Algebra; CS50P (cs50.harvard.edu/python).
- Facts: the "Golden Gate Claude" demo (May 2024, Claude 3 Sonnet), and the mental-arithmetic and rhyme-planning examples from Anthropic's 2025 work.
- I gave paper URLs only where search confirmed them (or arXiv 2211.00593, which I'm highly confident of). The other papers are cited by title and venue.

## Open uncertainties
- **The user's real level and Python skills are assumed.** The self-check and the session-7 diagnostic handle this. If they have no Python at all, the January block grows by about 20 h and the buffer weeks get used up.
- **ARENA set numbers** may change between versions. I only cited numbers the README confirmed (1.1, 1.2, 1.3.3, 1.4.1, 1.5.1). The probing and steering sets are referred to by group (1.3), not by number.
- **ARENA vs TransformerLens 3.0:** I don't know whether ARENA's notebooks have migrated to `TransformerBridge`. The advice is to use ARENA's pinned environment.
- **Exit test 2 item 3** ("recover the name-mover heads reported by Wang et al.") depends on following that paper's setup. I deliberately did not list head indices from memory.
- **Hours:** the per-bridge estimates (24 / ~140 / ~135 h) are rough orders of magnitude. Whether 300 h is enough for "early L4" depends heavily on coding fluency.
- **MATS timing** for 2027–28 cohorts is unknown. I gave only the dated Winter 2027 round as calibration.
- **Compute costs** (paid Colab or a GPU from month 7) were not priced; the file says to check current pricing.
- **WebFetch** was blocked for learn.arena.education and transformer-circuits.pub, so content claims about those sites come from the GitHub README and search snippets.
