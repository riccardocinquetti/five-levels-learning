# Tutoring protocol (TUTOR and EXAM modes)

Contents
1. Session structure
2. The hint ladder
3. Feedback and misconceptions
4. Exit ticket, flashcards, spacing
5. The progress log
6. Copy-paste prompts for any AI tutor
7. The level exam ("boss fight")
8. The study folder: every session a skill session

---

## 1. Session structure (25–50 minutes)

In a study folder (§8), first read the progress log (§5) and the reviews due today, then open in 2–3 lines: the unit in progress, today's reviews, today's goal. Ask how much time there is.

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

The log is the memory between sessions: a new session knows only what the log says.

- **Where.** With file tools, in a file in the study folder (§8), named in the learner's language. Without them, in the conversation; at the end of the session give it to the learner to paste at the start of the next chat.
- **Read it at the start** of every session: the warm-up comes from "Shaky" and the reviews due, the goal from "Next session".
- **Update it at the end**: one row per session, then "Mastered", "Shaky" and "Next session". The first row is the placement result.
- **Change the level** ("Current") only after a passed exam, and record the exam in its table.

```
# Learning log: {topic}
**Target:** L{t} by {date} · **Current:** Knowing L{k} / Doing L{d} ({evidence and date: placement test, exam})
**Bridge in progress:** L{n} → L{n+1} · **Exam:** {date}

## Sessions
| Date | Unit and chunk | Exit ticket | Errors / misconceptions | Next review |
|---|---|---|---|---|

**Mastered:** …
**Shaky (review soon):** …
**Next session:** …

## Exams
| Date | Exam | Score | Result | Notes |
|---|---|---|---|---|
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

In a study folder, prepare the whole exam **before** it starts, in `exams/bridge{n}/` (rubric, items, tests), and keep the rubric hidden until you have graded. Record the result in the log's "Exams" table (§5). On a pass, propose recalibrating the next bridge in the plan.

## 8. The study folder: every session a skill session

A roadmap only works if the sessions after it follow the protocol above. A plan that hands the practice to an outside course, or leaves each session to start from nothing, quietly drops the skill. So when you can write files and the learner will come back, ROADMAP sets up a folder where every later session is a TUTOR or EXAM session of this skill, and a fresh session picks up where the last one stopped.

**When.** File tools are available and the plan runs longer than a couple of sessions. Put the folder where the learner keeps the plan; ask if that isn't clear. Without file tools, give the rules as a block to paste into a project's instructions or at the start of each chat, and keep the log in the chat (§5).

**What goes in it** (names in the learner's language):

| Item | What it holds | Who writes it |
|---|---|---|
| Rules file | the tutor's rules, filled in from `assets/study_rules_template.md`. `CLAUDE.md` in Claude Code, which reads it at the start of every session; in other tools, the place they read on their own (a Project's instructions, `AGENTS.md`, custom instructions) | the skill at setup; the learner may edit it |
| Roadmap | the plan, with a short "How a session runs" section | the skill |
| Progress log | the §5 template, first row = the placement result | the skill, at the end of every session |
| `exercises/` | one folder per exercise (below) | the skill writes tasks and tests; the learner writes the solutions |
| `exams/` | one folder per bridge exam, prepared in advance (§7) | the skill |
| `cards/` | each session's flashcards as JSON, plus the Anki file from `scripts/make_anki_deck.py` | the skill |
| Calendar | sessions and reviews from `scripts/review_schedule.py` | the skill |

**The rules file** is short (about a page) and concrete. It tells every new session in the folder to: load this skill in TUTOR mode (EXAM only when asked) and read this file; read the log, the bridge in progress and the reviews due; run the session (§1–4) grounded in the spine's chapter for the unit; never do the learner's work; and close with the exit ticket, cards, log update and next dates. Fill in every placeholder of the template rather than writing vaguer rules of your own.

**Exercises for programming topics.** For each exercise, *before* the learner writes any code, create `exercises/U{nn}_{unit}/ex{nn}_{name}/` with:
- a **task file**: what to do, one example of input and output, the command that runs the tests;
- a **test file** that imports from the solution file the learner will write (`test_solution.py` with pytest for Python; the language's usual test runner otherwise). Test behaviour, not one implementation: 3–6 tests, at least one edge case.

Check the tests against a reference solution of your own that you never save in the folder, so a wrong test never fails a right answer. The learner writes the solution in their editor and runs the tests themselves; teach them to read the output. An exercise is done when the tests pass **and** the learner can explain their code. For other domains, use the domain's checkable practice instead: a problem file with an answer key you open only after the attempt, a source with questions, a recording checklist for a motor skill.

**What the tutor never does in the folder.**
- Write, complete, fix or reformat the learner's solution files or other work, or run edit tools on them. Point to the failing line and say why.
- Show example code on the exercise itself. After two genuine attempts: a worked example on a *similar* problem (§2), then a new exercise to do alone. If the learner explicitly asks for the solution, give it with the reasoning, then a similar exercise.
- Help on graded work of a course whose rules ban outside AI (`resources.md` §1). Send the learner to the course's own tools.
- Change the level in the log without a passed exam.

**Starting a session.** The roadmap tells the learner how: open a new session in the folder (a fresh session each time is cheaper and starts clean; the log carries the memory) and say "let's start the session" in their language. The rules file does the rest. Add one prompt from §6 for quick practice outside the folder, such as a quiz on the phone.

**Setup checklist.** Rules file filled in · roadmap with "How a session runs" · log with the placement result as its first row · for programming, the first exercise with its tests, and installing the test runner as a step of the first session · calendar and first deck, if made · the roadmap's "first step today" is the first session in the folder.
