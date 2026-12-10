# Notes: roadmap-llm-interpretability-en (with skill)

## Mode and skill files used
- Mode: **PLACE + ROADMAP** (one-shot; the user can't answer follow-ups). Per SKILL.md "When you can't ask": I inferred the level, stated the assumption in one line, and included an 8-item self-check with a scoring rule that covers every result (including mixed and jagged results), plus an answer key in the file.
- Read: `SKILL.md`, `references/bridges.md`, `references/resources.md` (protocol plus catalogue), `assets/roadmap_template.md`, `references/levels.md` (L4/L5 cards, adults at L1–L2, Placement, frameworks), `references/tutoring.md` §5–7 (prompts, exam), `references/learning-science.md` §7 (AI evidence and rules), `references/domains.md` (engineering family; knowing vs doing), and `references/examples.md` for calibration only.
- I did not read the `evals/` folder.

## Outputs
- `response.md`: the chat reply, about 2,100 words (the ROADMAP budget is 1,500–2,200). The "In short" block is about 75 words.
- `llm-interpretability-roadmap.md`: the full plan, following the template (profile, self-check with answer key, level map, year at a glance, Bridge 1 in full, Bridges 2–3 compact but concrete, L4→L5 preview, AI stack with prompts, first step, verification log).
- `bridge1_flashcards.md` → `bridge1_anki.txt`: 32 cards tagged by level (made with `scripts/make_anki_deck.py`).
- `bridge1_schedule.md` and `bridge1_schedule.ics`: 13 sessions (today's first step plus 12 sessions from 10 Dec 2026 to 9 Jan 2027) with spaced reviews at +1/+3/+7/+14/+30 days (5 min per reviewed session). Made with `scripts/review_schedule.py --lang en --skip 2026-12-24,2026-12-25,2026-12-31,2027-01-01 --time 19:00`. The session dates and titles match the weekly-plan table in the roadmap and the "next 10 days" list in the reply.
- `scripts/check_links.py` ran on the roadmap: 0 broken, 26 PROXY (the sandbox network policy blocks direct HTTP, so this says nothing about the links), 2 BLOCKED? (github, also a proxy/bot issue), 2 OK (the anthropic.com pages).

## Placement reasoning
- User: PM; took Andrew Ng's ML course (version unknown); uses LLMs daily; "doesn't really understand how they work inside". → Knowing **L1 with partial L2 vocabulary** on LLM internals. The ML basics (gradient descent, backprop) are prior knowledge, so generic ML courses are skipped and only a 3-hour micrograd refresher is added. → Doing **L1** (assumed: no PyTorch). This is flagged, with a +20 h Python catch-up if the Ng course was the Octave version, decided by the session-9 "code taster" rating.
- Target L4 is defined concretely for this field: critique papers, know the methods' failure modes, reproduce a result, run a small mentored project.
- Realism check: 6 h/week ≈ 310 h, about 270 usable. I said plainly that L3 by June is likely and *early* L4 by December is a stretch but feasible, anchored on Neel Nanda's guide (about a month full-time for the basics).
- The purpose wasn't stated, so I assumed "do and judge interp work" and gave the trimmed alternative (stop at L3 plus reading) for a PM who only wants literacy.

## Personalisation (choices that come from the profile)
- Bridge 1 project: a 10-minute lunch-and-learn for the user's product team.
- Bridge 3 research sprint: a behaviour from their product (sycophancy, wrong-language replies, refusals), framed in the "North Star plus proxy task" style of pragmatic interpretability, which is close to how PMs write specs.
- Skipped generic ML courses because of the Ng background; micrograd is framed as a bridge back to the backprop he learned there.
- Exercises use the user's own product prompts in Transformer Explainer and Neuronpedia features from their product domain.

## What I verified and how (WebSearch only; WebFetch and direct HTTP are blocked in this sandbox: arena.education and 3blue1brown.com failed DNS via WebFetch)
About 21 searches, in this priority order:
1. **Spines.**
   - ARENA Chapter 1 structure: learn.arena.education pages show 1.1, 1.2, 1.3.1 (linear probes, Coup deception), 1.3.2 (function vectors and steering), 1.3.3 (SAEs), 1.3.4 (activation oracles), 1.4.1 IOI, 1.5.x; GitHub ARENA-education/ARENA_materials.
   - 3Blue1Brown ch. 6 "Attention in transformers, step-by-step" (lesson page, 7 Apr 2024) and ch. 7 "How might LLMs store facts" (lessons/mlp). The ch. 5 title "Transformers, the tech behind LLMs" appeared in results without a date.
   - Sharkey et al. 2025 (arXiv 2501.16496, 27 Jan 2025).
   - Barez et al. Nov 2026 (arXiv 2611.08438). The title, authors and abstract were confirmed. The "182 pages / 27 authors" figures come from a secondary source, so I wrote "reported at about 180 pages".
   - Neel Nanda's guide (updated 2 Sep 2025; stages ≤1 month → 1–5-day mini-projects → 1–2-week sprints).
2. **Recent and versioned items.**
   - TransformerLens 3.0 (17 Apr 2026; TransformerBridge; HookedTransformer deprecated). This produced the version-pinning trap in Bridge 2.
   - Gemma Scope 2 (19 Dec 2025; SAEs and transcoders for all Gemma 3 sizes; Neuronpedia demo).
   - Anthropic's tracing blog (27 Mar 2025, the rhyme-planning example) and the open-source circuit tracer (29 May 2025).
   - "A Pragmatic Vision for Interpretability" (3 Dec 2025) and "The Pragmatic Interpretability Trap" critique.
   - Neel Nanda's MATS stream page: more pessimistic about ambitious interp, more optimistic about pragmatic.
   - 2026 SAE critiques: arXiv 2602.14111 and 2610.20139 (titles only); "Mechanistic Interpretability Needs a Logic of Inference" (arXiv 2611.14483, title only).
3. **Specific claims.**
   - Arditi et al. 2024 (NeurIPS; 13 models up to 72B; code repo).
   - Kantamneni et al. 2025 (ICML 2025; SAEs don't consistently beat baselines in probing).
   - Transformer Explainer (AAAI 2025, CHI 2026; live GPT-2 in the browser).
   - Karpathy *Zero to Hero* (micrograd; "Let's build GPT") and *Deep Dive into LLMs like ChatGPT* (about 3.5 h, Feb 2025).
4. **Community and venues.** Mech interp workshop editions (ICML 2024, NeurIPS 2025, ICML 2026; the 2026 deadline has passed); SPAR (Fall 2026 cycle closed 18 Aug); MATS stream (historic ~12 h, max 20 task); Apart/itch.io mech interp hackathon 4 (June 2026) using an interpretability Discord.

## Cited from memory (labelled "classic" in the file)
Zoom In (2020); *A Mathematical Framework for Transformer Circuits* (2021, URL from memory); Toy Models of Superposition (2022); IOI (Wang et al. 2022); grokking progress measures (Nanda et al. 2023); ACDC (Conmy et al. 2023); Heimersheim & Nanda 2024; Makelov et al. (interpretability illusion); Towards/Scaling Monosemanticity; RepE (Zou et al. 2023); activation addition (Turner et al. 2023); Engels et al. 2024 (non-linear features); *Mathematics for Machine Learning* (URL from memory); 3B1B *Essence of Linear Algebra*; the Anthropic blog's arithmetic example (model describes the carry algorithm but computes differently internally; high confidence, not re-verified).

## Open uncertainties
- ARENA Chapter 0 section numbering, and which TransformerLens version ARENA currently pins (not confirmed; flagged "to verify").
- Whether the TransformerLens README quick-start in 3.x uses `HookedTransformer` or `TransformerBridge`. The session-9 instruction is written generically ("follow the README quick-start").
- The exact title and URL of the GDM team's 2025 "negative results for SAEs" update. I gave a search query instead of a URL.
- Current SPAR/MATS deadlines and application tasks for 2027, and 2027 workshop calls.
- The Karpathy *Deep Dive* "pretraining part ≈ first hour" is an approximation, not a verified timestamp.
- Time estimates for ARENA sections ("1–2 day full-time units, ×1.5–2 part-time") are my estimates, not ARENA's stated figures.
- The hour totals are rough orders of magnitude, as the skill requires.
