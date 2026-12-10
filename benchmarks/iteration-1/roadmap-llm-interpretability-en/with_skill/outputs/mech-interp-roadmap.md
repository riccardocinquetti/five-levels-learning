# Mechanistic interpretability: your 5-level roadmap
*For a PM who took Andrew Ng's ML course · created 9 Dec 2026 · resources checked by web search on 9 Dec 2026 (items marked † are well-known classics I cited from memory and did not re-check today)*

**Where you are.** For this topic you're at **L1, with a head start**. You know LLMs well from the outside, and the Ng course left you a rusty formal base (gradient descent, neural networks, backprop) that most L1s don't have.

**Where you can get to.** Grad-student level (L4) in 12 months at 6 h/week is ambitious but reachable in an **"early L4"** form. By December 2027 you can read and critique current interp papers, choose the right method for a question, reproduce a published result, and run a small project of your own with feedback. A year is not enough to become an independent researcher: ~280 hours is about 7 full-time weeks. **Coding sets your pace.** Interp is learned by running experiments in Python/PyTorch, so the plan trains doing alongside knowing from week 1.

---

## 0. Profile

- **Current level:**
  - **Mech interp and LLM internals: L1.** *Assumed* from what you said: daily use, but you don't know what happens inside.
  - **ML foundations: an L3 that has faded to about L2.** Cost functions, gradient descent, logistic regression and neural nets from the Ng course. You need a quick refresh, not a restart.
  - **Doing (Python/PyTorch experiments): unknown, probably L1–L2.** This is the biggest risk. If you took the original Ng course (Octave/MATLAB), Python may be new to you. The 2022 Machine Learning Specialization used Python. The self-check below adjusts the plan.
- **Target:** L4 (grad student), defined concretely in the table below.
- **Time:** 6 h/week for about 48 effective weeks ≈ 280 h, leaving 4 weeks of buffer for holidays and work crunches.
- **Language:** English. The field works almost entirely in English.
- **Budget:** the core resources are free. In the GPU-heavy months (SAEs, larger models) you may want a paid notebook GPU (Colab or similar). Expect something like tens of dollars a month; check current prices.
- **Profile shape:** Knowing L1 / Doing L1–2. Both have to rise together.

**5-minute self-check (adjust the plan yourself):**
1. **Code.** Without help, can you multiply a `(batch, seq, 768)` array by a `(768, 768)` matrix in NumPy or PyTorch with no Python loops, and say the output shape? If not, add 3–4 weeks to the code track in Bridge 1 and shift everything after it by a month.
2. **ML basics.** Can you explain what softmax does and what gradient descent updates? If not, add 3Blue1Brown *Deep Learning* chapters 1–4 to Bridge 1 (about an hour of video plus exercises).
3. **Transformers.** Can you already say what an attention head does and what the residual stream is? If yes, compress Bridge 1 to 3 weeks and start Bridge 2 in January.

---

## 1. The ladder for mechanistic interpretability

**The core idea at every level:** a model's behaviour is produced by internal computations that we can find, test with experiments, and describe in human terms.

| Level | What it looks like in mech interp | You can… | Example task |
|---|---|---|---|
| **L1** | "LLMs predict the next word. Researchers try to look inside them, a bit like neuroscience for AI." | Say why it matters (debugging, safety, trust) with one concrete image | Explain to your CEO why "we built it but don't fully know how it works" is not a contradiction |
| **L2** | **The mechanism, in words.** Tokens → embeddings → residual stream. Attention moves information between positions, MLPs transform it and store associations, and the result becomes logits. **The interp vocabulary:** features as directions, superposition, circuits, probes vs interventions. | Explain how a model completes "The Eiffel Tower is in the city of". Tell observational from causal evidence. | Sort 10 claims from papers or news into "shows it's represented" and "shows it's used" |
| **L3** | **The standard methods, hands-on.** Write GPT-2's forward pass. Use QK/OV circuits, the logit lens, activation and path patching with a logit-difference metric, linear probes and steering. Train a toy SAE. Reproduce induction heads and the IOI circuit in GPT-2 small. Know each method's assumptions. | Do the ARENA Chapter 1 exercises without looking at the solutions | Find which heads drive a new simple behaviour in GPT-2 small, with a patching plot and an honest caveat |
| **L4** | **The literature and research.** Know SAEs, transcoders and attribution graphs and their failure modes. Validate claims and use baselines. Follow the live debates: is dictionary learning useful, ambitious vs pragmatic interp, are explanations faithful. Critique 2025–26 papers, reproduce a result, run a 2–4-week project with guidance. | Pick the right method for a question and defend it. Spot the weak link in a paper. | A replicated result on GitHub, plus a project write-up that a researcher in the field calls competent |
| **L5** | **The frontier.** New methods or findings that others adopt. Taste for which problems matter. Reviewing others' work. Teaching all five levels. | Contribute to the open problems (e.g. Sharkey et al. 2025) | Published research, or a tool others use |

📍 **You are here:** L1, with a rusty L2–L3 ML base. 🎯 **Target:** early L4 by December 2027.
*Rough external anchors:* L3 ≈ you've finished ARENA Chapter 1. Early L4 ≈ you'd be a credible applicant to a mentored research programme such as MATS. L5 ≈ full-time interp researcher.

### The year at a glance

| When | Bridge | Focus | Hours (rough) | Proof you're done |
|---|---|---|---|---|
| 9 Dec 2026 – 31 Jan 2027 | L1→L2 | The transformer mechanism and interp vocabulary; refresh Python/PyTorch | ~35 | Bridge 1 exit test |
| Feb – Jul 2027 | L2→L3 | Build GPT-2, work through ARENA Chapter 1, read 6 core papers, do 2 mini-projects | ~140 | Bridge 2 exit test and two lab notes |
| Aug – Nov 2027 | L3→L4 | Map the literature, do one replication and one 2–3-week research sprint | ~95 | Public replication and sprint write-up, with outside feedback |
| Dec 2027 | — | L4 exam, recalibrate, decide the next step | ~10 | The exam in §3 |

---

## 2. Your next bridge: L1 → L2, "from chatbot to mechanism"

**The shift.** You stop looking at what the model *says* and start looking at what it *computes*: a stack of matrix operations that read from and write to a shared vector at each token position. You also start asking "how would we *show* that it uses X?" instead of "the model seems to know X".

**Threshold concepts** (expect a phase where you can say the words but don't yet *see* it; that's normal).
1. **The residual stream is shared memory.** This is hard because we picture layers as a pipeline, each replacing the previous output. In a transformer, every attention head and MLP reads the current vector and *adds* its contribution to it. Once this clicks, components become things you can isolate, remove and swap, which is how interp works.
   *PM analogy:* a shared team doc that every function reads and appends to. *Where it breaks:* the doc has a fixed width (768 numbers per position in GPT-2 small), nothing gets cleanly deleted, and the content is directions in a vector space, not words.
2. **Features are directions, and models use superposition.** This is hard because we expect one neuron to mean one concept. Models represent more features than they have neurons by using overlapping directions. That works because most features are rarely active at the same time. It's why neurons look messy, and why sparse autoencoders (SAEs) exist.
   *Analogy:* hot-desking. More staff than desks works if people are rarely in at the same time. *Where it breaks:* a feature doesn't own a desk (a neuron). It is spread across many neurons, and the cost of sharing is small noise ("interference"), not a clash over a seat.
3. **Represented is not the same as used.** A linear probe that can read "is this statement true?" from the activations shows the information is there. It does not show the model relies on it. Interventions (ablating, patching, steering) test whether it's used.
   *PM analogy:* a dashboard correlation vs an A/B test. *Where it breaks:* inside a model you can rerun the exact same "user" (the same prompt) with one thing changed and no noise. But a patched activation can create internal states the model never produces on its own, like testing a UI state no real user can reach. You'll meet this caveat again at L3–L4.

**Non-examples that sharpen the idea:**
- Asking the model to explain its own reasoning: that's self-report, which is behavioural.
- Benchmark evals: they test the model from outside, as a black box.
- An attention heat map on its own: it shows where information was read from, not whether it mattered.

**Knowledge checklist**
- [ ] Next-token prediction: tokens, logits, softmax, sampling; training vs inference
- [ ] Embedding and unembedding
- [ ] Residual stream: what reads from it, and what writes (adds) to it
- [ ] Attention head: queries and keys decide where to look; values and output decide what to move; the causal mask
- [ ] MLP layers: they process each position separately. Evidence puts many factual associations in middle-layer MLPs (ROME, Meng et al. 2022†); the details are still debated.
- [ ] LayerNorm (its role only); GPT-2 small's shape: 12 layers × 12 heads, width 768, ~124M parameters
- [ ] Features, polysemanticity, superposition, and why sparsity makes superposition possible
- [ ] Circuits, with induction heads as the canonical example ("A B … A → B")
- [ ] The method families at story level: probes, logit lens, ablation and patching, steering, SAEs, attribution graphs. Which ones are observational and which interventional.
- [ ] Why the field matters, with a 2025–26 example: Anthropic's attribution graphs, or MIT Technology Review naming mech interp one of its *10 Breakthrough Technologies 2026* (Jan 2026)
- [ ] Four misconceptions corrected: "attention is the explanation"; "one neuron is one concept"; "the chain of thought is the real computation"; "nobody can know what's inside"
- [ ] ⚠ Python and NumPy fluency: functions, arrays, vectorised operations
- [ ] ⚠ PyTorch basics: tensors, shapes, broadcasting, autograd; `einops` for reshaping
- [ ] ⚠ Linear algebra refresh: vectors, matrix multiplication as a linear map, the dot product as similarity and projection, change of basis

**How to acquire it**
1. **Prequestions before each video** (3 min). For example: "What do you think an attention head is for?" Wrong guesses make the explanation that follows stick better (the pretesting effect).
2. **Pause and predict** during the 3Blue1Brown videos. Stop before each reveal and guess. This turns watching into generating.
3. **Draw the transformer from memory** after each concept session, then compare with the source. Drawing plus retrieval is a strong combination, and diagrams v1, v2 and v3 become your progress bar.
4. **A code track every week** (one session in three): micrograd → PyTorch tensors → `einops` → a toy attention head. The next bridge is mostly code, and starting now prevents the most common stall.
5. **Flashcards in Anki with the FSRS scheduler.** Put a term on the front and *its role in the mechanism* on the back, not a dictionary definition. Spaced retrieval slows forgetting the most. 30 starter cards are attached.
6. **Teach one level down.** In week 5, give a 10-minute "what's inside an LLM" talk to your product team. Explaining to others exposes gaps fast, and the talk is useful at work.
7. **Misconception hunter.** An AI tutor gives you 8 true/false statements, one at a time (prompt in §4).

**Resources** (checked 9 Dec 2026 unless marked †)
- **Spine: *Deep Learning*, chapters 5–7 — 3Blue1Brown (Grant Sanderson), 2024**
  - Type, cost: video with lesson pages · free · https://www.3blue1brown.com/topics/neural-networks
  - *Use:* ch. 5 (what a GPT is, embeddings), ch. 6 (attention), ch. 7 ("How might LLMs store facts": the MLPs). Watch each twice: once with pause-and-predict, once after drawing your diagram. If backprop is foggy, do ch. 1–4 first.
  - *Time:* roughly 75 min of video, about 8 h with the exercises.
- **Code track: *Neural Networks: Zero to Hero* — Andrej Karpathy**
  - Type, cost: videos and code · free · https://karpathy.ai/zero-to-hero.html
  - *Use:* the micrograd lecture (backprop from scratch, which ties straight back to Ng) and the first makemore lecture (a bigram model in PyTorch). Code along, then rebuild without the video.
  - *Time:* about 10 h. His "Let's build GPT" opens Bridge 2.
- **Prerequisite map: *A Barebones Guide to Mechanistic Interpretability Prerequisites* — Neel Nanda**
  - Type, cost: short guide · free · https://neelnanda.io/mechanistic-interpretability/prereqs
  - *Use:* as your week-1 checklist. It argues that people overestimate the maths needed. For tensor and `einops` drills, use the prerequisite exercises in ARENA Chapter 0 (https://learn.arena.education).
  - *Time:* 30 min for the guide, about 4 h for the drills.
- **Explore: Neuronpedia**
  - Type, cost: interactive site · free · https://www.neuronpedia.org
  - *Use:* in week 3, browse SAE features for a Gemma model. Google DeepMind's Gemma Scope 2 (Dec 2025) provides SAEs and transcoders for every layer of every Gemma 3 size. Find one clean feature and one messy (polysemantic) one, and write down why you'd call each one that.
  - *Time:* 1–2 h.
- **First research read: "Tracing the thoughts of a large language model" — Anthropic, 2025**
  - Type, cost: article · free · https://www.anthropic.com/research/tracing-thoughts-language-model
  - *Use:* in week 5, as your first look at what research findings look like. Predict before each section.
  - *Time:* about 1 h.
- **Reference: *Essence of Linear Algebra* — 3Blue1Brown †**
  - *Use:* the chapters on vectors, linear transformations, matrix multiplication, dot products and change of basis.
  - *Time:* about 3 h.

**Practice and project**
- **(a)** A one-page "What happens inside an LLM when it answers", with your own diagram, and the 10-minute talk to colleagues.
- **(b)** A Colab notebook in which you write softmax and one causal attention head yourself on toy tensors, with shape asserts at every step.

Both become evidence for the exit test.

**Weekly plan.** Three sessions of about 110 min a week. Each session opens with 10 min of Anki or recall and closes with a 3-question exit ticket (one recall, one application, one "explain why"). All dates are in the attached calendar.

| Week | A: concept | B: code | C: consolidate |
|---|---|---|---|
| 1 (14–20 Dec) | 3B1B ch. 5, diagram v1 | Self-check; Python/NumPy; micrograd part 1 | 3B1B ch. 6 (attention); start Anki |
| 2 (21–23 Dec) | 3B1B ch. 7; diagram v2 | Finish micrograd; rebuild the `Value` class from memory | Holiday break to 3 Jan: Anki only, optional |
| 3 (4–10 Jan) | Features and superposition; Neuronpedia | PyTorch tensors; `einops` drills | Misconception hunter; sort 10 evidence claims |
| 4 (11–17 Jan) | The method families at story level | makemore (bigram) | Linear algebra refresh and exercises |
| 5 (18–24 Jan) | Induction heads; the Anthropic article; one-pager | Softmax and an attention head, no AI | Give the talk; note the questions you couldn't answer |
| 6 (25–31 Jan) | **Exit test** | Fix the gaps it found | Set up Bridge 2: Colab, ARENA, first 30 min of "Let's build GPT" |

*Spaced reviews:* the calendar adds 5-minute closed-book recalls 1, 7 and 30 days after each session. Anki handles the cards.

**Exit test (boss fight).** Closed book, no AI. You pass when all five are met.
1. From memory, draw the path from input text to next-token probabilities: embedding, residual stream, attention, MLP, LayerNorm, unembedding, softmax. Explain it to a non-technical colleague in 3 minutes.
2. Explain the difference between what an attention head does and what an MLP does, with one example each.
3. Classify 8 claims as observational or interventional evidence. For each, say what it shows and what it doesn't. Examples: "a probe reads sentiment with 95% accuracy at layer 6"; "zeroing head 9.6 breaks the task"; "the model attends strongly to the name".
4. Explain superposition, and why it makes single neurons hard to read, using an analogy and its limit.
5. In a blank notebook, implement softmax and a single causal attention head on random tensors with correct shapes, in 45 minutes or less. Documentation is allowed; AI and copied code are not.

**Traps**
- *Infotainment:* ten explainer videos and nothing retrieved. Fix: after each video, close it and redraw.
- *Skipping the code track* because the concepts are more fun. If you do, Bridge 2 stalls in its first week.
- *Vocabulary without mechanism:* if you can't say what reads from and writes to the residual stream, you don't have it yet.
- *Taking analogies literally:* the "shared doc" has no words in it.

**Estimated time:** about 35 h over 6 study weeks. If the self-check flagged Python, about 55 h, and Bridge 2 starts in March.

---

## 3. Later bridges (recalibrate after each exit test)

### L2 → L3, "from story to code" · Feb–Jul 2027 · ~140 h

**The shift.** You stop describing mechanisms and start implementing and measuring them. You write the model, hook its activations, intervene, and make a causal claim backed by a metric, and you also say what the experiment doesn't show.

**Threshold concepts**
1. **QK and OV circuits.** A head is two separable computations: where to look (QK) and what to move (OV). Heads compose with each other, and that composition is how induction heads are built.
2. **Patching as a controlled experiment.** You compare clean and corrupted prompts using a logit-difference metric. Noising (corrupted into clean) tests whether a component is necessary; denoising (clean into corrupted) tests whether it is sufficient.
3. **From superposition to dictionary learning.** Why SAEs exist; their loss (reconstruction plus sparsity); their failure modes: dead latents, feature splitting and absorption, reconstruction error.

**Spine: ARENA, Chapter 1 "Transformer Interpretability"** — free, self-paced exercises with tests and solutions — https://learn.arena.education/chapter1_transformer_interp/
- *Order:* 1.1 Transformers from Scratch → 1.2 Intro to Mech Interp (TransformerLens, hooks, induction heads) → 1.4.1 Indirect Object Identification → 1.3.1 Linear Probes → 1.3.2 Function Vectors & Model Steering (nnsight) → 1.3.3 Interpretability with SAEs.
- The section list is as it appeared on the site in my 9 Dec 2026 search. It changes, so follow the site's current numbering.
- *Warm-up:* Karpathy's "Let's build GPT: from scratch, in code, spelled out" (1 h 56 min). Code along, then rebuild it.

**Papers to read alongside.** Read each twice, the first pass a quick skim and the second for the method. Give one of them a third pass in which you rebuild the argument yourself.
1. Elhage et al. (2021), *A Mathematical Framework for Transformer Circuits*† — https://transformer-circuits.pub/2021/framework/index.html. Read it with ARENA 1.2. It's dense: take the zero-, one- and two-layer sections alongside the exercises.
2. Olsson et al. (2022), *In-context Learning and Induction Heads*†. Read it with ARENA 1.2.
3. Wang et al. (2022), *Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 small*† — arXiv 2211.00593. Read it with ARENA 1.4.1.
4. Heimersheim & Nanda (2024), *How to use and interpret activation patching* — arXiv 2404.15255. Read it before your first mini-project. It covers choosing metrics and corrupted prompts, and going from coarse to fine patching.
5. Elhage et al. (2022), *Toy Models of Superposition* — arXiv 2209.10652. Then Bricken et al. (2023), *Towards Monosemanticity*† — https://transformer-circuits.pub/2023/monosemantic-features/index.html. Read both with ARENA 1.3.3.
6. Arditi et al. (2024), *Refusal in Language Models Is Mediated by a Single Direction* (NeurIPS 2024) — arXiv 2406.11717. Read it with ARENA 1.3.2. It's a clean example of finding a direction and then proving it's used.

*Reference, for lookup only:* Ferrando et al. (2024), *A Primer on the Inner Workings of Transformer-based Language Models*, arXiv 2405.00208.

**Tools:** TransformerLens, nnsight, SAELens, Neuronpedia.
- ⚠ **Version warning.** TransformerLens 3 (the current version) deprecates `HookedTransformer` in favour of `TransformerBridge`. Old code still runs through a compatibility layer, but by default the activations differ, because TransformerBridge doesn't fold LayerNorm. Call `enable_compatibility_mode()` to get the old numbers.
- If your numbers don't match ARENA's tests, first install the library versions ARENA's setup specifies, and only then debug your own code.
- Migration guide: https://transformerlensorg.github.io/TransformerLens/content/migrating_to_v3.html

**Practice: two mini-projects.** Neel Nanda's research guide warns against reading for months before coding; small projects teach faster. Each mini-project takes about two weeks of sessions.
- *Example questions on GPT-2 small:* which heads let it complete acronyms such as "The Federal Bureau of Investigation (F"? Is there a "question vs statement" direction, and does steering along it change the outputs?
- Write each one up as a 1–2-page lab note: hypothesis, method, metric, result, and what would falsify it. (Experiment docs, which you already know how to write.)

**Monthly shape**

| Month | Work |
|---|---|
| Feb | Karpathy's GPT; ARENA 1.1 |
| Mar | ARENA 1.2; papers 1–2 |
| Apr | Paper 4; ARENA 1.4.1; paper 3 |
| May | Mini-project 1 |
| Jun | ARENA 1.3.1–1.3.3; papers 5–6 |
| Jul | Mini-project 2; exit test |

**Exit test.** No AI. Documentation is allowed for API lookups only.
1. From a blank file, implement a GPT-2-small forward pass that matches the reference logits (ARENA 1.1's tests), within 3 sessions.
2. Pick a behaviour you haven't studied. Run residual-stream patching, then per-head patching, with a logit-difference metric. Say what it shows, what it doesn't, and one alternative explanation.
3. Explain QK/OV and induction heads with a diagram. Predict an induction head's attention pattern on a repeated random-token sequence *before* you plot it.
4. Write down the SAE loss, explain each term, and name two failure modes.
5. Explain why 95% probe accuracy doesn't show the model uses a feature, and design the intervention that would.

**Traps**
- *Tutorial hell:* reading ARENA's solutions instead of writing your own code.
- *AI autocomplete:* letting it write the exercises for you.
- *Version hell:* see the version warning above.
- *Reading every paper before coding anything.*

### L3 → L4, "from tutorials to the literature and your own question" · Aug–Dec 2027 · ~105 h

**The shift.** You move from reproducing known circuits with guidance to *judging evidence*. You learn which method answers which question, which baseline it has to beat, and when an explanation describes a replacement model rather than the real one. You also stop working on given problems and start working on a question you scoped yourself.

**Threshold concepts**
1. **Validation and faithfulness.** An interpretation is a hypothesis about the model. SAEs, transcoders and attribution graphs describe a *replacement* model, so their claims need causal checks on the real one. The *Circuit Tracing* paper says this about its own method.
2. **Baselines.** A sophisticated method has to beat a linear probe or simple prompting. Kantamneni et al. (ICML 2025) found that probes built on SAE features did not reliably beat plain baselines.
3. **Research taste.** A question small enough for two weeks and important enough to matter.

**Spine**
- **The map:** Sharkey et al. (2025), *Open Problems in Mechanistic Interpretability* — 29 authors across several labs, TMLR 2025 — arXiv 2501.16496.
- **The method:** Neel Nanda, *How To Become A Mechanistic Interpretability Researcher* (last updated 2 Sep 2025) — https://www.lesswrong.com/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher. Use its stages 2 and 3: 1–5-day mini-projects, then 1–2-week sprints.

**Reading list, kept in a literature matrix.** For each paper record: claim, model, method, observational or causal, baseline, main limitation. No new paper until the last one is in the matrix.
- **The methods frontier:**
  - Ameisen et al. (2025), *Circuit Tracing* — https://transformer-circuits.pub/2025/attribution-graphs/methods.html
  - Lindsey et al. (2025), *On the Biology of a Large Language Model* — https://transformer-circuits.pub/2025/attribution-graphs/biology.html
  - Templeton et al. (2024), *Scaling Monosemanticity*†
- **The usefulness debate:**
  - Kantamneni et al. (2025), *Are Sparse Autoencoders Useful? A Case Study in Sparse Probing* — arXiv 2502.16681
  - Neel Nanda's posts "Negative Results for SAEs On Downstream Tasks" (Mar 2025) and "A Pragmatic Vision for Interpretability" (Dec 2025). Together they describe the Google DeepMind team's shift from ambitious reverse-engineering to work that can be validated on today's models. Search for the titles on LessWrong or the Alignment Forum.
- **2026 work to practise critique on:**
  - Anthropic's *Natural Language Autoencoders* (May 2026) — https://transformer-circuits.pub/2026/nla/index.html. Read it together with the critique *Natural Language Autoencoders Identify Without Explaining* (arXiv 2610.32691; I found it in search but haven't read it). Together they make a ready-made debate.
  - Anthropic's *Verbalizable Representations Form a Global Workspace in Language Models* (Jul 2026), the "J-lens" paper — arXiv 2607.15495. Good practice in separating what the authors claim from how the press covered it.

**Tools**
- circuit-tracer: Anthropic's open-source attribution-graph library (May 2025), with Neuronpedia's frontend for exploring the graphs.
- Gemma Scope 2's SAEs and transcoders, loaded through SAELens.
- nnsight.

**Replication** (Sep, about 25 h). Choose one:
- **(a)** Kantamneni et al.'s sparse-probing comparison on 2–3 datasets: Gemma Scope 2 SAE features vs a plain linear probe.
- **(b)** The refusal direction on a small open chat model, including the ablation and addition experiments.
- **(c)** An attribution graph with circuit-tracer for a two-step reasoning prompt on Gemma, then validate it with interventions.

Publish the code and a short write-up on GitHub, including where your numbers differ from the paper's.

**Research sprint** (Oct–Nov, about 40 h). One question, scoped with the *Open Problems* paper and Nanda's guide.
- *A PM-flavoured example:* "Can a probe in a small open model flag answers it's about to hallucinate, and does it beat simply asking the model how confident it is?"
- Search what's already been done first; that search is part of research.
- Post the write-up on LessWrong or GitHub and ask for feedback. Your PM skills (scoping, prioritising, writing for a reader) matter more here than at any earlier stage. They fit the "pragmatic" direction of the field well.

**Feedback and people**
- **Communities:** the Open Source Mechanistic Interpretability Slack† and the EleutherAI Discord†. Invite links change, so search for them.
- **Part-time mentored programmes:** for example SPAR†.
- **MATS** (https://www.matsprogram.org). Applications for the Winter 2027 cohort closed in September 2026; Neel Nanda's stream closed on 4 Sep and asked applicants to spend a weekend on a research task. MATS is full-time and in person (Berkeley or London), which may not fit your job. Still, applying in the next cycle (check the dates in spring 2027) is a good forcing function and a free outside evaluation of your level.

**L4 exam** (Dec 2027). No AI. Closed book, except for the paper you're given.
1. Spend 90 minutes on an interp paper you haven't read (published after Oct 2027). Write a one-page review: the claim, the evidence, its main methodological weakness, and the experiment you'd run next.
2. Explain three live debates, with dates and the strongest evidence on each side.
3. Choose and justify a method for three scenarios: "Does the model use feature X for task Y?"; "Cheaply flag deceptive answers in production"; "Explain one surprising output."
4. Your replication repo and sprint write-up are judged competent by someone with interp research experience: a mentor, a programme reviewer, or a researcher who comments in substance.
5. Explain your sprint result at L1 and at L2, in one minute each.

**Traps**
- *Collector's fallacy:* hoarding PDFs instead of reading them.
- *A fancy method with no baseline.*
- *Over-claiming* from one prompt or one model.
- *Trusting AI summaries or citations.* In this field they still invent paper titles.
- *Never posting* because it isn't perfect.

### L4 → L5 (beyond this year)
This takes years, not months: a research role or a PhD, papers others build on, reviewing other people's work. In December 2027, decide whether you want that path. The alternative is to stay a PM at L4 who can read and run interp work. That combination is rare, and valuable on AI product teams.

---

## 4. Your AI study stack

- **A tutor grounded in your spine.** Use Claude (learning mode), ChatGPT (study mode) or Gemini (Guided Learning), and paste in the current ARENA page or paper.
- **The coding rule for Bridges 1–2.** Turn off AI autocomplete during the exercises. Then:
  1. Make a real attempt for 20 minutes.
  2. Ask the AI for a *hint*, not code.
  3. Read ARENA's solution.
  4. The next day, re-implement it from memory.

  Neel Nanda recommends using LLMs heavily for learning, and this rule keeps them explaining rather than doing your work. From Bridge 3 onward, using AI coding assistants for experiment plumbing is normal research practice. From then on, your AI-free checkpoints test your reasoning and experimental design rather than your typing.
- **Retrieval.** Anki with FSRS. Start with the 30 attached cards, then add 3–5 cards per session from your own errors.
- **AI-free checkpoints.** A 30-minute closed-book quiz in the last session of every month (write the questions a week earlier), plus each exit test. AI help makes you *feel* you've learned more than you have; these checkpoints measure what you can do on your own.
- **Verification.** Check every paper an AI mentions on arXiv or Semantic Scholar before you rely on it.
- **People.** One study buddy doing ARENA at your pace. An interp community from Bridge 2 onward. Your colleagues as the "one level down" audience.

**Copy-paste prompts**

> **Socratic tutor (ARENA):** You are my tutor for mechanistic interpretability. On a 5-level scale (child → teen → undergraduate → grad student → expert) I'm at L2, working toward L3. Use ONLY the ARENA section I've pasted as the source of truth and tell me when something isn't covered. Before explaining anything, ask me to predict or try. Ask one question at a time and wait. If my code is wrong, point to the line and give a hint, never corrected code. After my second failed attempt, explain the concept with a small worked example, then give me a similar exercise. Make me state tensor shapes at every step.

> **Paper reading coach:** I'm reading [paper], attached. Guide me through three passes. Pass 1: ask me for the claim, the contribution and the type of evidence (observational or interventional). Pass 2: make me reconstruct the method and the main figures; ask before telling. Pass 3: help me find the assumptions, the missing baselines and what a follow-up should test. Don't summarise it for me. Don't cite papers I haven't given you unless you mark them "to verify".

> **Misconception hunter:** Give me 8 true/false statements about how transformers and interpretability methods work. Target common L2 misconceptions: attention as explanation, neurons as concepts, probes as proof, chain of thought as the real computation. One at a time. After each answer, explain why in 2–3 sentences, then make a flashcard for anything I got wrong.

---

## 5. First step today (25 minutes)

1. **5 min.** Without looking anything up, write your answer to: "When I type 'The Eiffel Tower is in the city of', what happens inside the model before 'Paris' comes out?" Draw boxes and arrows, however vague.
2. **15 min.** Watch the first part of 3Blue1Brown *Deep Learning* chapter 5. Pause to predict before each new idea.
3. **5 min.** Close the video. Redraw your diagram and mark what changed in a different colour. Keep it: this is diagram v1.

Then import the Anki file and add the calendar to yours. It has three sessions a week, all at 19:00; drag the Saturday ones to whenever suits you.

---

### Companion files
- `mech-interp-bridge1-anki.txt`: 30 flashcards for Bridge 1, tagged by level. Import with Anki → File → Import.
- `mech-interp-bridge1-schedule.ics` and `.md`: the Bridge 1 sessions from 9 Dec to 30 Jan, with 5-minute spaced reviews.

**A note on sources.** I checked by web search on 9 Dec 2026:
- ARENA's Chapter 1 structure
- Neel Nanda's guides
- Karpathy's course page and 3Blue1Brown's series
- TransformerLens 3
- circuit-tracer, Neuronpedia and Gemma Scope 2
- MATS dates
- the arXiv IDs given above
- the 2025–26 papers

Items marked † are canonical papers and resources cited from memory and not re-checked today. I couldn't open web pages directly, only search results, so I haven't verified the links themselves.

The field moves monthly, and my own knowledge has a cutoff, so the 2026 items come from search. Before Bridge 3, run a fresh search, for example "mechanistic interpretability review 2027", or check the Transformer Circuits thread and the Neuronpedia blog.

## Progress log
| Date | Bridge / chunk | Exit ticket or test score | Errors and misconceptions | Next review |
|---|---|---|---|---|
| 2026-12-09 | First step: diagram v1 | | | 2026-12-10 |
