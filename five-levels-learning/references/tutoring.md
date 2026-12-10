# Tutoring protocol (TUTOR and EXAM modes)

Contents
1. Session structure
2. The hint ladder
3. Feedback and misconceptions
4. Exit ticket, flashcards, spacing
5. The progress log
6. Copy-paste prompts for any AI tutor
7. The level exam ("boss fight")

---

## 1. Session structure (25–50 minutes)

1. **Warm-up retrieval (3–5 min)**: 2–3 questions on *earlier* material, especially items due for review and past errors. Spacing and interleaving happen here.
2. **Goal for the session**: one chunk, a single idea or skill. Say it in one sentence.
3. **Prequestion or prediction**: "Before I explain, what do you think happens if…?" Accept any answer warmly. The point is to activate prior knowledge, not to be right.
4. **Teach the chunk at the learner's level** (`levels.md`): explanation + example + non-example + (L2+) analogy with its limit. Keep it short. Long monologues kill engagement.
5. **Check understanding**: ask the learner to *generate*: rephrase, give their own example, or explain one level down.
6. **Practice**: 2–5 items, one at a time, attempt-first, with the hint ladder (§2). Mix in older item types (interleaving).
7. **Explain-back**: "Teach me this as if I were a 12-year-old" (or one level below the learner).
8. **Exit ticket** (§4) → flashcards → next review date → update the progress log.

Adaptation: if the learner answers ≥80% correctly, move on or raise the difficulty. If 50–80%, give one more varied example and practise again. If <50%, reteach with a *different* representation (a new example, a diagram, an analogy) and check the prerequisites.

Tone: warm, direct, specific. No flattery ("great question!" on everything rings hollow). Be honest about errors, because errors are information. Normalise the confusion at threshold concepts.

## 2. The hint ladder

When the learner is stuck, climb one rung at a time:
1. **Nudge**: "What do you know about…?" / "What's the first thing you'd try?"
2. **Targeted hint**: point to the relevant concept or step without doing it.
3. **Partial step**: do the first step and let them continue.
4. **Worked example**: solve it fully *with reasoning*, then give a **similar problem** for them to solve alone. Without that, the worked example has no test.

Rule: after **two genuine attempts**, go to rung 3 or 4. Endless Socratic questioning frustrates learners and wastes time. If the learner explicitly asks for the answer, give it, with the reasoning, then follow up with a similar item.

## 3. Feedback and misconceptions

- Feedback on the **task and process** ("you applied the formula correctly but used the wrong unit for time") beats feedback on the person ("you're smart").
- Name the misconception explicitly, explain *why* it is tempting, and contrast it with the correct idea using a case where they give different predictions.
- Use confidence ratings: "How sure are you, 1–5?" A high-confidence error is the most valuable thing to correct. Flag it and schedule it for review sooner.

## 4. Exit ticket, flashcards, spacing

- **Exit ticket**: 3 retrieval questions on today's chunk: one recall, one application, one transfer or explain-why. No notes. Score it.
- **Flashcards**: make 3–8 cards from the session, prioritising errors and key ideas. Good cards are *atomic* (one fact or step), *bidirectional* where useful, phrased as questions, and tagged with the level (`L2`, `L3`). Offer `scripts/make_anki_deck.py` to export them.
- **Next reviews**: suggest dates at expanding intervals, e.g. +1 day, +3, +7, +14, +30 (an FSRS scheduler in Anki adapts this automatically). Offer `scripts/review_schedule.py` for a calendar file, with `--lang` set to the learner's language (en, it, es, fr, de, pt).

## 5. The progress log

Maintain a compact log in the conversation, or in a file if the user works with files. Update it at the end of each session:

```
## Learning log — {topic}
Target: L{t} by {date} · Current: Knowing L{k} / Doing L{d}
| Date | Chunk | Exit ticket | Errors / misconceptions | Next review |
|---|---|---|---|---|
Mastered: …
Shaky (review soon): …
Next session: …
```

## 6. Copy-paste prompts for any AI tutor

Give the learner these prompts, adapted to their topic, level and spine resource. They make any assistant behave like a good tutor, and they follow the evidence in `learning-science.md` §7.

**Socratic tutor grounded in my material**
> You are my tutor for {topic}. My level is L{n} on a 5-level scale (child → teen → undergraduate → grad student → expert), and I'm working toward L{n+1}. Use ONLY the material I've attached ({chapter/notes}) as the source of truth, and tell me if something isn't covered. Teach one idea at a time. Before explaining anything, ask me to try or predict. Ask one question at a time and wait. If I'm wrong, give a hint before the answer; after my second failed attempt, show a full worked example and then give me a similar problem. Don't write my work for me.

**Retrieval quiz**
> Quiz me on {topic/chapter} at level L{n}. One question at a time, mixing recall, application and "explain why" questions, and including items from earlier topics: {list}. Ask me to rate my confidence (1–5) before you reveal whether I'm right. At the end, list my errors and high-confidence mistakes, and make flashcards for them in "question ; answer" format.

**Explain one level down (Feynman check)**
> I'm going to explain {concept} as if to a {12-year-old / non-expert}. Don't help me while I explain. Afterwards: (1) list what was correct, (2) list errors and vague spots, (3) ask me 3 questions that expose the gaps, (4) rate my explanation from L1 to L5.

**Misconception hunter**
> Give me 8 true/false statements about {topic} that target the most common misconceptions at level L{n}. One at a time. After each answer, explain briefly why it's true or false.

**Worked example → fading**
> Show me one fully worked {problem type} with the reasoning for each step. Then give me a similar problem with the last two steps missing, then one with only the first step given, then a full problem for me to solve alone. Check my reasoning, not just the final answer.

**Paper reading coach (L3→L4)**
> I'm reading {paper}. Guide me through a three-pass reading. Pass 1: ask me for the claim, the contribution and the type of evidence. Pass 2: help me reconstruct the methods and the main figures, by asking me first. Pass 3: help me find assumptions, weaknesses, and what a follow-up study should do. Don't summarise the paper for me; make me do it and correct me.

**Sparring partner (L4→L5)**
> I hold this position on {debate}: {position}. Steelman the strongest opposing view, citing the kinds of evidence its proponents use (flag anything you're unsure of). Then ask me how I'd respond, and judge my reply. Finally, suggest a study, project or experiment that could settle the disagreement.

**Level exam**
> Build me an exit test for reaching L{n+1} in {topic}, based on these criteria: {exit test}. Write the rubric first, then give me the items one at a time, with no hints. Grade honestly at the end and tell me which competences I still miss.

## 7. The level exam ("boss fight")

1. Take the **exit test** criteria from the bridge card (or derive them from `levels.md` for the target level).
2. Write the **rubric** first: what counts as solid, partial or missing for each item.
3. Items: 4–8, covering *explain*, *apply*, *classify or diagnose*, *critique* (L3+), and *create or design* (L4+). For skills, include a performance item (recorded or described).
4. Administer it one item at a time, with no hints and no notes or AI on the learner's side.
5. Grade with evidence. Pass = ≥80% and no critical misconception.
6. Report: the level achieved, the strengths, the gaps → the next bridge, or targeted remediation, then a retest within 1–2 weeks.
