# Your roadmap: from LLM power user to junior mech-interp researcher in 12 months (~6 h/week)

## Short version

- **Where you are:** about **rung 1 of 5**. You know the vocabulary of classical ML from the Ng course, and you have strong intuitions about how LLMs behave. What you don't have yet is a working model of what happens inside the network between the input tokens and the output token. You're probably also missing PyTorch fluency, and that's usually the real bottleneck, more than the math.
- **The budget:** 6 h × 52 weeks ≈ **310 hours**. That's roughly one full-time ARENA bootcamp plus one research sprint. It's enough to reach the target below, but only if you spend about 70% of your time writing code and running experiments, and only about 30% reading.
- **What "grad-student level" means after a year:** you can read a new interpretability paper and critique it. You can run the standard toolkit (logit lens, activation patching, probes, steering, SAE features, attribution graphs) on an open model and interpret the results skeptically. You've replicated at least one known result. And you've published at least one small original project with code and a write-up. That makes you a credible applicant to a part-time mentored program like SPAR. Research taste and the breadth of a second-year PhD student take longer. That's normal, not a failure of the plan.

---

## 1. The ladder, and where you are on it

| Rung | Name | You can... | Evidence you're there |
|---|---|---|---|
| 0 | Power user | Use LLMs well; treat them as a black box | You, already |
| **1** | **Conceptual** | Explain loss, gradient descent, overfitting; have a fuzzy idea of "attention" | **You, mostly**: the Ng course gives you this |
| 2 | Builder | Implement and train a small transformer in PyTorch; read tensor shapes fluently | You built a GPT from scratch and it generates text |
| 3 | Practitioner | Reproduce known interp results with standard tools (induction heads, IOI circuit, probes, patching, steering) | Notebooks that reproduce the paper's plots |
| 4 | Critical reader / replicator | Read current papers (SAEs, transcoders, attribution graphs, activation oracles), know their failure modes, replicate a result in a new setting | A replication with honest caveats and baselines |
| 5 | Junior researcher ("grad-student level") | Pick a question, design experiments with baselines and sanity checks, write it up credibly | A public write-up that researchers take seriously |

**10-minute self-check to place yourself more precisely.** I can't ask you these, so answer them yourself.

1. **Python:** Can you write a NumPy `softmax(x)` from memory? If you did the original Octave/MATLAB version of Ng's course, you may not be able to. If the answer is no, **add 3–4 weeks** of Python before Phase 1. Any short course works, for example Kaggle Learn's Python course, plus daily practice with an LLM as your tutor. Take the time out of the buffer weeks.
2. **Backprop:** Can you explain what backpropagation computes and why it's needed? If not, Karpathy's *micrograd* in Phase 1 is required for you, not optional.
3. **Linear algebra:** Do you know what a dot product tells you geometrically, and what it means to multiply a vector by a matrix? If not, watch 3Blue1Brown's *Essence of Linear Algebra* first: the chapters on linear transformations, matrix multiplication, dot products and change of basis (about 2 hours). Mech interp is almost entirely "vectors in a high-dimensional space, read out by dot products".
4. **Attention:** Can you say in one sentence what attention does? I expect not yet. Phase 1 fixes that.

---

## 2. Why the plan looks like this (the field as of late 2026)

So you learn the current version of the field, not the 2023 one, here is what changed:

- **The classics are still the foundation** for intuition: the circuits framework, induction heads, the IOI circuit, superposition.
- **Sparse autoencoders (SAEs) were the big bet of 2023–24, and they underdelivered.** On practical tasks they often lose to simple linear probes ([Kantamneni et al., 2025](https://arxiv.org/abs/2502.16681)). Neel Nanda's team at Google DeepMind publicly pivoted to "**pragmatic interpretability**" in December 2025 ([post](https://www.lesswrong.com/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability)). The idea: judge methods by whether they help with real tasks, and always compare against simple baselines such as probes, steering and plain prompting.
- **Circuit-finding today means transcoders plus attribution graphs.** Anthropic [open-sourced its circuit-tracing tools](https://www.anthropic.com/research/open-source-circuit-tracing) in May 2025, with an interactive frontend on Neuronpedia. Google DeepMind released **[Gemma Scope 2](https://deepmind.google/models/gemma/gemma-scope/)** in December 2025: SAEs and transcoders for every layer of every Gemma 3 size from 270M to 27B. That gives you free, ready-made tools on small models.
- **Newer directions:** *Activation oracles* are LLMs trained to answer questions about another model's activations ([Karvonen et al.](https://arxiv.org/abs/2512.15674), ICML 2026 oral). *Model auditing* means using interpretability to find hidden objectives ([Marks et al., 2025](https://arxiv.org/abs/2503.10965)).
- **Tooling changed.** [TransformerLens 3.0](https://transformerlensorg.github.io/TransformerLens/content/news/release-3.0.html) (April 2026) introduced `TransformerBridge` and deprecated `HookedTransformer`. Older code still runs through a compatibility layer. Practical rule: **when you work through a tutorial, install the exact library versions it pins.** For your own projects later, use TransformerBridge or [nnsight](https://arxiv.org/abs/2407.14561).

**Implication for you:** learn the classics for intuition, but practice mostly with probes, steering and attribution graphs, and build the habit of always running a baseline.

The plan below follows Neel Nanda's guide [*How To Become A Mechanistic Interpretability Researcher*](https://www.alignmentforum.org/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher) (last updated September 2025), adjusted for 6 hours a week. Its core message: learn the minimum basics quickly, then learn by doing mini-projects. Don't spend months reading papers before you write code. Read that guide in week 1; it's the best single document for where you're heading.

The main hands-on curriculum is **ARENA**, free Colab-style exercises with solutions, on [GitHub](https://github.com/callummcdougall/ARENA_3.0). In Chapter 1, only the first two exercise sets (1.1 *Transformers from scratch*, 1.2 *Intro to mech interp*) are core; the rest are optional modules. In 2026 ARENA added sets on **linear probes, activation oracles and attribution graphs**.

---

## 3. The 12-month plan

**Weekly rhythm (6 h):** two 2-hour build sessions, for example Tuesday and Thursday evenings, and one 2-hour session (say Saturday) for reading and writing. Keep a running research log (a single Google Doc is fine) with date, what you tried, what you expected and what happened.

| Phase | Weeks | Hours | Goal (rung) |
|---|---|---|---|
| 1. Foundations | 1–6 | 36 | Rung 1 → 2 |
| 2. Transformer internals | 7–12 | 36 | Solid rung 2 |
| 3. Core interp toolkit | 13–22 | 60 | Rung 3 |
| 4. The modern stack | 23–32 | 60 | Rung 3 → 4 |
| 5. Research | 33–48 | 96 | Rung 4 → 5 |
| Buffer | 49–52 | 24 | Life happens |

### Phase 1: Foundations (weeks 1–6, ~36 h)
- **Week 1:** Set up Google Colab and a GitHub account, and start your log. Watch 3Blue1Brown's *Neural Networks* series: chapters 1–4 as a refresher, then **chapters 5–7 on transformers** ("But what is a GPT?", attention, and "How might LLMs store facts"). Read Neel's guide.
- **Weeks 2–3:** Andrej Karpathy's *Neural Networks: Zero to Hero* series, first **micrograd** and then **makemore part 1**. Type the code yourself; don't just watch.
- **Weeks 4–6:** Karpathy's **"Let's build GPT: from scratch, in code, spelled out"**. Train a character-level GPT on Shakespeare in Colab. Alongside it, do ARENA's **0.0 Prerequisites** (einops, einsum, tensor manipulation) as short drills.
- **Skip:** the rest of ARENA Chapter 0 (CNNs, GANs, VAEs), any general deep learning specialization, and the RL chapter.
- **Checkpoint:** From a blank notebook, implement one attention head's forward pass. Explain the "residual stream" to a colleague in 3 minutes. Your tiny GPT produces Shakespeare-ish text.

### Phase 2: Transformer internals (weeks 7–12, ~36 h)
- **ARENA 1.1, *Transformers from scratch* (~20 h at your pace):** implement GPT-2 small component by component, load the real weights, and sample text.
- **Read [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/index.html) (Elhage et al., 2021), ~8 h.** This is the single most important conceptual paper in the field. It's dense, so read it in three passes over three weeks. Neel Nanda's video walkthrough of the paper helps.
- Rewatch 3B1B chapters 6–7. They'll make much more sense now.
- **Checkpoint:** Your GPT-2 implementation matches the reference model's outputs. You can explain the QK circuit versus the OV circuit, and why a one-layer attention-only model amounts to "bigrams + skip-trigrams".

### Phase 3: The core interpretability toolkit (weeks 13–22, ~60 h)
- **ARENA 1.2, *Intro to mech interp* (~15 h):** the TransformerLens hooks API, direct logit attribution, and finding **induction heads**. Read with it: *In-context Learning and Induction Heads* (Olsson et al., 2022).
- **ARENA's Indirect Object Identification (IOI) set (~15 h):** find a real circuit in GPT-2 small using activation patching and path patching. Read with it: *Interpretability in the Wild* (Wang et al., 2022), and the practical guide [*How to use and interpret activation patching*](https://arxiv.org/abs/2404.15255) (Heimersheim & Nanda, 2024).
- **ARENA's new linear-probes set (~10 h):** it replicates *The Geometry of Truth* (Marks & Tegmark, 2023). Also learn the **logit lens**, which reads the model's "current guess" at each layer.
- **Mini-project 1 (weeks 21–22, ~12 h):** use logit attribution and activation patching on GPT-2 small for one simple task. A good choice is year comparison: "The war lasted from 1732 to 17__". Write down your hypothesis first. Only afterwards compare against *How does GPT-2 compute greater-than?* (Hanna et al., 2023). Write it up in about 1,500 words with plots.
- **Checkpoint:** Given a new prompt template, you can produce a plot-backed story of which components matter, along with an honest list of what you haven't shown.

### Phase 4: The modern stack (weeks 23–32, ~60 h)
- **Superposition and SAEs (~15 h):** read [*Toy Models of Superposition*](https://transformer-circuits.pub/2022/toy_model/index.html), then do ARENA's superposition and SAE exercises. Skim [*Towards Monosemanticity*](https://transformer-circuits.pub/2023/monosemantic-features/index.html) and [*Scaling Monosemanticity*](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html). Spend a session browsing Gemma Scope 2 features on **Neuronpedia** in your browser.
- **Steering (~10 h):** ARENA's steering exercises, or a replication of *Refusal in Language Models Is Mediated by a Single Direction* (Arditi et al., 2024) on a small open chat model. The method is to find a direction with a difference of means, then test ablation and addition. Also read *Activation Addition* (Turner et al., 2023).
- **Attribution graphs (~15 h):** skim the [*Circuit Tracing* methods paper](https://transformer-circuits.pub/2025/attribution-graphs/methods.html), then read 3–4 case studies from [*On the Biology of a Large Language Model*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html). The two-hop "capital of the state containing Dallas" example and the poetry planning example are good ones. Then do **ARENA's attribution-graph exercises**, which have you build graphs from scratch, or use the **`circuit-tracer`** library and Neuronpedia's graph UI.
- **Critical reading (~5 h):** the SAE-versus-probes paper ([Kantamneni et al.](https://arxiv.org/abs/2502.16681)), the [Pragmatic Vision post](https://www.lesswrong.com/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability), and the introduction plus one section of [*Open Problems in Mechanistic Interpretability*](https://arxiv.org/abs/2501.16496) (Sharkey et al., 2025).
- **Mini-project 2 (~15 h):** pick a behavior in Gemma 3 (270M or 1B) or Gemma 2 2B. Use an attribution graph or SAE features to form a hypothesis. **Validate it with an intervention** (ablate or steer the feature and check that the output changes as predicted). **Compare against a linear-probe baseline.**
- **Checkpoint:** You can explain what SAEs, transcoders and attribution graphs are good and bad at, and your project includes a baseline.

### Phase 5: Research (weeks 33–48, ~96 h)
This follows the explore → understand → distill structure of Neel's guide.
- **Week 33 (6 h):** write a **one-page proposal** with the question, why it matters, the proxy metric that would show progress, the baseline, and the first three experiments. This is where your PM skills are a real advantage. Ask an LLM to red-team the proposal, and post it in a community channel for feedback.
- **Weeks 34–37 (24 h), explore:** many fast, small experiments. Optimize for surprise, not for polish.
- **Weeks 38–43 (36 h), understand:** commit to 1–2 hypotheses. Test them with interventions, baselines and controls, and try hard to break your own story.
- **Weeks 44–46 (18 h), distill:** a write-up of 2,000–4,000 words, plus a clean repo, posted on LessWrong/Alignment Forum or your own blog. Use the template: claim, evidence, limitations, what I'd do next.
- **Weeks 47–48 (12 h):** handle feedback, write a short follow-up, and send applications (see section 5).
- **Where to find a question:** the *Open Problems* paper; Neel Nanda's MATS "research directions" posts; Anthropic's monthly [Circuits Updates](https://transformer-circuits.pub) (for example, the October 2026 update introduced the "J++ lens", with a Neuronpedia demo). A replication of a circuits-update finding on a different model is a perfectly good first project.
- **Example scoped questions that fit Colab and small models:**
  - Does a steering vector for X (sycophancy, formality, refusal) transfer across prompt formats and model sizes in the Gemma 3 family?
  - Can a linear probe predict *before generation* that a small model is about to get an arithmetic or date question wrong, and do SAE or transcoder features beat the probe?
  - Take a behavior you've seen in products (language switching, unit conversion, date math) and trace where it's computed with attribution graphs.

**Compute:** the free Colab tier covers Phases 1–3 (GPT-2 small). For Phases 4–5, budget about $10–50 a month for Colab Pro or rented GPU hours, or use Neuronpedia in the browser and NDIF/nnsight for remote access to larger models.

**If you can take a vacation week:** 40 focused hours equals almost 7 normal weeks. The best places to spend it are ARENA 1.1–1.2 (Phase 2–3) or the explore phase of your research project.

---

## 4. How to practice (the habits matter more than the reading list)

1. **Predict before you run.** Before every experiment, write one line in your log saying what you expect. Comparing predictions to results is how research taste forms.
2. **Re-implement from memory.** After each ARENA section, start the next session by re-implementing its key function from a blank cell, for example attention or activation patching.
3. **Use a fixed paper drill.** For each core paper, write five lines: the claim, the evidence, the method, the weakest point, and the experiment you'd run next. Then read the LessWrong/Alignment Forum comments to check your critique against experts'.
4. **Always run a baseline.** "My SAE feature detects X." Does a linear probe or a prompt do just as well? This is the habit that separates 2026-era researchers from 2023-era ones.
5. **Rules for using LLMs.** In Phases 1–3, use them as a Socratic tutor: to explain tensor shapes, quiz you, or debug after you've been stuck for 20 minutes. **Don't let them write your exercise code.** In Phases 4–5, use coding assistants freely for boilerplate and plotting, but check every number and every plot yourself.
6. **Write in public early.** A short post after each mini-project. Writing clearly is a core research skill, and you already have it as a PM.
7. **Find a buddy or cohort.** At 6 h/week, accountability is what keeps you going. BlueDot Impact runs cohort courses, including a 30-hour [Technical AI Safety](https://bluedot.org/courses/technical-ai-safety) course with a mech interp unit, which is useful context on *why* interp matters. It also lists an ARENA-based course page; I couldn't confirm that course's format, so check it.

---

## 5. Milestones and opportunities to aim for

| When | Target |
|---|---|
| Month 3 | Built GPT-2 from scratch; Phase 2 checkpoint passed |
| Month 5 | Mini-project 1 published |
| Month 7–8 | Mini-project 2 published. **Apply to [SPAR](https://www.lesswrong.com/posts/AacKhcv3r3DKybyMB/spar-spring-2026-130-research-projects-now-accepting):** part-time (5–20 h/week), remote, 3-month mentored projects, open to working professionals, no prior research required. This is the best fit for your schedule. Past rounds took applications around August (fall) and January (spring), so check the dates. |
| Month 11–12 | Research write-up published. Optionally, apply to **[MATS](https://www.matsprogram.org/apply)** (12 weeks full-time, Berkeley/London) or to **ARENA in person** (4–5 weeks full-time in London; housing, food and travel help, no stipend). Both need leave from work. MATS Summer 2026 applications closed January 18, 2026, and I couldn't find a Summer 2027 date yet. Even if you don't apply, Neel Nanda's stream has historically used a ~12–20-hour "make research progress on a problem of your choice" work task, which is an excellent capstone exercise in itself. |

**Honest calibration:** 310 hours is ambitious for this target but realistic, *if* your Python is already working and you protect the hands-on time. The most common ways this fails: reading too many papers instead of coding, polishing ARENA exercises forever, and picking a first research question that's too big. If you're behind at month 6, cut the scope of Phase 5. Don't cut the mini-projects.

---

## 6. Core reading list (in order; ~20 items, read *with* the exercises, not before)

**Foundations:** *A Mathematical Framework for Transformer Circuits* (2021) · *In-context Learning and Induction Heads* (2022) · *Interpretability in the Wild* (IOI, 2022) · *How to use and interpret activation patching* (2024) · *Progress Measures for Grokking via Mechanistic Interpretability* (Nanda et al., 2023, optional and fun)

**Representations and probes:** *The Geometry of Truth* (2023) · the Othello-GPT papers (Li et al., 2022; Nanda et al.'s linear-representation follow-up, 2023) · the logit lens (nostalgebraist, 2020) and the tuned lens (2023)

**Superposition and dictionary learning:** *Toy Models of Superposition* (2022) · *Towards Monosemanticity* (2023) · *Scaling Monosemanticity* (2024) · *Sparse Feature Circuits* (Marks et al., 2024) · *Transcoders Find Interpretable LLM Feature Circuits* (Dunefsky et al., 2024)

**Circuits today:** *Circuit Tracing* (methods) and *On the Biology of a Large Language Model* (2025)

**Steering and applications:** *Activation Addition* (2023) · *Refusal Is Mediated by a Single Direction* (2024) · *Auditing Language Models for Hidden Objectives* (2025) · *Activation Oracles* (2025/26)

**Field-level views:** *Are Sparse Autoencoders Useful?* (2025) · *A Pragmatic Vision for Interpretability* (2025) · *Open Problems in Mechanistic Interpretability* (2025) · Neel Nanda's *Extremely Opinionated Annotated List of My Favourite Mech Interp Papers v2* (2024), for when you want more.

**Tools you'll use:** TransformerLens · nnsight/NDIF · SAELens · Neuronpedia · circuit-tracer · Gemma Scope 2

---

### Sources
- Neel Nanda, [How To Become A Mechanistic Interpretability Researcher](https://www.alignmentforum.org/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher) (updated September 2025)
- [ARENA GitHub repo](https://github.com/callummcdougall/ARENA_3.0) · [New ARENA material: 8 exercise sets](https://www.lesswrong.com/posts/nQAN2vxv2ASjowMda/new-arena-material-8-exercise-sets-on-alignment-science-and) · [ARENA 8.0 impact report](https://www.lesswrong.com/posts/Zeigx7t9HuLNDoMQW/arena-8-0-impact-report) · [ARENA 10.0 call for applicants](https://lesswrong.com/posts/AqeCfBTi42vu4j3CW/arena-10-0-call-for-applicants)
- [A Pragmatic Vision for Interpretability](https://www.lesswrong.com/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability)
- [Anthropic: open-source circuit tracing](https://www.anthropic.com/research/open-source-circuit-tracing) · [circuit-tracer on PyPI](https://pypi.org/project/circuit-tracer/) · [Circuit Tracing methods](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) · [Transformer Circuits Thread](https://transformer-circuits.pub) · [October 2026 Circuits Update](https://transformer-circuits.pub/2026/october-update/index.html)
- [Gemma Scope](https://deepmind.google/models/gemma/gemma-scope/) · [Gemma Scope docs](https://ai.google.dev/gemma/docs/gemma_scope)
- [TransformerLens 3.0 release notes](https://transformerlensorg.github.io/TransformerLens/content/news/release-3.0.html) · [Migrating to TransformerLens 3](https://transformerlensorg.github.io/TransformerLens/content/migrating_to_v3.html)
- [NNsight and NDIF](https://arxiv.org/abs/2407.14561)
- [Activation Oracles](https://arxiv.org/abs/2512.15674) · [Auditing language models for hidden objectives](https://arxiv.org/abs/2503.10965) · [Are Sparse Autoencoders Useful?](https://arxiv.org/abs/2502.16681) · [How to use and interpret activation patching](https://arxiv.org/abs/2404.15255) · [Open Problems in Mechanistic Interpretability](https://arxiv.org/abs/2501.16496)
- [3Blue1Brown: How might LLMs store facts (Ch. 7)](https://3blue1brown.substack.com/p/how-might-llms-store-facts-chapter) · [3Blue1Brown neural networks series](https://3blue1brown.com/neural-networks)
- [Karpathy nanochat](https://github.com/karpathy/nanochat) (a good optional "build a whole chat LLM" project once you're past Phase 2)
- [MATS apply page](https://www.matsprogram.org/apply) · [MATS Summer 2026](https://matsprogram.org/program/summer-2026) · [SPAR Spring 2026 announcement](https://www.lesswrong.com/posts/AacKhcv3r3DKybyMB/spar-spring-2026-130-research-projects-now-accepting) · [Neel Nanda MATS applications post](https://www.alignmentforum.org/posts/cToqfmDuTX6CvkdKk/neel-nanda-mats-applications-open-due-aug-29)
- [BlueDot Technical AI Safety](https://bluedot.org/courses/technical-ai-safety)
- [Neel Nanda's annotated paper list v2](https://www.alignmentforum.org/posts/NfFST5Mio7BCAQHPA/an-extremely-opinionated-annotated-list-of-my-favourite)
