# Notes: roadmap-llm-interpretability-en (without_skill)

## Tools used
- **WebSearch** (~28 queries) to check resources and dates current as of 2026-12-09. My knowledge cutoff is mid-2026, so recent changes needed checking.
- **WebFetch**: one attempt (LessWrong ARENA 8.0 impact report). It **failed** because the sandbox network policy blocks lesswrong.com. Everything below rests on search-result snippets, not full-page reads.
- The WebSearch budget ran out partway through. The last three verification queries did not run: the arXiv IDs for the transcoders paper, Othello linear representations, and GPT-2 greater-than. Those papers are cited **by title only**, with no links.
- **Bash/Write**: to create the output folder and files. Nothing under /home/user/five-levels-learning was read or used.

## Verified via search (snippet-level)
- Neel Nanda, "How To Become A Mechanistic Interpretability Researcher": last updated 2 Sep 2025. Structure is a basics month, then 1–5 day mini-projects, then 1–2 week sprints. It recommends against months of paper reading before coding and suggests heavy LLM use.
- ARENA:
  - In the ARENA_3.0 README, only Chapter 1 sets 1.1 and 1.2 are core.
  - 2026 additions: linear probes (Geometry of Truth replication), activation oracles, attribution graphs (built from scratch).
  - ARENA 8.0 ran 25 May – 26 Jun 2026. ARENA 9.0 ran Oct–Nov 2026. The ARENA 10.0 deadline was 6 Dec 2026.
  - The bootcamp is 4–5 weeks full-time in London, with housing, food and travel help but no stipend.
- Anthropic open-sourced circuit-tracer on 29 May 2025, with a Neuronpedia frontend; PyPI package exists.
- Gemma Scope 2 (19 Dec 2025): SAEs and transcoders on every layer of all Gemma 3 sizes (270M–27B), with a Neuronpedia demo.
- "A Pragmatic Vision for Interpretability" (Nanda et al., early Dec 2025): the GDM pivot. Nanda has also said SAEs haven't lived up to expectations.
- TransformerLens 3.0 (17 Apr 2026): TransformerBridge is recommended and HookedTransformer is deprecated but works via a compatibility layer. Weight processing is opt-in via `enable_compatibility_mode()`.
- Activation Oracles: arXiv 2512.15674, ICML 2026 oral. Follow-up is arXiv 2606.02609.
- Transformer Circuits 2026 items: May, June and October updates; the October one introduced the J++ lens.
- arXiv IDs confirmed:
  - 2404.15255 (activation patching guide)
  - 2502.16681 (Are SAEs Useful?)
  - 2503.10965 (Auditing hidden objectives)
  - 2501.16496 (Open Problems)
  - 2407.14561 (NNsight/NDIF)
- MATS:
  - Summer 2026 general deadline was 18 Jan 2026.
  - Winter 2027 Stage 1 closed 6 Sep (2026); the program runs 19 Jan – 10 Apr, 12 weeks, Berkeley/London.
  - No Summer 2027 round was found.
  - Neel's stream historically used a ~12h (max 20h) research work task.
- SPAR: part-time, 5–20 h/week, 3 months, open to professionals, no research experience required. Spring 2026 deadline was 14 Jan 2026; Fall 2025 deadline was 20 Aug 2025. No Spring/Fall 2027 info was found.
- BlueDot Technical AI Safety: a 30-hour course including mech interp. bluedot.org/courses/arena exists, but I could not confirm its format; the response says so.
- 3Blue1Brown chapter 7 "How might LLMs store facts" (Aug 2024). Karpathy nanochat (13 Oct 2025); nanoGPT is described as deprecated.

## From my own knowledge, not re-verified this session
- Transformer-circuits.pub URLs for Framework, Toy Models, Towards Monosemanticity, Scaling Monosemanticity and Biology. I'm highly confident in these; the methods URL was verified.
- Papers cited by title, without links: IOI (Wang et al. 2022), Induction heads (Olsson 2022), Grokking (Nanda 2023), Geometry of Truth, Othello-GPT (Li 2022 and the Nanda follow-up), tuned lens, Sparse Feature Circuits, Transcoders (Dunefsky 2024), ActAdd (Turner 2023), Refusal direction (Arditi 2024), Greater-than (Hanna 2023).
- That Neel Nanda has a YouTube walkthrough of the Framework paper.
- That ARENA has superposition/SAE, steering/function-vector and IOI exercise sets in the current version. I named them by topic rather than by number because the numbering has changed between versions.
- Kaggle Learn Python course. Compute cost estimate ($10–50/month). The claim that Colab free tier is enough for GPT-2 small work.
- SAELens as a current tool.

## Design decisions
- **Hour budget:** 6 h × 52 = 312 h. The plan allocates 36+36+60+60+96 = 288 h plus 24 h of buffer.
- **The ladder:** I defined my own 0–5 ladder because none was specified. The user is placed at rung 1, with a self-check to refine that, since I can't ask follow-up questions.
- **Unknowns about the user:** Python skill and which version of Ng's course they took (Octave or Python). The self-check plus an explicit "+3–4 weeks" branch handles both.
- **Honest calibration:** "grad-student level" is defined operationally. The response notes that research taste and breadth take longer than a year, and that MATS and in-person ARENA require leave from work.
- **Emphasis on the 2025–26 field shift:** pragmatic interp, SAE skepticism, attribution graphs, and baselines, so the user doesn't learn a 2023-era picture of the field.

## Open uncertainties
- Exact current ARENA hosting URL. I linked the GitHub repo, which I verified exists.
- Whether ARENA notebooks are pinned to TransformerLens 2.x. The response tells the user to follow each tutorial's pinned versions.
- 2027 dates for SPAR and MATS; the response tells the user to check.
- The canonical GitHub location of circuit-tracer. I didn't link GitHub; I linked the Anthropic post and PyPI instead.
- GPU requirements for running circuit-tracer locally on Gemma 2 2B / Gemma 3 1B. Neuronpedia's browser UI is offered as the no-GPU path.
