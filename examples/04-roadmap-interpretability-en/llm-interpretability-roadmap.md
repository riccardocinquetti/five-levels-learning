# LLM mechanistic interpretability: 5-level roadmap
*For you (product manager, Andrew Ng's ML course, daily LLM user) · created 9 December 2026 · resources checked 9 December 2026 by web search (labels in §9)*

> **In short**
> You are about **L1** on LLM internals and aiming for **L4** (grad-student level) by early December 2027.
> The path has 3 bridges and about 270 usable hours at 6 h/week: mechanism (Dec–Jan) → code and experiments (Jan–Jun) → literature and your own research (Jun–Dec).
> Next bridge spine: **3Blue1Brown, *Deep Learning* chapters 5–7**.
> **Today (25 min):** write down your guess of what happens inside the model, watch 15 min of chapter 5, then correct your guess.

---

## 0. Profile

- **Current level: L1, with some L2 vocabulary** (assumed from what you told me). You use LLMs every day and know classic ML from Ng's course: cost functions, gradient descent, logistic regression and a first neural network trained with backprop. You said you don't understand how LLMs work inside, so the transformer mechanism (the L2 picture) is not there yet. If I'm off, use the self-check below.
- **Target level: L4.** In this field that means: you read and critique current papers, know where the standard methods fail, have reproduced a published result, and have run a small original project with feedback from practitioners.
- **Purpose (assumed, since you didn't say):** being able to *do* and *judge* interpretability work, for example to move toward interpretability or AI-safety work, or to PM products built on it. If you only want to be the PM who can talk to interpretability researchers, L3 plus the reading half of Bridge 3 is enough. That cuts about 60 hours.
- **Time:** 6 h/week for about 52 weeks, roughly 310 hours on paper. Holidays, crunch weeks and illness typically take 10–15%, so plan on **about 270 hours**. **Language:** English (the whole field works in English). **Budget:** everything in the spine is free. A paid notebook GPU tier for a few months in Bridge 3 is optional (check current prices).
- **Profile shape:** Knowing **L1 (partial L2)** / Doing **L1** (assumed: you can read some Python but haven't written PyTorch). Interpretability is an empirical, code-first field, so the *doing* axis caps everything else from Bridge 2 on.
- **What this changes in the plan:**
  - *Skipped:* generic ML courses (fast.ai, Ng's Deep Learning Specialization). You have the training half of the story. You only get a 3-hour backprop refresher (Karpathy's micrograd) in Bridge 2.
  - *Added:* a ⚠ prerequisite block in Bridge 2 (Python/PyTorch, linear algebra), with hours. If Ng's course was the old Octave version and you have never written Python, add about 20 h there. Session 9 of Bridge 1 tells you which case you're in.
  - *From your job:* the Bridge 1 project is a talk to your product team. The Bridge 3 research question comes from a behaviour you see in your product every day (sycophancy, refusals, answering in the wrong language, verbosity). The "pragmatic interpretability" style now promoted by Google DeepMind's team (§5) frames research as a North Star goal plus a proxy task, which is close to how you already write specs.
- **Is L4 in a year realistic?** L3 by June 2027 is very likely if you write code every week. *Early* L4 by December 2027 (critique, reproduce, one mentored mini-project) is a stretch but feasible. Full grad-student research speed comes from hours: Neel Nanda's guide budgets about a month of *full-time* work just to "learn the ropes", which is roughly your first six months. Recalibrate after each bridge.

### Self-check (8 items, about 10 minutes, no AI, no looking things up)

1. **L1.** In one or two sentences: what does an LLM compute each time it produces a token, and what is mechanistic interpretability trying to find out?
2. **L2.** In order, what happens between your prompt and the next-token probabilities? Name at least 6 steps or components.
3. **L2.** Why can't researchers just read off what each neuron "means"?
4. **L3 (doing).** In PyTorch, write single-head causal self-attention: input `x` of shape `(batch, seq, d_model)` plus matrices `W_Q`, `W_K`, `W_V` of shape `(d_model, d_head)`; output of shape `(batch, seq, d_head)`.
5. **L3 (knowing).** Why does the residual-stream view let you split the final logit of a token into a sum of contributions from each attention head ("direct logit attribution")?
6. **L4.** In activation patching, what is the difference between patching *clean* activations into a *corrupted* run and the reverse? What can each one tell you?
7. **L4.** Name one serious critique of sparse autoencoders (SAEs) as an interpretability tool, and one piece of evidence for it.
8. **L5.** Which open problem in mechanistic interpretability would you work on, why is it tractable now, and what would your first experiment be?

**Scoring.** Your level is the highest level where you got *every* item right. If you missed an item below that level, review it first.
- Only item 1, or nothing → **L1**: start Bridge 1 (§3) as written.
- Items 1–3 → **L2**: this week, take only Bridge 1's exit test (session 12). If you pass, start Bridge 2 on 14 December and add the 4 saved weeks to Bridge 3.
- Item 4 right but 5 wrong, or 5 right but 4 wrong → **L2 with a jagged profile**: start Bridge 2. Put the extra time into the side you missed: the prerequisite block for item 4, the *Mathematical Framework* reading for item 5.
- Items 1–5 → **L3**: start Bridge 3 (§5) in January. That changes the plan: more research sprints, and SPAR/MATS applications in your first cycle. Tell me and I'll rebuild it.
- Items 6–7 as well → you're near **L4**. A curriculum is the wrong tool; you need a mentor and a project (§6).
- Item 8 is for the end of the year. Nobody is expected to answer it now.

**Answer key.**
1. A probability distribution over the next token, given all previous tokens (one token is sampled, appended, and the loop repeats). Mechanistic interpretability tries to reverse-engineer the *internal computation* (features and circuits) that produces a behaviour, and to check that account by intervening on the internals.
2. Tokenize → token IDs → embedding vectors (plus position information) → residual stream → N layers, each an attention block then an MLP block, each *adding* its output to the residual stream → final normalization → unembedding → logits → softmax → sample.
3. Neurons are typically **polysemantic** (they respond to several unrelated things). The leading explanation is **superposition**: the model represents more features than it has neurons by using directions that mix many neurons.
4. One correct version:
   ```python
   def causal_attn(x, W_Q, W_K, W_V):
       q, k, v = x @ W_Q, x @ W_K, x @ W_V                     # (b, s, d_head)
       scores = q @ k.transpose(-1, -2) / q.shape[-1] ** 0.5   # (b, s, s)
       s = x.shape[1]
       mask = torch.triu(torch.ones(s, s, dtype=torch.bool, device=x.device), diagonal=1)
       scores = scores.masked_fill(mask, float("-inf"))        # no attending to the future
       return scores.softmax(dim=-1) @ v                       # (b, s, d_head)
   ```
5. Every component adds its output to the residual stream. The unembedding is linear, and the final LayerNorm is treated as approximately linear by freezing its scale. So the logit for a token is a sum of terms: each component's output dotted with that token's unembedding direction.
6. Clean → corrupted ("denoising"): if restoring one activation brings the behaviour back, that activation is *sufficient* (together with the rest of the corrupted run) to carry the key information. Corrupted → clean ("noising"): if it breaks the behaviour, the activation is *necessary*. The two can disagree because of redundancy (backup heads) and AND/OR structure. Key reference: Heimersheim & Nanda (2024).
7. Any one of these, with evidence: SAEs underperform simple linear probes on practical probing tasks (Kantamneni et al., ICML 2025; GDM interpretability team update, 2025); randomly initialised baselines come close to trained SAEs on several standard metrics (*Sanity Checks for Sparse Autoencoders*, arXiv 2602.14111, 2026); reconstruction error leaves unexplained "dark matter"; feature splitting and absorption mean the features are not canonical units (see the Oct 2026 critical survey, arXiv 2610.20139).
8. Open-ended. A solid answer names a specific problem (for example from Sharkey et al. 2025), says why now (tools, models, data), and gives a first experiment with a prediction that could fail.

---

## 1. The ladder for LLM mechanistic interpretability

| Level | What it looks like here | You can… | Example task |
|---|---|---|---|
| **L1** Intuition | An LLM predicts the next token from patterns learned in huge amounts of text. Interpretability means opening the black box to find the *algorithm* inside, instead of judging only by outputs. | Say what an LLM computes and why looking inside matters (trust, safety, debugging). | Explain to a colleague why asking the model "why did you say that?" is *not* interpretability. |
| **L2** Mental model | Text → tokens → embeddings → layers of **attention** (moves information *between* positions) and **MLPs** (multi-layer perceptrons; process *within* a position), all writing into a shared **residual stream** → unembedding → softmax. Features are *directions*; **superposition** explains polysemantic neurons; **circuits** and **induction heads** are the first worked stories. | Draw and explain the forward pass. Tell a mechanistic finding from a behavioural one. | Explain how a model completes "Mr Dursley … Mr" with "Dursley" (an induction head). |
| **L3** Formal model | Implement GPT-2 from scratch. Use TransformerLens hooks and caches. Run logit lens, direct logit attribution, ablation and activation patching. Read QK/OV circuits as matrices. Train linear probes, steering vectors and a toy SAE. | Run the standard experiments on a small model and interpret the plots correctly. | Find GPT-2 small's induction heads and confirm them by ablation (ARENA 1.2; ARENA = Alignment Research Engineer Accelerator, a free curriculum, §4). |
| **L4** Specialist | You know the landmark papers *and the failure modes* of their methods: patching pitfalls, interpretability illusions, SAE limits, how faithful attribution graphs are. You can weigh the live debates and reproduce results. You run a small original project with guidance. | Critique a 2026 paper. Reproduce a result. Run a 12–20-hour research sprint and write it up. | Reproduce the "refusal direction" in a small open chat model and critique the paper's claims. |
| **L5** Frontier | New methods or findings the community adopts. You set an agenda, review for workshops, mentor, and can teach all five levels. | Publish, review, build tools others use. | A workshop paper or a widely used open-source interpretability tool. |

📍 **You are here: L1** (partial L2 vocabulary) → 🎯 **Target: L4** by about 5 December 2027.

---

## 2. The year at a glance

| Phase | Weeks · dates | Hours | Bridge | Spine | Exit test (AI-free) |
|---|---|---|---|---|---|
| 1 | 1–5 · 7 Dec 2026 → 10 Jan 2027 (holiday-light) | ~25 | **L1 → L2** From chatbot to mechanism | 3Blue1Brown *Deep Learning* ch. 5–7 | Forward pass drawn from memory; 8 misconceptions; induction head explained in 2 min; attention arithmetic by hand |
| 2 | 6–28 · 11 Jan → 20 Jun 2027 | ~130 | **L2 → L3** From diagrams to code | ARENA Chapter 1: 1.1 → 1.2 → 1.4.1 (after a prerequisite block) | Your GPT-2 matches reference logits; find and ablate induction heads in 90 min; patching plot matches the reference |
| 3 | 29–52 · 21 Jun → 5 Dec 2027 | ~120 | **L3 → L4** From notebooks to the literature and your own experiments | Sharkey et al. 2025 + Barez et al. 2026 reviews + a 15-paper matrix | Blind critique vs real OpenReview reviews; reproduction matches the paper; 12–20 h sprint judged sound by a practitioner |

**Weekly rhythm (all year):** 3 sessions of about 2 hours (for example Tue and Thu evenings plus Saturday). Each session starts with 10–15 minutes of Anki. The last session of every 4th week is a 30-minute **AI-free quiz**.

---

## 3. Bridge 1 in full: L1 → L2, "From chatbot to mechanism"

**The shift.** From "it predicts the next word" (a black box with a behaviour) to a **causal chain with named parts**: vectors flowing through a residual stream, read and written by attention and MLP blocks. A second shift: from "the model knows X" to "some internal *direction* represents X, and some *circuit* uses it".

**Threshold concepts.**
1. **Attention moves information between positions; MLPs work within a position.** This is troublesome because "attention" sounds like focus or importance. Once it clicks, every circuit diagram reads as "who copies what from where".
2. **The residual stream as a shared workspace.** Layers don't hand a result down a pipeline. Each one *adds* to a running sum. This is the idea that later makes direct logit attribution and patching possible.
3. **Features are directions, and there are more features than neurons (superposition).** This is troublesome because we expect one neuron = one concept. Once it clicks, you see why interpretability is hard and why SAEs were invented.

**Knowledge checklist.**
- [ ] Tokens and token IDs; why letter-counting ("strawberry") is hard for LLMs
- [ ] Embeddings: token → vector; similarity as direction
- [ ] ⚠ Refresher from Ng: next-token training with cross-entropy loss and gradient descent (concept only; no maths needed yet)
- [ ] Attention: queries, keys, values; the causal mask; multiple heads
- [ ] MLP blocks: per-position processing; the "MLPs store facts" hypothesis
- [ ] Residual stream: every block reads from it and adds to it
- [ ] Unembedding → logits → softmax → sampling; what temperature does and doesn't change
- [ ] Pretraining (base model) vs post-training (the assistant you use at work)
- [ ] The circuits programme: features, circuits, universality (Olah et al. 2020)
- [ ] Polysemanticity and superposition, in words
- [ ] Induction heads: the two-head circuit and why it matters for in-context learning
- [ ] Non-examples of mechanistic interpretability: the model's self-explanations; benchmarks and evals (they measure behaviour, not mechanism)
- [ ] ⚠ First contact with code: run a notebook that loads GPT-2 small (prepares Bridge 2)

**How to acquire it.**
1. **Prequestions** before each video: 3 written guesses in 3 minutes. Every session. *Why:* wrong guesses make the explanation that follows stick better (pretesting effect).
2. **Pause and predict** during 3Blue1Brown: stop before each reveal and say what comes next. *Why:* it turns watching into generating.
3. **Draw the forward pass from memory**, then compare with Transformer Explainer and fix it. Twice in this bridge. *Why:* retrieval plus dual coding (words and picture).
4. **Flashcards: term → its role in the mechanism**, not dictionary definitions (deck attached, FSRS scheduler). 10–15 min per session. *Why:* spacing and retrieval; the "role" framing stops vocabulary without mechanism.
5. **Poke real models:** temperature and attention in Transformer Explainer, features and steering on Neuronpedia. *Why:* manipulating variables builds causal models faster than reading.
6. **Teach it to your product team** (the project). *Why:* explaining one level down exposes the gaps you can't see while reading.

**Resources** (verified 9 Dec 2026 unless marked)
- **Spine: *Deep Learning* chapters 5–7, 3Blue1Brown (Grant Sanderson), 2024** · video + lesson pages · English with subtitles · free. Ch. 5 "Transformers, the tech behind LLMs" (search that title), ch. 6 "Attention in transformers, step-by-step" (https://www.3blue1brown.com/lessons/attention, 7 Apr 2024, about 26 min), ch. 7 "How might LLMs store facts" (https://www.3blue1brown.com/lessons/mlp, MLPs and the superposition idea). *Use:* one chapter per session with pause and predict; rewatch nothing, retrieve instead. *Time:* about 1.5 h of video → about 7 h of active work. *Optional refresher:* ch. 1–4 of the same series if backprop has faded.
- **Explain (interactive): Transformer Explainer**, Georgia Tech Polo Club (AAAI 2025 demo; CHI 2026 paper) · https://poloclub.github.io/transformer-explainer · free, runs a live GPT-2 in your browser. *Use:* type prompts from your own product; watch tokens, attention and the temperature slider; use it to check your forward-pass drawing. *Time:* about 2 h spread over sessions.
- **Explain (the product view): "Deep Dive into LLMs like ChatGPT"**, Andrej Karpathy (Feb 2025, about 3.5 h) · YouTube, search that title · free. *Use:* only the pretraining part, roughly the first hour (data, tokenization, neural-network input/output, inference, base model). It ties the internals to the assistant you use daily. *Time:* about 1.5 h.
- **Interpretability, first contact:** Anthropic, "Tracing the thoughts of a large language model" (27 Mar 2025) · https://www.anthropic.com/research/tracing-thoughts-language-model. *Use:* the rhyme-planning case (the model represents "rabbit" before writing the line; suppressing it changes the ending) and the mental-arithmetic case. *Time:* 1 h. Plus Olah et al., "Zoom In: An Introduction to Circuits" (Distill, 2020; *classic, cited from memory*): read the three claims (features, circuits, universality). *Time:* 45 min.
- **Practise: Neuronpedia** (https://www.neuronpedia.org) with the **Gemma Scope 2** demo. Google DeepMind released SAEs and transcoders for all Gemma 3 sizes on 19 Dec 2025 (https://deepmind.google/models/gemma/gemma-scope/). *Use:* search features related to your product's domain and try steering. *Time:* 1.5 h.
- **Induction heads:** Olsson et al., "In-context Learning and Induction Heads" (Anthropic, 2022) · https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html. *Use:* only the opening sections, up to the description of the two-head mechanism. The full paper is Bridge 2 material. *Time:* 1 h.
- **Feedback:** your team (the talk) plus the "misconception hunter" prompt (§7).

**Practice & project (from your job).** A **10-minute lunch-and-learn for your product team**: "What actually happens inside the model when a user types a prompt". Use your own hand-drawn forward-pass diagram, one Neuronpedia demo in your product's domain, and one non-example (the model's self-explanation of its arithmetic vs what Anthropic found inside). Record it. The questions you can't answer become your first Bridge 2 flashcards.

**Weekly plan** (also in `bridge1_schedule.ics`; review events follow each session at +1, +3, +7, +14 and +30 days)

| # | Date | Session (~110 min): predict → learn → generate → retrieve → feedback |
|---|---|---|
| 0 | Wed 9 Dec | **First step (25 min)**: see §8 |
| 1 | Thu 10 Dec | Prequestions → finish 3B1B ch. 5 (pause and predict) → Transformer Explainer: tokens and temperature on your own prompts → import the Anki deck |
| 2 | Sat 12 Dec | Karpathy *Deep Dive*, pretraining part → 5-line summary from memory → check it against the video |
| 3 | Tue 15 Dec | Prequestions → 3B1B ch. 6 attention → compute softmax and a weighted sum by hand (like exit-test item 4) → Transformer Explainer attention view |
| 4 | Thu 17 Dec | 3B1B ch. 7 MLPs and facts → **draw the whole forward pass from memory** → compare and fix |
| 5 | Sat 19 Dec | Retrieval quiz with AI (prompt in §7) → *Zoom In*: write each of the 3 claims in one sentence, plus one way it could be wrong |
| 6 | Tue 22 Dec | Anthropic "Tracing the thoughts": for each case, note the behaviour, the internal evidence and the intervention → write the non-example (self-explanation vs mechanism) |
| 7 | Sat 26 Dec | Induction heads (opening of Olsson et al.) → draw the two-head circuit → record a 2-minute explanation |
| 8 | Tue 29 Dec | Neuronpedia / Gemma Scope 2: 3 features from your product domain, one steering test → write up what a "feature" is and where its label came from |
| 9 | Sat 2 Jan | **Code taster**: free Google Colab, `pip install transformer_lens`, follow the README quick-start to load GPT-2 small, print the top-5 next tokens for a product prompt, plot one attention pattern → rate how Python felt (1–5) |
| 10 | Tue 5 Jan | Build the 10-minute team talk |
| 11 | Thu 7 Jan | Give or record the talk → log the questions you couldn't answer → misconception-hunter round 2 |
| 12 | Sat 9 Jan | **Exit test (AI-free)** → read one level up: the intro page of ARENA 1.1 → plan Bridge 2's prerequisite block from your session-9 rating |

**Exit test (boss fight), AI-free.** No notes, no AI. Pass = items 1–4 all met.
1. **Draw the forward pass from memory in 10 minutes.** Pass = at least 10 of these 12 in the right order: text, tokenizer, token IDs, embedding, position information, residual stream, attention block (with Q/K/V and causal mask), MLP block, "× N layers" with outputs *added* to the stream, final normalization, unembedding/logits, softmax and sampling.
2. **8 true/false statements in 5 minutes, each with a one-line reason.** Pass = at least 7/8.
   a) The model looks facts up in a database while it answers. b) In a GPT-style model, a position can attend only to itself and earlier positions. c) Most neurons in an LLM represent exactly one human-understandable concept. d) Raising the temperature changes the model's weights. e) Attention moves information between positions; MLPs process each position separately. f) When a chatbot explains how it reached an answer, the explanation is a reliable readout of its internal computation. g) Each token enters the layers as a vector, not as a single number. h) If a linear probe can decode a property from the activations, the model must be using that property.
   *Key:* a F, b T, c F, d F (it rescales the logits at sampling time), e T, f F (Anthropic's 2025 arithmetic case shows the stated method differs from the internal one), g T (the ID is looked up as an embedding vector), h F (decodable ≠ used; that needs an intervention).
3. **Record a 2-minute explanation of an induction head.** Score it against the rubric, or have a colleague or an AI grade the *transcript* after you've recorded it. Pass = all 4 points: (i) the pattern "…A B … A → B"; (ii) a previous-token head writes "the token before me was A" into each position; (iii) at the second A, the induction head's query matches the position whose previous token was A, so it attends to B; (iv) it copies B and boosts B's logit, which is a basic form of in-context learning.
4. **By hand:** attention scores [2, 1, 0] → softmax weights to 2 decimals, then the output for values [10, 0, −10]. *Key:* [0.67, 0.24, 0.09]; output ≈ 5.75.

**Traps.**
- *Infotainment.* LLM explainer videos are endless. Fix: no new video until you've retrieved the last one from memory.
- *Anthropomorphic language* ("it thinks", "it knows"). Fix: rewrite each such sentence as "which component moves or computes what".
- *Jumping to SAEs and attribution graphs* before you can draw the forward pass. Fix: Neuronpedia comes only in week 4, after the drawing.
- *Rewatching Ng's course out of nostalgia.* Fix: you only need the training story, and micrograd covers it in Bridge 2.

**Estimated time.** About 25 h including reviews, over 5 holiday-light weeks.

---

## 4. Bridge 2: L2 → L3, "From diagrams to code" (weeks 6–28, 11 Jan → 20 Jun 2027, ~130 h)

**The shift.** From a story you can tell to a model you can **build, run and intervene on**. "Attention looks at words" becomes matrices, hooks and causal experiments whose plots you can read.

**Threshold concepts.**
1. **The linear-algebra view of a transformer.** The residual stream is a vector space. Heads are low-rank **QK** ("where to look") and **OV** ("what to move") circuits. Reading and writing happen through dot products with directions.
2. **Correlation vs intervention.** A probe finding information is not the model *using* it. Ablation, patching and steering test use.
3. **Superposition, formally:** toy models where features outnumber dimensions, and the geometry that results.

**⚠ Prerequisite block (weeks 6–9, 11 Jan → 7 Feb, ~24 h; +20 h if Python is new to you).**
- Python fluency (functions, classes, comprehensions) and NumPy-style tensors. ARENA's entry bar is roughly "Python plus high-school maths" (from a secondary source).
- PyTorch tensors, broadcasting and `einops`: ARENA Chapter 0's prerequisite and fundamentals material (https://learn.arena.education). *Section numbering: check on the site.*
- Backprop refresher: Karpathy, "The spelled-out intro to neural networks and backpropagation: building micrograd", *Neural Networks: Zero to Hero* (https://karpathy.ai/zero-to-hero.html). This links straight to what Ng taught you. About 2.5 h video → 5 h.
- Linear algebra: 3Blue1Brown *Essence of Linear Algebra* (vectors, linear maps, matrix multiplication, dot products, change of basis; *classic*) plus selected exercises from Deisenroth, Faisal & Ong, *Mathematics for Machine Learning* (Cambridge UP 2020, free PDF at https://mml-book.github.io; *classic, from memory*): ch. 2–3 and the SVD part of ch. 4.
- Probability for this field: softmax, log-probabilities, cross-entropy, KL divergence (MML ch. 6, selectively).

**Spine: ARENA, Chapter 1 "Transformer Interpretability"** · https://learn.arena.education/chapter1_transformer_interp/ · materials on GitHub at https://github.com/ARENA-education/ARENA_materials · free · built on TransformerLens. Neel Nanda's guide recommends it as *the* starting tutorial. Sections are designed as 1–2 day *full-time* units; expect 1.5–2× that part-time.

| Weeks | Dates | What | Hours |
|---|---|---|---|
| 10–12 | 8 Feb → 28 Feb | Karpathy, "Let's build GPT: from scratch, in code, spelled out" (*Zero to Hero*). Code along, then **re-implement from a blank file** the next week. | ~18 |
| 13–17 | 1 Mar → 4 Apr | **ARENA 1.1 Transformers from scratch**: build GPT-2, load the pretrained weights, sample. | ~30 |
| 18–22 | 5 Apr → 9 May | **ARENA 1.2 Intro to Mech Interp**: TransformerLens, hooks, caches, direct logit attribution, ablation, induction heads. Read alongside: Elhage et al., "A Mathematical Framework for Transformer Circuits" (Anthropic 2021, https://transformer-circuits.pub/2021/framework/index.html; *classic*) and the full induction-heads paper. | ~30 |
| 23–26 | 10 May → 6 Jun | **ARENA 1.4.1 Indirect Object Identification (IOI)**: activation and path patching on GPT-2 small. Read Wang et al., "Interpretability in the Wild" (2022, ICLR 2023; *classic*) in three passes. | ~24 |
| 27–28 | 7 Jun → 20 Jun | Elhage et al., "Toy Models of Superposition" (Anthropic 2022; *classic*), the first sections and the phase diagrams. Then review and the **exit test**. | ~12 |

**Supporting.** The TransformerLens docs and 3.0 release notes (https://transformerlensorg.github.io/TransformerLens/content/news/release-3.0.html). ⚠ **TransformerLens 3.0 (17 Apr 2026)** made `TransformerBridge` the main interface and deprecated `HookedTransformer`, which most tutorials, ARENA included, were written for. It still works in 3.x. If a notebook breaks, install the version that ARENA's setup instructions pin rather than debugging the library.

**Practice & project.** A short public notebook or blog post: "Finding the induction heads in GPT-2 small, explained for product people". Writing for your audience is your edge, and posting it gets you feedback.

**Exit test, AI-free.** No AI and no ARENA solutions; only the official PyTorch/TransformerLens API reference.
1. From a blank file in 3 h or less: a GPT-2-small forward pass that loads the pretrained weights and **matches the reference logits** (max absolute difference ≤ 1e-3 on 3 prompts).
2. In 90 minutes: compute induction scores on repeated random tokens, list the top heads, ablate them and show that loss on the repeated half rises. Then check your head list against the ARENA 1.2 solutions.
3. On IOI prompts: a residual-stream activation-patching plot by layer and position that matches ARENA 1.4.1's reference plot.
4. On paper, 20 minutes: write the QK and OV circuit expressions with their shapes, and say what a strongly positive diagonal in an OV circuit means (copying). Key: ARENA 1.2 and the *Mathematical Framework*.
5. 10 mixed concept questions from your deck: at least 8/10.

**Traps.**
- *Tutorial hell.* Reading ARENA solutions after 2 minutes. Fix: 25 minutes of genuine attempt → a hint → the solution → re-implement from blank the next session.
- *AI writes your code.* Turn off AI code completion in Colab or your editor during exercises (§7).
- *Shape panic.* Write the expected tensor shape as a comment before every line.
- *Reading papers instead of coding.* Keep code hours ≥ 2× reading hours in this bridge.

---

## 5. Bridge 3: L3 → L4, "From notebooks to the literature and your own experiments" (weeks 29–52, 21 Jun → 5 Dec 2027, ~120 h)

**The shift.** From exercises with answer keys to questions with none. Methods stop being recipes and become tools with known failure modes. You move from one paper to the **live debates**, and from "what did they find?" to "how would we know if it's wrong?".

**Threshold concepts.**
1. **Validation and faithfulness.** An interpretation is a hypothesis. How do you know it is right and complete? (Patching pitfalls, interpretability illusions, replacement-model gaps.)
2. **What is the right unit of analysis?** Neurons → SAE latents → transcoders → parameter-level decompositions, and the linear representation hypothesis behind them.
3. **Research taste.** Choosing questions that are important *and* tractable, with simple baselines first.

**Spine: the field's two current maps, plus a literature matrix.**
- Sharkey et al., "Open Problems in Mechanistic Interpretability" (29 authors, Jan 2025) · https://arxiv.org/abs/2501.16496. Read it whole: methods and foundations, applications, socio-technical problems.
- Barez et al., "Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety" (arXiv, Nov 2026) · https://arxiv.org/abs/2611.08438. It is long (reported at about 180 pages), so use it as a reference: read the framework for evaluating mechanistic claims and the sections that match your project.
- Neel Nanda, "How To Become A Mechanistic Interpretability Researcher" (updated 2 Sep 2025) · https://www.lesswrong.com/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher. It describes the path: basics, then 1–5-day mini-projects, then 1–2-week sprints. This bridge follows it at part-time speed.

**Literature matrix** (claim · method · model · evidence · limits · links to the others). Read in three passes; no new paper until the last one is in the matrix. *Classic, cited from memory* unless marked ✔ (verified this session).
1. Olah et al. 2020, "Zoom In" (Distill): the circuits programme.
2. Elhage et al. 2021, "A Mathematical Framework for Transformer Circuits".
3. Olsson et al. 2022, "In-context Learning and Induction Heads" ✔.
4. Elhage et al. 2022, "Toy Models of Superposition".
5. Wang et al. 2022, IOI circuit in GPT-2 small.
6. Nanda et al. 2023, "Progress measures for grokking via mechanistic interpretability" (ICLR 2023).
7. Conmy et al. 2023, automated circuit discovery (ACDC, NeurIPS 2023).
8. Heimersheim & Nanda 2024, "How to use and interpret activation patching"; Makelov, Lange & Nanda, the subspace-patching "interpretability illusion" (ICLR 2024).
9. Bricken et al. 2023, "Towards Monosemanticity" → Templeton et al. 2024, "Scaling Monosemanticity".
10. Zou et al. 2023, "Representation Engineering"; Turner et al. 2023, activation addition (steering).
11. Arditi et al. 2024, "Refusal in Language Models Is Mediated by a Single Direction" (NeurIPS 2024) ✔ https://arxiv.org/abs/2406.11717, code at https://github.com/andyrdt/refusal_direction.
12. Kantamneni et al. 2025, "Are Sparse Autoencoders Useful? A Case Study in Sparse Probing" (ICML 2025) ✔ https://arxiv.org/abs/2502.16681.
13. Ameisen, Lindsey et al. 2025, "Circuit Tracing" and "On the Biology of a Large Language Model" (Anthropic, 27 Mar 2025) ✔ https://transformer-circuits.pub/2025/attribution-graphs/biology.html. Open-source release 29 May 2025, with graphs explorable on Neuronpedia ✔ https://www.anthropic.com/research/open-source-circuit-tracing.
14. Nanda et al., "A Pragmatic Vision for Interpretability" (Alignment Forum, 3 Dec 2025) ✔ https://www.alignmentforum.org/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability, and the critique "The Pragmatic Interpretability Trap" ✔ https://www.lesswrong.com/posts/hjPTHrPRB59iBy6jt/the-pragmatic-interpretability-trap.
15. 2026 SAE critiques ✔: "Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?" (https://arxiv.org/abs/2602.14111) and "Sparse Autoencoders for Mechanistic Interpretability in NLP: A Critical Survey of Recoverability, Interpretability, and Utility" (Oct 2026, https://arxiv.org/abs/2610.20139).
16. "Mechanistic Interpretability Needs a Logic of Inference" (arXiv, Nov 2026) ✔ https://arxiv.org/abs/2611.14483: the validation debate. *I verified only the title and date.*

**Live debates to map** (for each: the positions, the best evidence on each side, what would settle it)
1. **Are SAEs and dictionary learning the right lens?** For: Monosemanticity (2023–24), Gemma Scope 2, attribution graphs built on transcoders. Against: Kantamneni 2025, the GDM team's 2025 negative-results update (search: "GDM mech interp progress update negative results SAEs"), the 2026 random-baseline and survey papers.
2. **Ambitious reverse-engineering vs pragmatic interpretability.** Nanda et al. (Dec 2025) argue for a North Star goal plus proxy tasks and simple methods first; critics argue this drifts into narrow applied work.
3. **Validation and faithfulness.** Patching pitfalls, interpretability illusions, and attribution graphs that, by Anthropic's own estimate, gave useful insight on about a quarter of the prompts tried.
4. **Are features linear?** Probes, steering and the refusal direction say often yes. Multi-dimensional and circular features (for example days of the week; Engels et al. 2024, *from memory*) say not always.

**Plan.**

| Weeks | Dates | What | Hours |
|---|---|---|---|
| 29–33 | 21 Jun → 25 Jul | Sharkey et al. + Barez et al. (framework) + Nanda's guide. Matrix papers 1–8. ARENA **1.3.1 linear probes** and **1.3.2 function vectors and steering**. | ~28 |
| 34–38 | 26 Jul → 29 Aug | ARENA **1.3.3 SAEs** (with Gemma Scope 2). Attribution graphs hands-on on Neuronpedia. Matrix papers 9–16. Assumes 1–2 weeks of summer break. | ~22 |
| 39–43 | 30 Aug → 3 Oct | **Reproduction:** the refusal direction (Arditi et al.) in a small open chat model. Write your own code first; use the paper's repo only to check. | ~28 |
| 44–49 | 4 Oct → 14 Nov | **Research:** two mini-projects (~6 h each), then one **12–20 h sprint** on a behaviour from your product world (for example: is there a "sycophancy" or "answer-in-the-user's-language" direction in Gemma 3 or Qwen, and does steering it change behaviour more than a prompt does?). Use a pragmatic setup: goal → proxy task → simple baselines (prompting, probes) before fancier methods. Write it up with an executive summary. | ~30 |
| 50–52 | 15 Nov → 5 Dec | 1,500–3,000-word **mini-review** of one live debate. **Exit test.** Recalibrate. | ~15 |

**Feedback and humans (this is what separates L4 from L3).** Post write-ups on LessWrong or the Alignment Forum. Join the interpretability Discord that Apart Research hackathons use (linked from their hackathon pages). Do one weekend hackathon. Watch the cycles for **SPAR** (Supervised Program for Alignment Research, https://sparai.org; part-time mentored projects, which suit your 6 h/week) and **MATS** (ML Alignment & Theory Scholars, https://www.matsprogram.org). Neel Nanda's MATS stream has historically asked for a ~12-hour (max 20) research-task write-up; your week 44–49 sprint has the same shape (check the current rules). Venues: the Mechanistic Interpretability Workshop (ICML 2024, NeurIPS 2025, ICML 2026; https://icml.cc/virtual/2026/workshop/54071) and BlackboxNLP (EMNLP). Watch for 2027 calls.

**Exit test, AI-free** (writing and analysis without AI; code assistants are allowed only for boilerplate in item 2).
1. **Blind critique.** Pick a recent interpretability submission on OpenReview (ICLR reviews are public) that you haven't read. Write a one-page review in 2 hours. Pass = you independently raised at least 2 of the main weaknesses the real reviewers raised.
2. **Reproduction.** Your refusal-direction notebook shows both headline effects: ablating the direction sharply reduces refusals on harmful prompts, and adding it induces refusals on harmless ones. Your numbers should be in the paper's ballpark for a comparable model, with the code documented.
3. **Sprint.** Your 12–20 h write-up gets substantive feedback from at least one practitioner (a mentor, a hackathon judge, LessWrong comments from researchers) judging the methods sound. Acceptance into SPAR, MATS or a workshop also counts.
4. **Debates, 30 min closed-book.** Explain 3 of the 4 debates above. Per debate: both positions, at least one paper per side, and what would settle it.
5. **Method choice.** Choose and justify a method for 3 scenarios. *Key:* (a) "Does the model represent that the user is an expert, and does that change answer length?" → linear probe to detect it, then steering or ablation along that direction to test use, against a prompting baseline. (b) "Which components make the model complete 'The Eiffel Tower is in' → 'Paris'?" → activation patching (clean vs corrupted subject) by layer and position, then path patching; logit lens to see where the answer appears. (c) "A cheap production monitor for jailbreak attempts" → a linear probe on activations compared with a prompted-classifier baseline; SAEs only if they beat that baseline (Kantamneni 2025).

**Traps.**
- *Collector's fallacy.* PDFs pile up unread. Fix: the matrix rule.
- *Recency bias.* The newest attribution-graph or SAE paper is not automatically right. Fix: always ask what the baseline was.
- *AI-hallucinated citations.* Verify every reference an AI hands you on arXiv.
- *Imposter paralysis.* Fix: ship the sprint write-up anyway; feedback is the point.

---

## 6. Beyond the year: L4 → L5 (preview only)

The shift: from reproducing and critiquing to **producing**: choosing the question, publishing (workshop papers, tools), reviewing and mentoring. The spine is your own project and the frontier literature; the engine is a mentor or collaborators (MATS, SPAR, a lab). Exit: peers adopt or cite your work. This takes years, not months, and the plan should be rebuilt after the Bridge 3 exit test.

---

## 7. Your AI study stack

**Rules** (the 2025–26 evidence on AI and learning: help that explains and questions works; answers on demand make you feel you learned more than you did):
1. **Attempt first.** 25 minutes of your own attempt before asking AI.
2. **Ask AI to explain, question and critique. Don't let it write your exercise code or your write-ups.** Neel Nanda recommends using LLMs heavily, and he's right for *explanations, debugging error messages and finding papers*. In Bridges 1–2, keep AI code completion **off** during exercises. In Bridge 3 sprints, assistants may write plotting and boilerplate code; experiment design and interpretation stay yours.
3. **Ground it.** Paste the ARENA section text or upload the paper.
4. **AI-free checkpoints.** The monthly 30-minute quiz and every exit test.
5. **Verify** every citation an AI gives you.

**Tools.** A general assistant in learning or Socratic mode (Claude, ChatGPT study mode, Gemini Guided Learning) as tutor. **Gemini Notebook** (formerly NotebookLM) to quiz yourself on a paper *after* you've read it. **Anki with FSRS** (its modern spacing scheduler) for retrieval (Bridge 1 deck attached). **Humans:** your team (Bridge 1), a study buddy doing ARENA (Bridge 2), Discord, hackathon, SPAR/MATS and LessWrong (Bridge 3).

**Copy-paste prompts**

*Socratic tutor (Bridges 1–2)*
> You are my tutor for transformer mechanistic interpretability. My level is L{1/2} on a 5-level scale (child → teen → undergraduate → grad student → expert), working toward L{2/3}. Use ONLY the material I've pasted ({3Blue1Brown chapter / ARENA section text}) as the source of truth, and tell me if something isn't covered. Teach one idea at a time. Before explaining anything, ask me to predict or try. One question at a time; wait for my answer. If I'm wrong, give a hint first; after my second failed attempt, show a worked example and then give me a similar problem. Never write my exercise code for me.

*Debugging coach (Bridge 2)*
> I'm doing ARENA exercise {name}. Here is my code and the error. Don't fix it for me. First ask me what shape I expect each tensor to have at each line. Then point to the first line where my expectation and reality differ, and ask me why. Only after two failed attempts, show the minimal fix and explain it.

*Misconception hunter (Bridge 1)*
> Give me 8 true/false statements about how LLMs work inside (tokens, embeddings, attention, MLPs, residual stream, sampling, features, superposition) that target common misconceptions at level L1→L2. One at a time. After each answer, explain briefly why it's true or false.

*Retrieval quiz (weekly)*
> Quiz me on {this week's topics} at level L{n}, mixing in items from earlier weeks: {list}. One question at a time: recall, application and "explain why". Ask my confidence (1–5) before revealing the answer. At the end, list my errors and high-confidence mistakes as flashcards in "question ; answer" format.

*Paper reading coach (Bridge 3)*
> I'm reading {paper}. Guide me through a three-pass reading. Pass 1: ask me for the claim, the contribution and the kind of evidence. Pass 2: make me reconstruct the method and the main figures by asking me first. Pass 3: help me find the assumptions, the missing baselines, how the result could be an illusion, and what a follow-up should test. Don't summarise the paper for me; make me do it and correct me.

*Sparring partner (Bridge 3 debates)*
> My position on {SAEs vs probes / ambitious vs pragmatic interpretability}: {position}. Steelman the strongest opposing view, citing the kinds of evidence its proponents use (flag anything you're unsure of). Ask how I'd respond and judge my reply. Then suggest an experiment that could settle it.

---

## 8. First step today (25 minutes)

1. **3 min, no looking anything up:** write your best guess of what happens inside the model between pressing Enter and the first word appearing. Use boxes and arrows.
2. **15 min:** watch the first 15 minutes of 3Blue1Brown *Deep Learning* chapter 5 ("Transformers, the tech behind LLMs"). Pause before each new idea and guess.
3. **7 min:** correct your drawing in a different colour. Every correction is a flashcard; add it to the attached deck.

---

## 9. Verification log (9 December 2026)

- **Verified by web search this session:** ARENA Chapter 1 structure (1.1, 1.2, 1.3.1–1.3.4, 1.4.1, 1.5.x) and URLs; Neel Nanda's guide (updated 2 Sep 2025) and its stages; Sharkey et al. 2025; Barez et al. Nov 2026 (title, authors and abstract; the page count comes from a secondary source); the 2026 SAE critiques and the "logic of inference" paper (titles only); Kantamneni et al. 2025; Arditi et al. 2024; Anthropic's tracing work (Mar 2025) and open-source circuit tracer (May 2025); Gemma Scope 2 (19 Dec 2025); TransformerLens 3.0 (17 Apr 2026); Transformer Explainer; 3Blue1Brown ch. 6–7 lesson pages; Karpathy's *Zero to Hero* and *Deep Dive*; "A Pragmatic Vision for Interpretability" (3 Dec 2025); SPAR, MATS and the ICML 2026 workshop.
- **Classic, cited from memory:** Zoom In; *Mathematical Framework*; Toy Models of Superposition; IOI; grokking; ACDC; activation-patching papers; Monosemanticity papers; RepE and activation addition; Engels et al. 2024; *Mathematics for Machine Learning*; *Essence of Linear Algebra*.
- **To verify when you get there:** ARENA Chapter 0 section numbering; which TransformerLens version ARENA pins; current SPAR/MATS deadlines and application tasks; 2027 workshop calls; the exact title and URL of the GDM team's 2025 SAE negative-results update.
- Links could not be machine-checked from my environment (the network policy blocks direct HTTP). Every URL above appeared in search results today, except two given from memory: the *Mathematical Framework* page on transformer-circuits.pub and mml-book.github.io. If either fails, search the title.
