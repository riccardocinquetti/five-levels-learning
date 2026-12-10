# Grad-student level in mechanistic interpretability in 12 months: where you are and the path

> **In short**
> - **Where you are:** about **L1** for LLM internals. You use LLMs daily but don't know what's inside. Andrew Ng's course is a real head start, though: you already know what gradient descent and a neural network are.
> - **Where you're going:** **early L4** by **mid-December 2027**. That means reading and critiquing current interpretability papers, reproducing a published result, and running a 2-week research project with guidance. 12 months × 6 h is about **300 hours**. That's tight but realistic, as long as you write code every week.
> - **Next bridge:** L1 → L2, "from user to mechanism". 4 weeks, ~24 h, finished by 5 Jan. The spine is 3Blue1Brown's three transformer videos.
> - **Today (25 min):** answer self-check items 1–3 below closed-book, then open one feature on Neuronpedia (details at the end).

The full plan (every bridge, month by month, exit tests with answer keys, prompts) is in **`mech-interp-roadmap.md`**.

---

## Where you are (assumed, so check it in 10 minutes)

I'm placing you at **L1**: you said you don't understand how LLMs work inside, and Ng's course stops before transformers. I'm assuming both "knowing" and "doing" are at L1. **Doing (code and experiments) will lag**, so it gets weekly time from week 3.

**Self-check.** Closed-book, one or two sentences each:
1. *(L1)* What does an LLM compute when it writes the next word, and why can't its own engineers just read off *how* it does it?
2. *(L2)* Sketch the path of one token through a transformer. What does attention do, and what do the MLP (multilayer perceptron) blocks do?
3. *(L2)* What is "superposition", and why does it make single neurons hard to interpret?
4. *(L3)* Write single-head causal self-attention in NumPy or PyTorch, with tensor shapes.
5. *(L3)* How would you find an induction head in a small model? Say what input, what score, and which two heads compose.
6. *(L3)* Set up an activation-patching experiment: clean vs corrupted prompt, what you patch, which metric.
7. *(L4)* Give two concrete criticisms of sparse autoencoders (SAEs) and one alternative method.
8. *(L4)* Summarise a 2025–26 interpretability paper: its claim, its evidence and its weakest point.

**Scoring:**
- Item 1 shaky → start the L1→L2 bridge below from session 1 (my expectation).
- Items 1–3 solid → you're **L2**: do only weeks 3–4 of that bridge, then start L2→L3 early.
- Items 4–6 solid → you're **L3**: start at L3→L4 in January, and ask me to rebuild the plan, because it gains a second research sprint.
- Items 7–8 solid → this plan is wrong for you.

## The ladder for mechanistic interpretability

| Level | What it looks like here | Example task |
|---|---|---|
| **L1** Intuition | An LLM is *trained*, not programmed, to predict the next token. Interpretability reverse-engineers what it learned, like decompiling a program nobody wrote. | Explain why asking the chatbot "how did you get that?" doesn't reveal how it got it. |
| **L2** Mental model | Tokens → embeddings → **residual stream** → attention (moves information *between* positions) and MLPs (process each position) → output probabilities. Vocabulary: feature, circuit, superposition, steering, attribution graph. | Explain why Anthropic's 2024 "Golden Gate Claude" demo worked, and what it does *not* prove. |
| **L3** Formal model | You implement a transformer in PyTorch and dissect it with hooks: QK/OV (query-key / output-value) circuits, logit lens, ablation, activation patching. | Find and verify the induction heads in a 2-layer model, starting from a blank notebook. |
| **L4** Specialist | You know the 2023–26 literature (SAEs, transcoders, attribution graphs, probes, steering) and its debates. You reproduce results and run projects with guidance. | Replicate the "refusal direction" result on a small open model and critique it. |
| **L5** Frontier | Your methods or findings get adopted; you pick which open problems matter. | A paper the field builds on. |

📍 **You: L1** → 🎯 **Target: early L4, Dec 2027**

## The path: your year

| When | Bridge | What changes |
|---|---|---|
| 10 Dec – 5 Jan (~24 h) | L1 → L2 | From LLM user to a mechanism with named parts |
| 7 Jan – 29 Jun 2027 (~140 h) | L2 → L3 | Build a transformer in code, then dissect it with causal experiments |
| 1 Jul – 14 Dec 2027 (~135 h) | L3 → L4 | From tutorials to the live literature, your own replications and a research sprint |

**What "grad-student level" honestly means at 6 h/week:** a strong first-year PhD student or research-programme applicant *in this sub-field*. Independent publishable research comes later. For scale, full-time programmes like MATS (ML Alignment & Theory Scholars) run about three months, and people join them already at L3.

**Choices that come from your profile:**
- We **skip classical ML** entirely. You'll only refresh backprop, in code.
- Every mini-project ends in a **1-page research memo shaped like a PRD** (product requirements document): question, hypothesis, metric, baseline, kill criterion. That plays to your strengths.
- Your main replication targets something you already care about at work: **refusals vs over-refusals**.
- Your "teach it" checks are short talks to your engineering team.

---

## Next bridge: L1 → L2, "from user to mechanism"

**The shift.** You stop seeing the LLM as a product with behaviours. You start seeing a machine whose layers all read from and write to one shared stream of vectors. "The model thinks…" becomes "this head moves information from here to there".

**Threshold concepts** (the ideas that unlock this level):
1. **The residual stream is a shared workspace, not a pipeline.** Each layer *adds* to it instead of replacing it.
2. **Meaning is geometry.** Concepts are *directions* in a high-dimensional space, not database rows and not single neurons.
3. **Behaviour ≠ mechanism.** The model's explanation of itself is generated text. In Anthropic's 2025 study, the model *described* school-style "carry the one" addition while internally using parallel approximate and exact pathways. This is why interpretability is different from evals, and it's the idea most relevant to your PM work.

**Resources** (checked by web search today):
- **Spine:** 3Blue1Brown, *Deep Learning* chapters 5–7: "But what is a GPT?", "Attention in transformers", "How might LLMs store facts" (2024, free, https://www.3blue1brown.com/topics/neural-networks). Do one chapter per session. Pause and predict before each reveal, then draw the pipeline from memory. ~6 h including that active work.
- **Training pipeline:** Andrej Karpathy, *Deep Dive into LLMs like ChatGPT* (Feb 2025, YouTube, ~3.5 h, free). Part 1 covers pretraining; part 2 covers post-training and hallucinations.
- **First look inside:** Anthropic's accessible posts "Mapping the Mind of a Large Language Model" (2024) and "Tracing the thoughts of a large language model" (2025), on anthropic.com/research. Pair them with **Neuronpedia** (https://www.neuronpedia.org), where you can browse features and build attribution graphs in the browser.
- **Doing warm-up:** Karpathy's *Neural Networks: Zero to Hero*, lecture 1 "micrograd" (https://karpathy.ai/zero-to-hero.html). It's your Ng-course backprop again, this time in Python.
- **Flashcards:** a 25-card starter deck (`bridge1-anki.txt`). Import it into Anki with the FSRS (Free Spaced Repetition Scheduler) setting and spend 10 min/day on it.

**This week** (Tue/Thu 90 min, Sat 150 min; all 12 sessions are in `bridge1-schedule.ics`):
- **Thu 10 Dec:** prequestions → "But what is a GPT?" → draw the forward pass from memory and compare.
- **Sat 12 Dec:** "Attention" → write what queries, keys and values do in your own words → Deep Dive part 1.
- **Tue 15 Dec:** "How might LLMs store facts" → import the deck and add 5 cards of your own.

Week 2: the Anthropic posts and Neuronpedia. **Week 3: a prerequisite diagnostic** (Python/NumPy, a little linear algebra, softmax/cross-entropy by hand). If you took the original Octave version of Ng's course, Python is probably your real gap; the file has the catch-up route (+~20 h). Then you explain it all to a colleague. Week 4: micrograd and the exit test.

**Exit test, 5 Jan, AI-free and closed-book.** The answer key is in the file. Pass = all four:
1. Draw the full forward pass, with attention and MLPs *adding* to the residual stream.
2. Score ≥8/10 on the quiz.
3. Get 6/6 on the true/false misconception statements.
4. Give a 3-minute recorded explanation of "what interpretability is and why a PM should care" that scores 4/4 on the rubric.

**Traps:**
- *Infotainment.* One more video instead of recall. Draw first, watch later.
- *Meeting-level fluency.* It's L2, but your goal needs code, so don't stay here past January.

---

## After that (concrete, but recalibrated at each exit test)

**L2 → L3, Jan–Jun 2027: "build it, then dissect it."**
- **Spine:** **ARENA** (Alignment Research Engineer Accelerator), Chapter 1 "Transformer Interpretability", free at https://learn.arena.education. Do 1.1 (a transformer from scratch), then 1.2 (intro to interpretability with TransformerLens and induction heads), then 1.4.1 (the indirect-object-identification, or IOI, circuit).
- **Warm-up (January):** Karpathy's "Let's build GPT" from the same Zero to Hero series. Code along, then rebuild it from a blank file.
- **One paper a month, read in three passes:**
  - Elhage et al. (2021), *A Mathematical Framework for Transformer Circuits*
  - Olsson et al. (2022), *In-context Learning and Induction Heads*
  - the "logit lens" post (nostalgebraist, 2020)
  - Wang et al. (2022), the IOI paper (arXiv 2211.00593)
  - Heimersheim & Nanda (2024) on activation patching
- **Exit test (AI-free):**
  - From a blank file, implement GPT-2 small so that it passes ARENA's tests.
  - Find the same induction heads as ARENA's reference.
  - Use activation patching to recover the name-mover heads reported in the IOI paper.
  - Score ≥80% on 8 written questions.
- **Version trap:** TransformerLens 3.0 (April 2026) deprecated the `HookedTransformer` class that older tutorials use. Stick to the environment ARENA specifies.

**L3 → L4, Jul–Dec 2027: "from tutorials to the literature."**
- **Spine, two parts:**
  - *Map:* Sharkey et al. (2025), "Open Problems in Mechanistic Interpretability" (https://arxiv.org/abs/2501.16496).
  - *Method:* Neel Nanda's guide "How To Become A Mechanistic Interpretability Researcher" (updated Sep 2025, on LessWrong). It takes you from 1–5-day mini-projects to 1–2-week research sprints.
- **Month by month:**
  - **Jul, features and SAEs:** *Toy Models of Superposition* (2022), *Towards Monosemanticity* (2023) and *Scaling Monosemanticity* (2024); ARENA 1.3.3; Google DeepMind's Gemma Scope 2 (Dec 2025).
  - **Aug, probes and steering:** replicate Arditi et al. (2024), *Refusal in Language Models Is Mediated by a Single Direction*. Measure both harmful-prompt refusals and over-refusals of benign prompts, which is your product angle.
  - **Sep, attribution graphs:** Anthropic's *Circuit Tracing* and *On the Biology of a Large Language Model* (2025), with their open-source circuit-tracer tool.
  - **Oct, the live debate:** are SAEs the right unit of analysis? Read DeepMind's March 2025 negative results, a Feb 2026 preprint testing SAEs against random baselines, and Anthropic's natural-language autoencoders (May 2026). Then write a 2,000-word mini-review.
  - **Nov:** a 2-week research sprint, written up publicly.
- **Exit test:**
  - AI-free: critique an unseen 2026 paper in 90 minutes, and choose the right method for 3 scenarios.
  - Judged by others: a public reproduction repo, the mini-review, and your sprint write-up. A practitioner has to review them.
- **People:** the MATS Mechanistic Interpretability Hub (https://matsprogram.org/mechinterp) lists community spaces, including an open-source interpretability Slack. In December 2027 you decide on next steps. For calibration on timing, applications for MATS's Winter 2027 cohort closed on 6 Sep 2026.

## Using AI without fooling yourself

- **Do:** upload the exact chapter or paper you're on and have the AI quiz you, Socratic-style. Neel Nanda's guide also recommends heavy use of LLMs for learning.
- **Don't:** use AI code completion in ARENA or in any exit test. It quietly kills the "doing" axis.
- **Rule:** try for 20 minutes → ask for a hint (no code) → read the solution → re-implement from a blank file next session.
- **Paste this when stuck on code:**
  > *"Here's my ARENA code and the error. Don't write or fix code. Ask me one question that helps me find the bug; if I'm still stuck, name the concept or tensor shape I'm getting wrong."*
- **Check yourself:** on the last Saturday of each month, do a 30-minute AI-free quiz.

## First step today (25 min)

1. **10 min:** answer self-check items 1–3 on paper. Add three prequestions:
   - What happens between pressing Enter and the first word appearing?
   - Where is "Paris is the capital of France" stored?
   - Could anyone point to the part of a model that refuses?

   Keep the page; you'll grade it on 5 Jan.
2. **15 min:** on Neuronpedia, search for a concept from your product's domain and open one feature. Look at its strongest *and* weakest activating examples. Then write down: *"What would I need to see before trusting that this feature means what its label says?"* That question is the whole road from L2 to L4.

---

**Files:**
- `mech-interp-roadmap.md`: the full plan.
- `bridge1-anki.txt`: the flashcards, with their readable source `bridge1-flashcards.md`.
- `bridge1-schedule.ics` and `bridge1-schedule.md`: the 12 sessions plus short spaced reviews. Move the Saturday block to your preferred time.

*Verification: I checked the recent and versioned items (ARENA, the videos, Nanda's guide, Open Problems, Gemma Scope 2, circuit-tracer, TransformerLens 3.0, the SAE critiques, natural-language autoencoders, MATS dates) by web search on 9 Dec 2026. Classic papers are cited from memory and marked as such in the file. The frontier moves monthly. After your 5 Jan exit test, tell me how it went and I'll recalibrate.*
