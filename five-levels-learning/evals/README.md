# Eval cases

Test cases for the skill, in the *skill-creator* eval format. This folder is **not** included in the packaged `.skill` file.

Each case folder holds:
- `prompt.md`: the user's message, after a short settings block (tags, max turns, timeout, allowed tools);
- `case.yaml`: the case name and the expected outcome in prose;
- `graders/NN-*.md`: one assertion per file, graded by an LLM judge against the reply and the files it hands over.

| Case | Mode | Language | What it stresses |
|---|---|---|---|
| `explain-public-key-crypto-it` | EXPLAIN | Italian | examples personalised to a literature teacher, an adult tone, correct maths at L3, dated L5 |
| `place-french-revolution-it` | PLACE + plan | Italian | placement without follow-up questions, history-specific threshold concepts, primary sources, Italian resources |
| `roadmap-jazz-guitar-skill` | ROADMAP | Italian | a motor skill with separate knowing and doing levels, hidden prerequisites (notation), a measurable exit test |
| `roadmap-llm-interpretability-en` | ROADMAP | English | a fast-moving field (dated 2024–2026 sources), a one-year time budget, replication projects |
| `roadmap-python-study-folder-it` | ROADMAP + study folder | Italian | a requested course whose rules ban outside AI (CS50P) kept out of the spine; a study folder with the tutor's rules file, a progress log and a first exercise with tests written before the learner codes. First run in iteration 5 |

Results of every run are in [`../../benchmarks/`](../../benchmarks/). To run the cases again, use the *skill-creator* workflow: run each prompt with and without the skill, grade it with `agents/grader.md`, then `scripts.aggregate_benchmark`.
