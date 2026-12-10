**In short**
- **Where you are:** about **L1** on LLM internals. Ng's course gave you the ML basics, but not the transformer mechanism.
- **Target:** **L4** (grad-student level) by early December 2027.
- **The path:** 3 bridges, about 270 real hours: mechanism (Dec–Jan) → code and experiments (Jan–Jun) → literature and your own research (Jun–Dec).
- **Today (25 min):** sketch your guess of what happens inside the model, watch 15 min of 3Blue1Brown's transformer video, then correct your sketch.

---

### Where you are, and is this realistic?

I'm assuming you can read some Python but haven't used PyTorch, and that you want to *do and judge* interpretability work. If you only want to follow the researchers as a PM, stop at L3 plus the reading half of phase 3, which saves about 60 hours. The self-check at the end corrects my guess.

**Realism.** 6 h/week is about 310 hours a year on paper, about 270 after holidays. L3 by June 2027 is very likely if you code every week. *Early* L4 by December is a stretch but feasible: you'd critique papers, have reproduced a result and done one small project with practitioner feedback. For scale, Neel Nanda's guide budgets about a month of full-time work just for the basics, which is roughly your first six months.

### The ladder for LLM interpretability

| Level | What it looks like here | Example task |
|---|---|---|
| **L1** | An LLM predicts the next token. Interpretability means finding the *algorithm inside*, not judging outputs. | Explain why asking the model "why did you say that?" isn't interpretability. |
| **L2** | You know the steps: tokens → embeddings → layers of **attention** (moves information *between* positions) and **MLP blocks** (multi-layer perceptrons; process *within* a position), all adding to a shared **residual stream** → logits → softmax. Features are *directions*. **Superposition** explains messy neurons. **Induction heads** are the first worked circuit. | Explain how a model completes "Mr Dursley … Mr" → "Dursley". |
| **L3** | You build GPT-2 from scratch and use TransformerLens (the standard Python library for this work). You can run ablation, activation patching, logit attribution, probes and steering, and read the plots correctly. | Find GPT-2 small's induction heads and confirm them by ablation. |
| **L4** | You know the landmark papers *and where their methods fail*, weigh the live debates, reproduce results, and run a small original project with guidance. | Reproduce the "refusal direction" in a small open model and critique the paper. |
| **L5** | The community adopts your methods or findings. You review and mentor. | A workshop paper, or a tool others use. |

📍 **You: L1** (some L2 vocabulary) → 🎯 **L4**

### The year

| Phase | Dates | Hours | Bridge | Exit test (AI-free) |
|---|---|---|---|---|
| 1 | 7 Dec → 10 Jan | ~25 | **L1→L2** From chatbot to mechanism | Forward pass from memory, misconception quiz, induction head in 2 min |
| 2 | 11 Jan → 20 Jun 2027 | ~130 | **L2→L3** From diagrams to code | Your GPT-2 matches reference logits; find and ablate induction heads in 90 min |
| 3 | 21 Jun → 5 Dec 2027 | ~120 | **L3→L4** From notebooks to literature and own research | Blind paper critique vs real reviews; reproduction; reviewed research sprint |

Rhythm: 3 sessions of about 2 h per week, each starting with 10–15 min of flashcards, plus a 30-min AI-free quiz every 4th week.

---

### Your next bridge: L1 → L2, "From chatbot to mechanism"

**The shift.** You go from "it predicts the next word" (a black box) to a causal chain with named parts. You also go from "the model knows X" to "a *direction* inside represents X, and a *circuit* uses it".

**Threshold concepts** (the ideas that take a while to click):
1. **Attention moves information between positions; MLPs work within a position.** "Attention" sounds like "importance", which misleads.
2. **The residual stream is a shared workspace that every layer *adds* to.** It is not a pipeline. Everything in phase 2 builds on this.
3. **There are more features than neurons (superposition).** That's why reading single neurons fails, and why the field invented sparse autoencoders.

**Resources** (verified this week)
- **Spine: 3Blue1Brown, *Deep Learning* chapters 5–7 (2024, free):** "Transformers, the tech behind LLMs", "Attention in transformers, step-by-step" and "How might LLMs store facts". Do one chapter per session. Pause before each reveal and predict, and don't rewatch: retrieve from memory instead. About 1.5 h of video, about 7 h of active work.
- **Transformer Explainer** (Georgia Tech, https://poloclub.github.io/transformer-explainer): a live GPT-2 in your browser. Type prompts from *your* product and watch the tokens, the attention and the temperature slider. Also use it to check your drawings. About 2 h.
- **Karpathy, "Deep Dive into LLMs like ChatGPT" (Feb 2025):** watch only the pretraining part, roughly the first hour. It connects the internals to the assistant you use daily. About 1.5 h.
- **Anthropic, "Tracing the thoughts of a large language model" (Mar 2025)** plus the three claims of Olah et al.'s "Zoom In" (2020). This is your first real interpretability evidence. The blog has a good non-example: when asked how it did a sum, the model *described* the school carry method, but the trace shows different internal paths. About 2 h.
- **Neuronpedia** with Google DeepMind's **Gemma Scope 2** (released Dec 2025). Look up features related to your product's domain and try steering one. About 1.5 h.
- **Olsson et al. 2022, "In-context Learning and Induction Heads":** read only the opening sections in this phase. About 1 h.

**Project (from your job).** Give a 10-minute lunch-and-learn for your product team: "What happens inside the model when a user types a prompt". Use your own diagram, one Neuronpedia demo and the self-explanation non-example. Record it. The questions you can't answer become your first phase-2 flashcards.

**The next 10 days**
- **Thu 10 Dec:** finish chapter 5. Try your own prompts in Transformer Explainer. Import the flashcard deck.
- **Sat 12 Dec:** the pretraining part of Karpathy's video. Then write a 5-line summary from memory and check it.
- **Tue 15 Dec:** chapter 6. Compute an attention softmax by hand.
- **Thu 17 Dec:** chapter 7. **Draw the whole forward pass from memory** and fix it against Transformer Explainer.
- **Sat 19 Dec:** an AI retrieval quiz (prompt in the file), then "Zoom In".

The remaining 7 sessions, through the 9 Jan exit test, are in the file and the calendar. The weeks around the holidays are lighter.

**Exit test, AI-free** (no notes, no assistant; answer key in the file):
1. Draw the forward pass in 10 minutes. You need at least 10 of the 12 required components in the right order.
2. Mark 8 true/false misconception statements, each with a one-line reason. You need at least 7/8.
3. Record a 2-minute explanation of an induction head that hits all 4 rubric points.
4. By hand: attention scores [2, 1, 0] → softmax weights, then the output for values [10, 0, −10].

**Traps.**
- *Infotainment:* don't start a new video until you've written down what you remember of the last one.
- *Anthropomorphic language:* rewrite "it thinks" as "which component moves what".
- *Jumping ahead:* no sparse autoencoders or attribution graphs before you can draw the forward pass.

---

### Later bridges (compact; recalibrate after each exit test)

**Phase 2: L2 → L3, "From diagrams to code"** (~130 h, details in file §4)
- **⚠ Prerequisite block (Jan, ~24 h; +20 h if Python is new):** PyTorch and `einops` (a tensor-reshaping library) from Chapter 0 of ARENA (Alignment Research Engineer Accelerator, the standard free curriculum), and Karpathy's *micrograd* lecture. It's a 3-hour bridge back to the backprop you learned from Ng. Add linear algebra from 3Blue1Brown's *Essence of Linear Algebra* plus selected exercises from Deisenroth et al., *Mathematics for Machine Learning* (free PDF).
- **Code:** Karpathy, "Let's build GPT" (Feb). Code along, then re-implement it from a blank file.
- **Spine: ARENA Chapter 1** (https://learn.arena.education/chapter1_transformer_interp/), free. Do it in this order: **1.1** Transformers from scratch (Mar) → **1.2** Intro to Mech Interp: TransformerLens, hooks, induction heads (Apr–May) → **1.4.1** the indirect-object-identification circuit with activation and path patching (May–Jun). Expect about 1.5–2× the full-time estimates.
- **Papers alongside:** Elhage et al. 2021, "A Mathematical Framework for Transformer Circuits"; the full induction-heads paper; Wang et al. 2022 (that indirect-object-identification circuit); Elhage et al. 2022, "Toy Models of Superposition".
- ⚠ **TransformerLens 3.0 (Apr 2026)** deprecated `HookedTransformer`, which most tutorials use. If a notebook breaks, install the version ARENA pins.
- **Exit test:** from a blank file, your GPT-2 matches the reference logits (≤1e-3). You find and ablate the induction heads in 90 minutes. Your patching plot matches ARENA's reference.

**Phase 3: L3 → L4, "From notebooks to the literature and your own experiments"** (~120 h, details in file §5)
- **Spine:** two reviews. Sharkey et al., "Open Problems in Mechanistic Interpretability" (Jan 2025), read whole. Barez et al., "Understanding AI from the Inside" (Nov 2026), used as a reference. Follow the path in Neel Nanda's "How To Become A Mechanistic Interpretability Researcher" (Sep 2025): basics → 1–5-day mini-projects → 1–2-week sprints.
- **Methods:** ARENA 1.3.1 (probes), 1.3.2 (steering) and 1.3.3 (sparse autoencoders). Try attribution graphs on Neuronpedia.
- **Literature matrix:** about 16 papers. The file lists them, from Olah et al. 2020 to the 2026 critiques of sparse autoencoders.
- **Debates to map:**
  - Sparse autoencoders vs plain linear probes (Kantamneni et al., ICML 2025).
  - Ambitious vs "pragmatic" interpretability (Nanda et al., Dec 2025, and its critics).
  - How to validate an explanation.
  - Whether features are linear.
- **Reproduce:** Arditi et al. 2024, "Refusal … Is Mediated by a Single Direction", in a small open chat model. Write your own code first; use their repo only to check.
- **Your research (from your product):** a 12–20 h sprint on a behaviour you see at work, such as sycophancy or answering in the wrong language. Start with simple baselines (prompting, probes) before fancier methods. Write it up with an executive summary.
- **Feedback:** post it on LessWrong, do an Apart Research hackathon, and watch the application cycles of SPAR (part-time, mentored) and MATS (ML Alignment & Theory Scholars).
- **Exit test:**
  - Review an unseen OpenReview submission in 2 h, without AI. You must independently raise at least 2 of the weaknesses the real reviewers raised.
  - Your reproduction shows both headline effects.
  - A practitioner judges your sprint's methods sound.

**After that, L4 → L5** takes years: a mentor, publishing, reviewing. Rebuild the plan in December 2027.

---

### Using AI without hollowing out the learning

Try for 25 minutes before you ask. Use AI to explain, quiz you and critique your work, not to write your exercise code. Keep AI code completion **off** during the ARENA exercises. The AI-free checkpoints are what tell you what *you* can do. The file (§7) has copy-paste tutor prompts: Socratic tutor, debugging coach, misconception hunter, paper-reading coach, and a sparring partner for the debates.

### Self-check: where do you really start? (10 min, no AI, no lookup)

1. **L1.** What does an LLM compute each time it produces a token, and what is mechanistic interpretability trying to find out?
2. **L2.** In order, what happens between your prompt and the next-token probabilities? Name at least 6 steps.
3. **L2.** Why can't researchers just read off what each neuron "means"?
4. **L3 (doing).** Write single-head causal self-attention in PyTorch from `x` (batch, seq, d_model) and `W_Q`, `W_K`, `W_V`.
5. **L3 (knowing).** Why can you split a token's final logit into contributions from each attention head?
6. **L4.** In activation patching, what do clean→corrupted and corrupted→clean patching each tell you?
7. **L4.** Name one serious critique of sparse autoencoders, with evidence.
8. **L5.** Which open problem would you work on, and what would your first experiment be?

**Scoring:** your level is the highest level where you got every item right; review anything you missed below it first. Answer key in the file (§0).
- **Only item 1, or nothing:** follow this plan as written.
- **Items 1–3:** take only the phase-1 exit test this week. If you pass, start phase 2 on 14 Dec and give the 4 saved weeks to phase 3.
- **One of items 4 and 5:** start phase 2 and spend the extra time on the side you missed.
- **Items 1–5:** start phase 3 in January. That changes the plan, so tell me and I'll rebuild it.
- **Items 6–7 too:** you need a mentor and a project, not a curriculum.
- **Item 8:** for December 2027.

---

**Files**
- `llm-interpretability-roadmap.md`: the full plan, with all 12 phase-1 sessions, the answer keys, the paper list, the debate map, the exit-test rubrics and the AI prompts.
- `bridge1_anki.txt`: 32 flashcards. Import them into Anki and use its FSRS spacing scheduler.
- `bridge1_schedule.ics` and `bridge1_schedule.md`: the phase-1 sessions with short review slots, for your calendar. Events are set to 19:00; drag them to suit you.

I checked the spines, the 2025–26 items and the dates with web searches today. Classic papers are cited from memory and labelled that way in the file. My view of late-2026 news may be incomplete, so check the newest debates on arXiv when you reach phase 3.
