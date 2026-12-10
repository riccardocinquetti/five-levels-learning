# Mechanistic interpretability of LLMs: 5-level learning roadmap
*For you (product manager, ~6 h/week, 12 months) · created 9 Dec 2026 · resources checked 9 Dec 2026 by web search*

Legend: ✓ = checked by web search on 9 Dec 2026 (exists, title, date). Unmarked = a canonical item I'm confident about but did not re-check this time. Recheck anything versioned (libraries, course set numbers, programme deadlines) when you get to it.

> **In short**
> You're about **L1** in how LLMs work inside: you use them daily but, in your words, don't know what's going on in there. Andrew Ng's course gives you a head start, because you've already met gradient descent and neural networks. Target: **early L4** by **mid-December 2027**. That means you can read and critique current interpretability papers, reproduce a published result, and run a 2-week research project with guidance.
> The path: **L1→L2** (4 weeks, ~24 h, spine 3Blue1Brown's transformer videos) → **L2→L3** (Jan–Jun 2027, ~140 h, spine ARENA chapter 1) → **L3→L4** (Jul–Dec 2027, ~135 h, spine the *Open Problems* review plus your own projects).
> **Today (25 min):** answer self-check items 1–3 closed-book, then find one feature on Neuronpedia (see §5).

---

## 0. Profile

- **Current level:** **L1** (assumed). Evidence: you use LLMs every day but say you "don't really understand how they work inside". The course you took covers neural networks and backprop but not transformers, so L1 is the honest starting point for *this* topic. → Use the self-check below and tell me if I'm off.
- **Target level:** **L4** (grad student). A realistic reading of that for 12 months × 6 h ≈ **300 hours**: *early* L4. That's about where a first-year PhD student or a strong MATS applicant is in this sub-field. Full independent research is later-L4/L5 work. For scale: a full-time research programme like MATS (ML Alignment & Theory Scholars) runs for about three months (Summer 2026 ran June–August ✓), and people start it already at L3.
- **Time:** 6 h/week for 12 months. The plan assumes 2 weekday evenings of 90 min plus one 150-min weekend block. Coding needs the long block; reading and flashcards fit the short ones. **Language:** English (this field works almost entirely in English). **Budget:** everything core is free. A paid GPU notebook tier is optional from month 7 (check current prices).
- **Profile shape:** Knowing **L1** / Doing **L1**. Mech interp is learned by *doing* (code, experiments). Doing is the axis that will lag, and it caps the other one from L3 up, so it gets weekly time from week 3 on.
- **What your profile changes in the plan:**
  - *Ng course* → we skip classical ML entirely and spend only a few hours refreshing backprop, in code (Karpathy's micrograd). If you took the original Octave/MATLAB version, Python may be your real gap. If you took the 2022 Python Specialization, you've seen NumPy. Session 7 checks which.
  - *Product manager* → your strengths are writing, framing questions and explaining to engineers. So every mini-project ends in a 1-page **research memo** shaped like a PRD (question, hypothesis, metric, baseline, kill criterion, result). Your main replication targets a behaviour you already care about at work: **refusals and over-refusals**. Your "explain one level down" checks become short talks to your engineering team.
  - *Daily LLM user* → you have product intuitions about behaviours like refusals, sycophancy and hallucinations, and these make good research questions. Risk: letting an AI write your code. Rule: **AI code completion off** in all exercises (§4).
  - *Fragmented PM calendar* → short sessions are for retrieval and reading, the long block is for code, and there are 2 buffer weeks per half-year.
- **Not sure of your level? Self-check (8 items, ~10 min, closed-book, write your answers):**
  1. *(L1)* In two sentences: what does an LLM compute when it writes the next word, and why can't its own engineers simply read off *how* it does it?
  2. *(L2)* From memory, sketch the path of one token through a transformer, and say what attention does versus what the MLP blocks do.
  3. *(L2)* What does "superposition" mean, and why does it make individual neurons hard to interpret?
  4. *(L3)* Write single-head causal self-attention in NumPy or PyTorch, with tensor shapes, without looking anything up.
  5. *(L3)* How would you find an induction head in a small model? What input, what score, and which two kinds of head compose?
  6. *(L3)* Set up an activation-patching experiment: clean vs corrupted prompt, what you patch, which metric.
  7. *(L4)* Give two specific criticisms of sparse autoencoders (SAEs) as an interpretability tool, and one alternative method.
  8. *(L4)* Summarise one interpretability paper from 2025–26: claim, evidence, weakest point.

  **Scoring.** Item 1 not solid → start Bridge L1→L2 at session 1 (expected). Items 1–3 solid, 4–6 not → you're **L2**: do only sessions 7–12 of Bridge L1→L2, then start L2→L3 about 3 weeks early. Items 4–6 solid → you're **L3**: start at Bridge L3→L4 in January; the plan would change (two research sprints and a MATS application fit in), so ask me to rebuild it. Items 7–8 solid → you're already L4, and this plan is the wrong one: you need a project-and-mentor plan instead.

---

## 1. The ladder for mechanistic interpretability

| Level | What it looks like in mech interp | You can… | Example task |
|---|---|---|---|
| **L1** Intuition | An LLM is a network *trained* (not programmed) to predict the next token. Interpretability tries to reverse-engineer what it learned, like decompiling a program nobody wrote. | Say why "it just predicts the next word" is true but incomplete, and why looking inside matters. | Explain to a colleague why asking the chatbot "how did you get that?" doesn't tell you how it got it. |
| **L2** Mental model | Tokens → embeddings → **residual stream** → attention (moves information between positions) + MLPs (process each position) → unembedding → softmax. Core vocabulary: feature, circuit, polysemantic neuron, superposition, steering, attribution graph. | Trace a token through the model; read Anthropic-style explainers and a Neuronpedia graph critically; tell correlation from a causal claim at a basic level. | Explain why the 2024 "Golden Gate Claude" demo worked, and what it does *not* prove. |
| **L3** Formal model | PyTorch implementation, TransformerLens hooks, the "mathematical framework" (QK/OV circuits, head composition), standard techniques: logit lens, direct logit attribution, ablation, activation and path patching. | Implement GPT-2 small from scratch; find induction heads; reproduce parts of the IOI circuit; justify each step causally. | Locate and verify the induction heads in a 2-layer attention-only model, starting from a blank notebook. |
| **L4** Specialist | The 2023–26 literature: SAEs and their critiques, transcoders and attribution graphs, probes and steering vectors, natural-language autoencoders, evaluation against baselines, interpretability illusions. Open-problem maps and the live debates. | Critique a new paper; reproduce a recent result; pick the right method for a question; run a 1–2-week project with guidance. | Replicate the "refusal direction" result on a small open chat model and write up its limits. |
| **L5** Frontier | New methods or findings the field adopts; choosing which open problems matter; reviewing and mentoring; explaining the field at all five levels. | Publish, review, set an agenda on problems like those in Sharkey et al. (2025). | A workshop paper or widely-built-on Alignment Forum post. |

📍 **You are here: L1** (with an ML head start) → 🎯 **Target: early L4, mid-Dec 2027**

### The year at a glance

| When | Bridge | Main work | Proof |
|---|---|---|---|
| 10 Dec 2026 – 5 Jan 2027 (4 wks, ~24 h) | L1 → L2 | 3B1B transformer videos, Karpathy's LLM deep dive, Anthropic explainers + Neuronpedia, prerequisite check, micrograd | Exit test 1 (5 Jan) |
| 7 Jan – 29 Jun 2027 (25 wks, ~140 h) | L2 → L3 | Python/PyTorch/einops → Karpathy "Let's build GPT" → ARENA 1.1, 1.2, 1.4.1 + 5 foundational papers | Exit test 2 (last week of June) |
| 1 Jul – 14 Dec 2027 (24 wks, ~135 h) | L3 → L4 | Superposition & SAEs → probes & steering (refusal replication) → attribution graphs → the SAE debate → 2-week sprint → mini-review | Exit test 3 (mid-Dec) |

---

## 2. Your next bridge: L1 → L2, "from user to mechanism"

**The shift.** You stop seeing the LLM as a black-box product with behaviours, and start seeing it as a *machine with parts*: vectors flowing through layers that read from and write to a shared stream. Your vocabulary changes from "the model thinks…" to "this head moves information from position A to B".

**Threshold concepts.**
1. **The residual stream as a shared workspace.** This is troublesome because "layers in a pipeline" is the obvious picture, and it's wrong in an important way: each layer *adds* to a running vector instead of replacing it. Once this clicks, the rest of the field makes sense: features are directions in that stream, and circuits are components talking through it.
2. **Meaning as geometry.** Concepts live as *directions* in a high-dimensional space, not as rows in a database or single neurons. This is what superposition, SAEs and steering are all built on.
3. **Learned, not programmed (behaviour ≠ mechanism).** Nobody wrote the algorithm. It emerged from next-token training, and the model's own explanation of itself is generated text, not a readout of its mechanism. Anthropic's 2025 case study is the cleanest example: on mental arithmetic the model *describes* the school carry method while internally using parallel approximate and exact pathways. This one matters for you as a PM: it is why interpretability is different from evals and from chain-of-thought.

**Knowledge checklist.**
- [ ] Tokens and tokenisation (and why letter counting trips models up)
- [ ] Embeddings: token ID → vector; similarity ≈ dot product
- [ ] The transformer block: attention (between positions) + MLP (within a position), both *adding* to the residual stream; layer norm by name
- [ ] Unembedding → logits → softmax → sampling; what temperature does and doesn't change
- [ ] Pretraining (next-token prediction on huge corpora) vs post-training (supervised fine-tuning, reinforcement learning from human or AI feedback): what each one changes
- [ ] Weights vs context; in-context learning
- [ ] Interp vocabulary: feature, circuit, polysemantic neuron, superposition, SAE (one line), steering, attribution graph
- [ ] Behavioural evaluation (outside) vs mechanistic interpretability (inside), and why self-explanations aren't evidence
- [ ] 3 misconceptions and their corrections (the "database", "one neuron = one concept", "it only ever thinks one token ahead")
- [ ] ⚠ Prerequisites for the next bridge, *diagnosed* (not yet learned): Python + NumPy; linear algebra (matrix-multiply shapes, dot product, projection, basis); softmax, log-probabilities, cross-entropy

**How to acquire it.**
1. **Prequestions + pause-and-predict** on every video. Write a guess before each reveal. *Why:* wrong guesses make the correct explanation stick (pretesting effect).
2. **Draw the forward pass from memory** after each video, then compare. *Why:* retrieval plus dual coding beats rewatching.
3. **Anki with FSRS** (Free Spaced Repetition Scheduler), starting from the 25-card starter deck (`bridge1-anki.txt`). Each card asks for a term's *role in the mechanism*, not a dictionary definition. 10 min/day. *Why:* spaced retrieval.
4. **Hands-on with Neuronpedia**: browse features, then open one attribution graph. *Why:* poking at a real model turns vocabulary into a causal picture.
5. **Explain one level down**: a 5-minute whiteboard to an engineer or designer on your team (session 9). *Why:* teaching exposes gaps immediately, and it's a natural PM move.
6. **Misconception hunter** with an AI tutor (prompt in §4). *Why:* targets the wrong models you already carry from daily use.

**Resources** (each cited once; checked 9 Dec 2026 unless unmarked)
- **Spine:** *Deep Learning* chapters 5–7: "But what is a GPT?", "Attention in transformers", "How might LLMs store facts". 3Blue1Brown (2024) · video + lesson pages · English · free · https://www.3blue1brown.com/topics/neural-networks ✓. *Use:* one chapter per session, pause and predict, then draw. Chapters 1–4 are optional if backprop has faded. *Time:* ~1.5 h of video, ~6 h with the active work.
- **Explain (the training pipeline):** *Deep Dive into LLMs like ChatGPT*, Andrej Karpathy (Feb 2025) · YouTube · ~3.5 h · free ✓. *Use:* part 1 (pretraining: data, tokens, the network, inference) in session 2; part 2 (post-training, hallucinations, tool use) in session 4. *Time:* ~4.5 h with notes.
- **Read and explore:** Anthropic's accessible posts "Mapping the Mind of a Large Language Model" (May 2024) and "Tracing the thoughts of a large language model" (Mar 2025), both on anthropic.com/research; plus **Neuronpedia** (https://www.neuronpedia.org ✓), an open platform for browsing features and generating attribution graphs in the browser ✓. *Time:* ~3 h.
- **Reference (don't read cover to cover):** Neel Nanda, *A Comprehensive Mechanistic Interpretability Explainer & Glossary* (2022). Search: `Neel Nanda mechanistic interpretability glossary`. Look things up when stuck.
- **Linear algebra refresh (only if the session-7 check shows gaps):** 3Blue1Brown, *Essence of Linear Algebra*, chapters 1–4, 7, 9, 13 (https://www.3blue1brown.com/topics/linear-algebra). *Time:* ~2.5 h.
- **Backprop in code:** Karpathy, *Neural Networks: Zero to Hero*, lecture 1, "micrograd" (https://karpathy.ai/zero-to-hero.html). *Time:* ~5 h coding along.

**Practice & project.** A one-page **"How an LLM answers your prompt" explainer** for your product team: a diagram plus 300 words, including one honest "what we don't know" box. Present it in 5 minutes. Evidence of L2 = a correct diagram and correct answers to their questions.

**Weekly plan** (Tue/Thu 90 min, Sat 150 min; Christmas Eve and New Year's Eve moved to Wednesday; reviews 5–10 min on the days in `bridge1-schedule.ics`)

| Week | Sessions (loop: predict → learn → generate → retrieve → feedback → space) | Review |
|---|---|---|
| 1 | **Thu 10 Dec** S1: 3 prequestions → 3B1B "But what is a GPT?" (pause & predict) → draw the pipeline from memory, compare · **Sat 12 Dec** S2: 3B1B "Attention" → write Q/K/V in your own words → Karpathy Deep Dive part 1 · **Tue 15 Dec** S3: 3B1B "How might LLMs store facts" → import the Anki deck, add 5 cards of your own | Anki daily; calendar reviews = write 3 key points from the session closed-book, then check |
| 2 | **Thu 17 Dec** S4: Deep Dive part 2 → ½-page memo: "what each training stage means for our product" · **Sat 19 Dec** S5: the two Anthropic posts → Neuronpedia: 3 features + 1 attribution graph, notes · **Tue 22 Dec** S6: glossary (residual stream, features, circuits, superposition) → misconception-hunter quiz | Mixed recall of weeks 1–2 |
| 3 | **Wed 23 Dec** S7: **prerequisite diagnostic** (Python/NumPy mini-task, 6 linear-algebra items, softmax/cross-entropy by hand) · **Sat 26 Dec** S8: fix the gaps it shows (linear algebra *or* Python) · **Tue 29 Dec** S9: whiteboard explanation to a colleague (or record it) → fix what broke | Re-draw the forward pass |
| 4 | **Wed 30 Dec** S10: micrograd, part 1 · **Sat 2 Jan** S11: micrograd, part 2 + mixed retrieval quiz on everything · **Tue 5 Jan** S12: **Exit test** (AI-free) → recalibrate | Exit test = the review |

*If session 7 shows you've no working Python at all*, sessions 10–11 become CS50's *Introduction to Programming with Python* (https://cs50.harvard.edu/python), weeks 0–2, and the January Python block in Bridge 2 grows by about 20 h (§3).

**Exit test (boss fight), AI-free.** 5 Jan, 60 min, closed-book, no assistant. The answer key is in Appendix A. Pass = all four:
1. **Diagram:** draw the forward pass for one token. It must include, in order: token ID → embedding → residual stream → N × (attention, MLP), each *adding* to the stream → unembedding → logits → softmax → sampling. Check against Appendix A.
2. **Quiz:** 10 short questions (Appendix A), at least 8 correct.
3. **Misconceptions:** 6 true/false statements, all 6 verdicts right and at least 5 one-line justifications right.
4. **Explain:** a 3-minute recorded explanation of "what mech interp is and why a PM should care", scored on the 4-point rubric in Appendix A. Pass = 4/4.

**Traps.**
- *Infotainment*: one more video instead of retrieval. Fix: nothing new until you've drawn the last thing from memory.
- *Product-level fluency*: "good enough for meetings" is L2, but your goal needs code, so don't linger here past 5 Jan.
- *Anthropomorphic metaphors taken literally*: papers say "the model plans" or "the biology of an LLM". Translate each into "which component, which direction, what intervention showed it".
- *Fluency illusion from chatbots*: an LLM's smooth explanation feels like understanding. Test yourself the next day.

**Estimated time.** ~24 h ≈ 4 weeks (rough estimate).

---

## 3. Later bridges (concrete, but to be recalibrated after each exit test)

### Bridge L2 → L3: "from diagram to code: build it, then dissect it" (7 Jan – 29 Jun 2027, ~140 h)

**Shift.** From describing the mechanism to *implementing* it and making **causal** claims about it with interventions. This is the bridge where self-learners stall, because it needs code fluency and sustained practice, not better explanations.

**Threshold concepts.**
1. **Causal vs correlational evidence.** Attention patterns and probes *suggest*; ablation and patching *test*.
2. **Linearity of the residual stream → QK/OV decomposition and head composition.** Because the stream is a sum, you can attribute outputs to components and see how heads build on each other, as in induction heads.
3. **Tensor-shape thinking** (batch, position, head, d_model) and einsum fluency. This is the *doing* threshold.

**Knowledge checklist.**
- ⚠ Python, NumPy, PyTorch tensors, einops and einsum. ⚠ Linear algebra: rank, projections, change of basis, SVD intuition. ⚠ Softmax, log-probs, cross-entropy, KL divergence (all you need from probability). ⚠ Colab or a local environment, plus basic Git.
- Transformer details: LayerNorm, positional embeddings, causal attention, MLP with GELU, training loop, sampling (greedy, temperature, top-k).
- TransformerLens: loading a model, caching activations, hooks, hook names; attention-pattern visualisation.
- Techniques: logit lens, direct logit attribution, zero/mean ablation, activation patching, path patching, induction scores.
- Theory: QK and OV circuits; Q-, K- and V-composition; induction heads; the IOI circuit (duplicate-token, S-inhibition and name-mover heads); metrics like logit difference; choosing corrupted prompts.

**Spine: ARENA (Alignment Research Engineer Accelerator), Chapter 1 "Transformer Interpretability"** ✓ (https://learn.arena.education; source on GitHub: https://github.com/callummcdougall/ARENA_3.0 ✓). Free. The first two sets are the core: 1.1 builds and trains a transformer from scratch, and 1.2 introduces mech interp with TransformerLens and induction heads. The rest are optional, grouped as 1.3 Probing & Representations, 1.4 Circuits in LLMs and 1.5 Toy Models. ARENA itself most strongly recommends 1.5.1, 1.4.1 and 1.3.3 ✓. You do **1.1 → 1.2 → 1.4.1 (indirect object identification)** here, and 1.3.x in Bridge 3.

**Schedule.**

| Dates (2027) | Work | Papers (read with the three-pass method, one per month) |
|---|---|---|
| 7 Jan – 3 Feb | ARENA Chapter 0 tensor/einops warm-up exercises; Karpathy *Zero to Hero* "Let's build GPT: from scratch, in code, spelled out" (2023): code along, then **rebuild from a blank file** the next week | — |
| 4 Feb – 24 Mar | ARENA **1.1** (transformer from scratch: build, train, sample) | Elhage et al. (2021), *A Mathematical Framework for Transformer Circuits*, on transformer-circuits.pub: residual stream, QK/OV, 1- and 2-layer attention-only models. Neel Nanda's video walkthrough helps (search YouTube) |
| 25 Mar – 12 May | ARENA **1.2** (intro to mech interp: TransformerLens, hooks, induction heads, logit attribution) | Olsson et al. (2022), *In-context Learning and Induction Heads*; nostalgebraist (2020), "interpreting GPT: the logit lens" (LessWrong) |
| 13 May – 22 Jun | ARENA **1.4.1** (IOI, activation and path patching) | Wang et al. (2022), *Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small*, https://arxiv.org/abs/2211.00593; Heimersheim & Nanda (2024), *How to use and interpret activation patching* (arXiv) |
| 23 – 29 Jun | Exit test 2 | — |

Two buffer weeks are built in. If you need the Python catch-up, it eats them; if you need more, the 1.4.1 block shrinks to the IOI core.

**Practice.** After each ARENA set: (a) re-implement its key function from a blank notebook 3 days later, and (b) write a 1-page research memo on one thing you'd test next, e.g. "Do induction heads also form in *[a different small model]*?"

**Exit test 2 (AI-free; PyTorch docs allowed; no ARENA solutions, no assistant, no code completion).**
1. From a blank file, in ≤4 h: implement a GPT-2-style transformer, load GPT-2 small weights, and **pass ARENA 1.1's tests** (your logits match the reference model).
2. Compute induction scores on repeated random tokens and **identify the same induction heads** as the ARENA 1.2 reference.
3. Run activation patching on IOI prompts and **recover the name-mover heads reported by Wang et al.**: your top heads by patching effect must match the paper's.
4. Closed-book, 8 written questions, graded against the cited paper sections, ≥80%: QK vs OV circuit; K-composition in induction heads; why the residual stream lets you decompose logits; what direct logit attribution misses; logit lens and its failure modes; when superposition happens (sparsity); correlational vs causal evidence; how you'd pick a corrupted prompt.

**Traps.**
- *Letting AI write the exercises*: this destroys the Doing axis. Use the 20-minute rule: try → hint (from the AI, no code) → solution → re-implement from blank next session.
- *Reading ARENA solutions too early.*
- *Library drift*: **TransformerLens 3.0 (17 Apr 2026) deprecates `HookedTransformer` in favour of `TransformerBridge`** ✓, while older tutorials use the old API. Use the environment ARENA specifies, and don't mix versions mid-course.
- *Paper hoarding*: one paper a month, fully read, in your literature matrix (Appendix B).

### Bridge L3 → L4: "from tutorials to the literature" (1 Jul – 14 Dec 2027, ~135 h)

**Shift.** From reproducing *settled* textbook circuits to engaging with a field that's **still deciding what its basic units are**. You weigh evidence, pose your own questions and run projects.

**Threshold concepts.**
1. **Superposition and dictionary learning: features ≠ neurons**, and the "unit of analysis" problem (SAE latents, transcoder features, directions from probes, or none of these?).
2. **Faithfulness, illusions and baselines.** An interpretation counts only if it beats simple baselines and survives causal tests. The field's live debate is whether its flagship tools do.
3. **Research taste.** Choose questions that are important *and* tractable in 1–2 weeks. Kill ideas fast.

**Spine, two parts.**
- *The map:* Sharkey, Chughtai et al. (Jan 2025), **"Open Problems in Mechanistic Interpretability"**, https://arxiv.org/abs/2501.16496 ✓. A forward-looking review in three parts: methods and foundations, applications, socio-technical problems ✓. Read one part per month alongside the work below.
- *The method:* Neel Nanda, **"How To Become A Mechanistic Interpretability Researcher"** (updated 2 Sep 2025) ✓, https://www.lesswrong.com/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher. It describes basics, then 1–5-day mini-projects, then 1–2-week research sprints ✓. Follow its stages from August on.

**Schedule.**

| Month (2027) | Work | Read (into the literature matrix) | Tools |
|---|---|---|---|
| Jul | Superposition & SAEs: ARENA **1.3.3** (SAEs); explore Gemma Scope 2 features on Neuronpedia | Elhage et al. (2022), *Toy Models of Superposition*; Bricken et al. (2023), *Towards Monosemanticity*; Templeton et al. (2024), *Scaling Monosemanticity* (all on transformer-circuits.pub); *Open Problems* part 1 | SAELens; **Gemma Scope 2** (Google DeepMind, 19 Dec 2025: SAEs and transcoders for every layer of all Gemma 3 sizes, 270M–27B ✓, https://deepmind.google/models/gemma/gemma-scope/) |
| Aug | Probes & steering: ARENA 1.3 probing/steering sets. **Mini-project 1 (PM-flavoured):** replicate the refusal direction on a small open chat model. Measure (a) refusal rate on harmful prompts after ablating the direction, and (b) *over*-refusal on benign prompts after adding it | Arditi et al. (2024), *Refusal in Language Models Is Mediated by a Single Direction* | TransformerLens or plain PyTorch hooks |
| Sep | Attribution graphs: **mini-project 2:** build attribution graphs for 3 product-relevant prompts (e.g., a hallucinated entity, a refusal) and test one hypothesis by intervening on a feature | Ameisen et al. (2025), *Circuit Tracing*, and Lindsey et al. (2025), *On the Biology of a Large Language Model* (transformer-circuits.pub): the methods, plus 3 case studies | **circuit-tracer**, Anthropic's open-source library (May 2025) with a Neuronpedia front-end ✓ (https://www.anthropic.com/research/open-source-circuit-tracing) |
| Oct | **The debate.** Write a 2,000-word mini-review: "Are SAEs the right unit of analysis?" | Google DeepMind mech interp team (26 Mar 2025), "Negative Results for SAEs On Downstream Tasks and Deprioritising SAE Research" ✓ (https://www.lesswrong.com/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks) · "Use Sparse Autoencoders to Discover Unknown Concepts, Not to Act on Known Concepts" (Jun 2025) ✓ arXiv 2506.23845 · "Sanity Checks for Sparse Autoencoders: Do SAEs Beat Random Baselines?" (Feb 2026 preprint) ✓ arXiv 2602.14111 · Anthropic, **Natural Language Autoencoders** (7 May 2026), which turn activations into text and are scored by how well the text reconstructs the activation ✓ (https://www.anthropic.com/research/natural-language-autoencoders) · *Open Problems* parts 2–3 | — |
| Nov | **2-week research sprint** (Nanda's guide), on a question from your mini-projects. Public write-up (LessWrong/Alignment Forum or GitHub) + ask for feedback in the communities below | Whatever your sprint needs: citation chaining from the papers above | — |
| Dec (to 14th) | Exit test 3 + recalibration: decide what's next (see below) | — | — |

**Exit test 3 (AI-free where marked; the rest judged by others).**
1. *(AI-free, 90 min)* Take an interpretability paper from 2026 that you haven't read and write a 1-page review: claim, method, evidence, main weakness, the follow-up experiment you'd run. **Check:** your main weakness appears among public critiques (comments, OpenReview), or a practitioner judges it valid.
2. **Reproduction:** one published result (the refusal direction is fine) in a public repo, with your numbers next to the paper's and an honest note on the gaps.
3. **Mini-review** with ≥10 primary sources, read and commented on by at least one person working in the field.
4. *(AI-free, 30 min)* **Method choice:** for 3 scenarios, pick and justify a method. (a) Detect whether a deployed model is being deceptive → probes vs SAEs vs NLAs. (b) Find out *why* a model over-refuses a class of prompts → attribution graphs + interventions. (c) Show that component C causes behaviour B → patching/ablation with baselines.
5. **Sprint write-up** that gets substantive feedback (a comment thread, a reading-group discussion or a mentor review).

**Traps.**
- *SAE hype or SAE nihilism.* Hold the debate as an evidence dispute.
- *Collector's fallacy*: no new paper until the last one is in the matrix.
- *Scope creep* in projects. Use your PM kill criteria.
- *Recency bias*: the newest method isn't automatically right.
- *AI-invented citations*: check every reference an assistant gives you.

**Where this can lead (decide in Dec 2027).** Research programmes such as **MATS** have interpretability streams, e.g. Neel Nanda's ("pragmatic interpretability"), Arthur Conmy's and Lee Sharkey's ✓. For calibration on timing: applications for the Winter 2027 cohort ran 18 Aug – 6 Sep 2026 ✓, so check https://matsprogram.org/interpretability in mid-2027 for the next rounds. Other routes: interpretability-adjacent PM roles at AI labs and interpretability-tooling companies, or keeping going with sprints.

### Bridge L4 → L5 (preview only)
From reproducing to producing: original findings the community builds on, reviewing others' work, picking problems from maps like *Open Problems*. Spine: your own research plus the frontier feeds. Exit: peers adopt or cite your work. Typically years, so it's outside this 12-month plan.

**Frontier, dated (as of Dec 2026; this moves monthly).** MIT Technology Review named mechanistic interpretability one of its *10 Breakthrough Technologies 2026* (12 Jan 2026) ✓. Active 2026 directions I found: natural-language autoencoders (Anthropic, May 2026) ✓; automating the interpretation of attribution graphs (several 2026 preprints) ✓; sanity checks of SAEs against random baselines (Feb 2026) ✓. Secondary coverage also reports 2026 Anthropic papers on emotion representations and on a "global workspace" in Claude, but I could only see these through news summaries. Check the index at transformer-circuits.pub before relying on them.

---

## 4. Your AI study stack

- **Tutor grounded in your spine.** Use Claude (Projects / learning style) or Gemini Notebook (formerly NotebookLM). Upload the exact paper or ARENA page you're on. Neel Nanda's guide recommends using LLMs heavily as a learning aid ✓. The evidence says it helps when the AI *explains and questions*, and hurts when it *does the work*.
- **Code:** **AI autocomplete off** for ARENA and exit tests. AI is allowed for: explaining an error message, a conceptual hint, reviewing code *after* it passes.
- **Retrieval and spacing:** Anki with FSRS (https://apps.ankiweb.net). The starter deck is `bridge1-anki.txt`. Add 3–5 cards per session from *your own errors*.
- **AI-free checkpoints:** a 30-min closed-book quiz on the last Saturday of every month, plus the three exit tests.
- **Humans:** the **MATS Mechanistic Interpretability Hub** (https://matsprogram.org/mechinterp ✓) lists community spaces, including an Open Source Mech Interp Slack ✓. Also ARENA's Slack, reading groups announced on LessWrong, and 1 study buddy from these. At work: a monthly 20-min lunch-and-learn for your engineers.

**Copy-paste prompts**

*Socratic tutor (grounded)*
> You are my tutor for mechanistic interpretability. I'm at L{n} on a 5-level scale (child → teen → undergraduate → grad student → expert), working toward L{n+1}. Use ONLY the attached material ({3B1B chapter / ARENA section / paper}) as the source of truth and tell me when something isn't covered. One idea at a time. Before explaining, ask me to predict or try. One question at a time; wait for my answer. If I'm wrong, hint first; after my second failed attempt, give a worked explanation and then a similar question. Don't write my work for me.

*Code hints only (ARENA)*
> I'm doing ARENA exercise {name}. Here's my code and the error/test output. Do NOT write or fix code. First ask me one question that would help me find the bug. If I'm still stuck, name the concept or tensor shape I'm getting wrong. Only if I say "show me" may you show the minimal fix, and then I'll re-implement it from scratch tomorrow.

*Paper reading coach*
> I'm reading {paper}. Guide me through three passes. Pass 1: ask me for the claim, the contribution and the kind of evidence (correlational or causal?). Pass 2: make me reconstruct the method and the main figures, asking me first. Pass 3: help me find assumptions, baselines that are missing, possible interpretability illusions, and the follow-up experiment I'd run. Don't summarise the paper for me; make me do it and correct me.

*Misconception hunter*
> Give me 8 true/false statements about how transformers work inside and what interpretability has shown, targeting common misconceptions of people who use LLMs daily. One at a time; after each answer, explain briefly why it's true or false.

*Level exam*
> Build me an exit test for reaching L{n+1} in mechanistic interpretability from these criteria: {paste the exit test}. Rubric first, then items one at a time, no hints. Grade honestly and list the competences I still miss.

---

## 5. First step today (25 min)

1. **10 min, closed-book:** answer self-check items 1–3 on paper. Then answer 3 prequestions: *(a) What happens between pressing Enter and the first word appearing? (b) Where is "Paris is the capital of France" stored? (c) Could anyone point to the part of a model that makes it refuse a request?* Keep the page; you'll grade it on 5 Jan.
2. **15 min:** open Neuronpedia, search for a concept from your product's domain, and open one feature. Look at its top activating examples, then at weaker ones. Write one sentence: *"What would I need to see before I trusted that this feature means what its label says?"* That question is the whole road from L2 to L4.

---

## Appendix A: Exit test 1 answer key (don't read before 5 Jan)

**Diagram.** Token ID → embedding (+ position information) → residual stream → for each of N layers: attention reads the stream and *adds* its output; MLP reads the stream and *adds* its output → (final layer norm) → unembedding → logits (one per vocabulary token) → softmax → probabilities → sample → append → repeat.

**Quiz (8/10 to pass).**
1. *What does the model output at each step, and how does text get produced?* A probability distribution over the vocabulary for the next token. Sample one, append it, and run again.
2. *Why can letter counting fail?* The model sees tokens (chunks), not characters.
3. *What is the residual stream?* The running vector at each position. Every attention and MLP layer reads from it and adds its output back.
4. *What can attention do that an MLP can't?* Move information *between* positions. MLPs act on each position separately.
5. *In attention, what's compared with what?* The current position's query against earlier positions' keys (dot product → softmax). The weights then mix those positions' values.
6. *Why the causal mask?* Positions mustn't see future tokens. Otherwise next-token training would be trivial, and the model couldn't generate left to right.
7. *One thing from pretraining, one from post-training?* Pretraining gives knowledge, language and skills (from next-token prediction on huge corpora). Post-training gives assistant behaviour: format, persona, refusals (fine-tuning and reinforcement learning from feedback).
8. *Where does "Paris is the capital of France" live?* In no single place and in no database. It's distributed in the weights and reconstructed by computation each time. Evidence suggests MLP layers play a large role in recalling such associations.
9. *Feature vs neuron, and why superposition matters?* A neuron is one unit. A feature is a represented property, usually a *direction* spread over many neurons. Superposition packs more features than there are neurons, using near-orthogonal directions when features are sparse, so single neurons become polysemantic.
10. *What did "Golden Gate Claude" (May 2024) show?* Anthropic found a Golden Gate Bridge feature in Claude 3 Sonnet with dictionary learning (sparse autoencoders) and amplified it. The model then brought up the bridge constantly. So the feature *causally* affects behaviour. It does *not* show that every feature has a clean meaning.

**True/false (6/6 verdicts, ≥5 justifications).**
a. "Temperature changes the model's weights." **False.** It rescales logits at sampling time.
b. "Each layer's output replaces the previous representation." **False.** It's added to the residual stream.
c. "Mech interp mostly studies what models say when asked to explain themselves." **False.** It studies internals; self-reports can be unfaithful.
d. "An attention head can only look at the immediately previous token." **False.** It can attend to any earlier position.
e. "A model can represent more concepts than a layer has neurons." **True.** That's superposition.
f. "If a feature's top examples are all about dogs, it's proven to mean 'dog'." **False.** That's correlational. You need causal tests (steering, ablation) and a look at weaker activations.

**Explanation rubric (4/4 to pass).** (1) The model's algorithm was learned, not written, and interpretability reverse-engineers it. (2) Features as directions, with superposition as the complication. (3) Circuits and *causal* tests (steering, ablation, patching). (4) One dated real example (Golden Gate Claude, 2024; attribution graphs, 2025) plus one PM-relevant reason (debugging refusals or hallucinations, safety audits that go beyond evals).

## Appendix B: Templates

**Literature matrix (one row per paper):** Paper · Claim · Method · Model/data · Evidence type (correlational/causal) · Baselines used? · Limits · Relation to other rows · My follow-up idea.

**Research memo (1 page, PRD-style):** Question · Why it matters (product/safety) · Hypothesis · Experiment · Metric + baseline · Kill criterion (what result makes me stop) · Result · Surprises · Next step.

**Progress log (update after every exit test):** Date · Level per axis (Knowing / Doing) · Mastered · Shaky (review soon) · Next session.
