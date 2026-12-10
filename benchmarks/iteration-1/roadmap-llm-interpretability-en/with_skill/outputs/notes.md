# Notes: roadmap-llm-interpretability-en (with skill)

## What I did
- I read `SKILL.md`, then the references it points to for ROADMAP mode: `assets/roadmap_template.md`, `references/levels.md`, `bridges.md`, `resources.md`, `tutoring.md`, `learning-science.md`, `examples.md` (to calibrate) and `domains.md`.
- **Mode:** PLACE + ROADMAP. The user gave enough background to infer the level, so I stated it as an assumption (the skill says to do this in a single turn) and added a 3-question self-check they can use to adjust the plan themselves, since they can't answer follow-ups.
- **Placement (jagged profile):**
  - Mech interp knowing: L1.
  - ML foundations: decayed L3, now about L2 (Ng course).
  - Doing (Python/PyTorch): unknown, L1–L2. Flagged as the main risk.
  - Target: L4, reframed honestly as "early L4" for ~280 h.
- **Structure:**
  - Profile and the level map specific to mech interp.
  - A year-at-a-glance table.
  - Bridge L1→L2 written out in full, with every Bridge-card section: shift, 3 threshold concepts with PM analogies and their limits, non-examples, checklist with ⚠ prerequisites, methods with reasons, resources (spine plus supporting), practice, weekly plan, exit test, traps, time.
  - L2→L3 and L3→L4 in shorter form. They are still concrete about papers, code and practice, because the user explicitly asked for that.
  - A short paragraph on L4→L5.
  - The AI study stack with copy-paste prompts.
  - A 25-minute first step today.

## Tools used
- Bash, to read the skill files and run the skill's scripts:
  - `make_anki_deck.py`: 30 cards → `mech-interp-bridge1-anki.txt`. Ran successfully: 30 cards, tagged by level.
  - `review_schedule.py`: 18 sessions (9 Dec 2026 – 30 Jan 2027), reviews at +1/+7/+30 days, 5 min each → `mech-interp-bridge1-schedule.md` and `.ics`. Ran successfully: 62 events.
  - `check_links.py` on `response.md`: 1 OK (anthropic.com) and 14 PROXY. PROXY means the sandbox network policy blocked the request; it is not a broken link.
- WebSearch: about 30 queries until the session's shared search budget ran out.
- WebFetch: failed. The hosts were not in the sandbox allowlist (3blue1brown.com, learn.arena.education), so everything was verified from search-result snippets, not full pages.
- Python, to check the weekday of every scheduled date.

## Verified by web search (9 Dec 2026)
- **ARENA Chapter 1** section list on learn.arena.education: 1.1 Transformers from Scratch; 1.2 Intro to Mech Interp; 1.3.1 Linear Probes; 1.3.2 Function Vectors & Model Steering; 1.3.3 SAEs; 1.3.4 Activation Oracles; 1.4.1 IOI; 1.4.2 SAE Circuits; 1.5.1 Balanced Bracket Classifier. Chapter 0 prerequisites with einops exercises: confirmed only through mirrors.
- **Neel Nanda:**
  - "How To Become A Mechanistic Interpretability Researcher" (LessWrong/AF, last updated 2 Sep 2025; stages: learn the ropes ≤1 month full-time, then mini-projects, then sprints).
  - The barebones prerequisites guide (neelnanda.io).
  - The "pragmatic interpretability" pivot (Dec 2025) and the "Negative Results for SAEs" post (Mar 2025): seen only through talk pages and summaries, not the posts themselves.
- **Videos and courses:**
  - 3Blue1Brown *Deep Learning* ch. 5–7 titles.
  - Karpathy's Zero to Hero page; "Let's build GPT" is 1 h 56 min.
- **Papers and arXiv IDs:**
  - Open Problems in MI: arXiv 2501.16496, TMLR 2025, 29 authors.
  - Heimersheim & Nanda: arXiv 2404.15255.
  - Kantamneni et al.: arXiv 2502.16681, ICML 2025.
  - Arditi et al.: arXiv 2406.11717, NeurIPS 2024.
  - Toy Models of Superposition: arXiv 2209.10652.
  - Ferrando et al. primer: arXiv 2405.00208.
  - Circuit Tracing and Biology URLs (Mar 2025).
- **Tools:**
  - circuit-tracer + Neuronpedia (29 May 2025).
  - Gemma Scope 2 (19 Dec 2025: SAEs and transcoders for all layers of Gemma 3, 270M–27B).
  - TransformerLens 3: `TransformerBridge` replaces `HookedTransformer.from_pretrained`; a compatibility layer exists; numbers differ because LayerNorm isn't folded unless `enable_compatibility_mode()` is called.
- **2026 items:**
  - Anthropic *Natural Language Autoencoders* (7 May 2026).
  - Critique arXiv 2610.32691: title and one-line gist only.
  - *Verbalizable Representations Form a Global Workspace* / J-lens (6 Jul 2026, arXiv 2607.15495).
  - MIT Technology Review *10 Breakthrough Technologies 2026* includes mech interp (12 Jan 2026).
- **MATS:** the Winter 2027 deadline has passed (Neel's stream closed 4 Sep 2026; general deadline 6 Sep); the research phase runs 19 Jan – 10 Apr 2027 in Berkeley and London; the Summer 2027 deadline is unconfirmed.

## Not re-checked (marked † in the plan, from memory, high confidence)
- *A Mathematical Framework for Transformer Circuits* (2021) and its URL.
- *In-context Learning and Induction Heads* (2022).
- IOI paper, arXiv 2211.00593.
- *Towards Monosemanticity* (2023) and its URL.
- *Scaling Monosemanticity* (2024).
- ROME (Meng et al. 2022).
- 3Blue1Brown *Essence of Linear Algebra*.
- Open Source Mechanistic Interpretability Slack, EleutherAI Discord, SPAR. For these I gave search instructions instead of links.

## Open uncertainties
- **The user's coding level** is the biggest unknown. It decides whether Bridge 1 takes 6 or about 10 weeks. The self-check is there to handle this.
- **Hours estimates** per ARENA section and per paper are rough. ARENA's structure changes over time.
- **GPU cost** ("tens of dollars a month in heavy months") is a rough guess. I didn't verify current Colab prices.
- **Anthropic's interpretability "priorities update" (Dec 2026)** was seen only through a secondary GitHub index, so I left it out of the plan.
- I saw the title of arXiv 2605.08348 ("How Much Do Circuits Tell Us?") in search but did not use it.
- **The NLA critique paper** (2610.32691) is recommended from its title and snippet; I haven't read it.
- **MATS Summer 2027 / Winter 2028 dates** are unknown, so I told the user to check in spring 2027.
- **Mini-project examples** (acronyms; question vs statement direction; hallucination probe) are suggestions, not claims of novelty. The plan tells the user to search the prior work first.
