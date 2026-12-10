# Bridge L1 → L2 starter deck: mechanistic interpretability (25 cards)

Import `bridge1-anki.txt` into Anki (File → Import). Turn on FSRS in the deck options. Add 3–5 cards of your own per session, made from your own mistakes.

| Front | Back | Level | Tags |
|---|---|---|---|
| What does an LLM actually compute at each step of generation? | A probability distribution over its whole vocabulary for the **next token**, given all previous tokens. Text comes from sampling one token, appending it and repeating. | L1 | basics |
| Mechanistic interpretability, in one line | Reverse-engineering the algorithms a trained network has learned, in terms of its internal parts (features, circuits), and testing those claims with causal interventions. | L1 | interp |
| Behavioural evals vs mechanistic interpretability | Evals test what the model does on inputs (from outside). Interpretability examines how it does it (from inside), and can reveal things behaviour alone hides. | L1 | interp |
| What is a token, and why does it matter for letter-counting tasks? | A chunk of text (often a word piece) mapped to an integer ID. The model never sees individual letters directly, so counting letters is surprisingly hard for it. | L2 | basics |
| What is an embedding? | The learned vector looked up for each token ID. It is the starting value of the residual stream at that position. | L2 | basics |
| What is the residual stream? | The running vector at each position. Every attention and MLP layer **reads** from it and **adds** its output back: a shared workspace, not a pipeline of replacements. | L2 | architecture |
| What does an attention head do (its role in the mechanism)? | It **moves information between positions**: it compares the current query with earlier keys (dot products → softmax) and mixes the corresponding values into the current position. | L2 | architecture |
| Query, key, value in one sentence each | Query: "what am I looking for?" Key: "what do I contain?" Value: "what I pass along if you attend to me". | L2 | architecture |
| Why is there a causal mask in a GPT-style model? | So each position can only attend to earlier positions. Next-token training would otherwise be trivial, and generation works left to right. | L2 | architecture |
| What does an MLP block do (its role in the mechanism)? | It processes **each position separately** (no mixing across positions). Evidence suggests MLPs play a large role in storing and recalling factual associations. | L2 | architecture |
| From final residual vector to next word: the steps | Unembedding matrix → one **logit** per vocabulary token → softmax → probabilities → sample. | L2 | architecture |
| What does temperature change, and what does it not? | It rescales the logits before softmax: low = more deterministic, high = more random. It does **not** change the weights. | L2 | basics |
| Pretraining vs post-training | Pretraining is next-token prediction on huge text corpora (knowledge, language, skills). Post-training is supervised fine-tuning plus reinforcement learning from human or AI feedback (assistant behaviour, format, persona, refusals). | L2 | training |
| Weights vs context window | Weights are fixed after training and hold what was learned. The context is the current prompt; the model can adapt to examples in it (in-context learning) without changing any weights. | L2 | basics |
| Feature (interp sense) | A property of the input the network represents internally (e.g. "text is in French", "Golden Gate Bridge"), usually as a **direction** in activation space. | L2 | interp |
| Circuit | A set of components (heads, neurons, features) and their connections that together implement a specific behaviour, e.g. induction heads that continue repeated sequences. | L2 | interp |
| Polysemantic neuron | A neuron that fires for several unrelated concepts, which is why reading the network neuron by neuron misleads. | L2 | interp |
| Superposition (intuition) | The network represents **more features than it has dimensions** by using nearly-orthogonal directions. This works when features are sparse (rarely active together), and it's a main cause of polysemantic neurons. | L2 | interp |
| Sparse autoencoder (SAE), one line | A tool trained to rewrite a model's activations as a sparse combination of many more "feature" directions, aiming to undo superposition into more interpretable units. | L2 | interp |
| Steering | Adding (or removing) a feature's direction in the activations to change behaviour. Example: Anthropic's "Golden Gate Claude" demo (May 2024). | L2 | interp |
| Attribution graph | For one specific prompt, a diagram of which internal features influenced which on the way to the output, built on a transcoder-based replacement model (Anthropic, 2025). It is partial and heavily pruned. | L2 | interp |
| Misconception: "An LLM looks answers up in a database." | False. There's no database: knowledge is distributed in the weights and reconstructed by computation. That is also why it can be fluent and wrong. | L2 | misconceptions |
| Misconception: "If I ask the model how it got its answer, it tells me its actual mechanism." | False. Self-explanations are generated text and can differ from the internal computation. Anthropic's 2025 mental-arithmetic case: the model described carry-the-one while internally using parallel approximate and exact pathways. | L2 | misconceptions |
| Misconception: "One neuron = one concept." | Mostly false in LLMs, because of superposition. Features are better described as directions, often spread across many neurons. | L2 | misconceptions |
| Why is "it just predicts the next word" true but incomplete? | It's true as the training objective and the output. It's incomplete because predicting well requires rich internal representations and multi-step computation, e.g. planning a rhyme word before writing the line (Anthropic, 2025). | L2 | misconceptions |
