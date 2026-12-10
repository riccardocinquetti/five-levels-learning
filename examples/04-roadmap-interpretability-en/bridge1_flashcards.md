# Bridge 1 flashcards: LLM internals and mechanistic interpretability (L1 → L2)

Import `bridge1_anki.txt` into Anki (File → Import). Turn on the FSRS scheduler. Add a card for every correction you make to your own drawings and explanations.

| Front | Back | Level | Tags |
|---|---|---|---|
| What does an LLM output at each generation step? | A probability distribution over its whole vocabulary for the next token; one token is sampled, appended to the input, and the loop repeats. | L1 | basics |
| Mechanistic interpretability, in one line | Reverse-engineering the internal computation (features and circuits) that produces a behaviour, and testing that account by intervening on the internals. | L1 | basics |
| Non-example: is asking the model "why did you answer X?" mechanistic interpretability? | No. The self-explanation is just more output and can differ from the computation that produced X (Anthropic 2025: Claude described the school carry method for addition while using different internal paths). | L2 | non-example |
| Non-example: is a benchmark score mechanistic interpretability? | No. Benchmarks and evals measure behaviour; interpretability asks which internal mechanism produces it. | L2 | non-example |
| Token | A chunk of text (often a word piece) mapped to an integer ID; the model's unit of input and output. | L2 | tokens |
| Why do LLMs struggle to count the letters in "strawberry"? | They see token IDs, not letters; the spelling inside a token is not directly visible and must be inferred from learned associations. | L2 | tokens |
| Embedding: its role in the mechanism | Looks up a learned vector for each token ID; that vector is the starting state of the residual stream at that position. | L2 | forward-pass |
| Residual stream: its role | The running vector at each position; every attention and MLP block reads from it and adds its output back into it. | L2 | forward-pass |
| Attention block: its role | Moves information between positions: each position's query is compared with the keys of earlier positions, and it pulls in a weighted mix of their values. | L2 | attention |
| Query, key, value: one line each | Query: what this position is looking for. Key: what each position offers to be found by. Value: the information actually copied if attended to. | L2 | attention |
| Causal mask: what and why | Blocks attention to later positions, so the model can be trained to predict the next token at every position at once without seeing the answer. | L2 | attention |
| MLP block: its role | Processes information within each position separately (no mixing across positions); holds most of the parameters and is thought to store many factual associations. | L2 | forward-pass |
| Unembedding and softmax | The unembedding maps the final residual vector to one score (logit) per vocabulary token; softmax turns the logits into probabilities. | L2 | forward-pass |
| What does temperature change, and what not? | It rescales the logits before sampling (low = sharper, high = flatter). It does not change the weights or the internal computation. | L2 | sampling |
| Pretraining vs post-training | Pretraining: next-token prediction on huge text corpora gives a base model. Post-training (fine-tuning, RL from feedback) turns it into an assistant. | L2 | training |
| Feature (interpretability sense) | A property of the input that the model represents internally (e.g. "this text is French"), usually modelled as a direction in activation space. | L2 | features |
| Polysemantic neuron | A neuron that responds to several unrelated things, which makes reading single neurons misleading. | L2 | features |
| Superposition | Representing more features than there are dimensions by using almost-orthogonal directions, at the cost of some interference; the leading explanation for polysemanticity. | L2 | features |
| Circuit | A subgraph of components or features, and the connections between them, that implements a specific behaviour. | L2 | circuits |
| The three claims of "Zoom In" (Olah et al. 2020) | Features are the fundamental units; features connect into circuits; similar features and circuits recur across models (universality). | L2 | circuits |
| Induction head: behaviour | At a token A, it attends to the token that followed an earlier A and copies it: "... A B ... A" → predicts B. | L2 | induction |
| Induction circuit: the two parts | A previous-token head writes "the token before me was A" into each position; the induction head uses that to find where A occurred before and copies the next token. | L2 | induction |
| Why induction heads matter | They form fairly abruptly during training, at the same time as a jump in in-context learning ability (Olsson et al. 2022). | L2 | induction |
| Sparse autoencoder (SAE), intuition | A separate network trained to rewrite a model's activations as a sparse combination of many learned directions, to pull features out of superposition. | L2 | methods |
| Steering | Adding or subtracting a feature direction in the residual stream during a forward pass to change behaviour (e.g. more or less refusal). | L2 | methods |
| Attribution graph (Anthropic 2025) | A prompt-specific map of which interpretable features influenced which, from input to output, built on a replacement model; partial, and needs validation. | L2 | methods |
| Planning example from Anthropic (2025) | When writing a rhyming line, Claude 3.5 Haiku represented the rhyme word ("rabbit") before writing the line; suppressing it changed the ending (e.g. to "habit"). | L2 | findings |
| Softmax of attention scores [2, 1, 0] | ≈ [0.67, 0.24, 0.09] (e^2 ≈ 7.39, e^1 ≈ 2.72, e^0 = 1; sum ≈ 11.11). | L2 | maths |
| Decodable vs used | A probe that can read a property from activations shows the information is there, not that the model uses it; interventions (ablation, patching, steering) test use. | L3 | methods |
| Ablation | Removing or replacing a component's output (zero, mean or resample) to see how behaviour changes. | L3 | methods |
| Activation patching | Run a clean and a corrupted prompt; copy an activation from one run into the other to locate where the behaviour-relevant information is carried. | L3 | methods |
| Logit lens | Apply the unembedding to the residual stream at an intermediate layer to see what the model would predict at that point. | L3 | methods |
