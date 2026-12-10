# Notes: explain-public-key-crypto-it (with_skill)

## Mode and skill files used
- Mode: **EXPLAIN** (request: "spiegami ... nei 5 livelli dei video di Wired"). There was no placement request, so no PLACE/ROADMAP sections. The close offers placement, a bridge or a quiz, as the skill asks.
- Read: `SKILL.md`, then `references/levels.md` (required for EXPLAIN, including "Adults at L1–L2") and `references/examples.md` (to calibrate). I skipped the other references because the mode table doesn't call for them.
- I didn't read the eval folder for this task.

## How the reply follows the skill
- Opens with an "In breve" block (73 words; the limit is about 80) that includes a task for today (15 min: answer the 5 checks closed-book).
- Gives the core idea in one sentence. Each of the five levels has a hook, an explanation, examples, a check question, and a "⤴ what the next level adds" line. From L2 on, analogies come with their limits: the wax seal at L2 and Galileo's anagram for hash at L3. L2 has a non-example: a scanned signature pasted into a PDF.
- Simplifications are flagged: the L1 padlock is "vero, ma parziale" (in practice, public key is used for key agreement and authentication, then symmetric encryption). At L3, "firmare = cifrare con la privata" is flagged as an RSA coincidence.
- Ends with the thread, one misconception per step, one resource, the offer, an explain-one-level-down task fitted to a teacher, and an answer key. The answer key is there because this is single-turn and she can't ask for feedback.
- Length: about 1,990 alphabetic words in total, including the answer key and the sources line. The budget is 1,200–2,000. L2 and L3 run above the per-level guide and L4/L5 were kept compact, as the skill asks when the total is tight.
- Tone and profile: Italian, informal "tu" because she wrote "Spiegami". L1 uses adult examples, with no toys and no talking down, and the reply says outright that "L1 è l'intuizione, non una favola". Her profile shapes the choices: the registro elettronico padlock, Suetonius on Caesar's cipher, the Caesar cipher reused as modular arithmetic at L3, medieval seals and forgeries, a "verbale" signed with a smart card, Galileo's Latin anagram to Kepler, Lorenzo Valla and digital diplomatics (InterPARES) as the L5 cross-field link, and a "spiegalo a una classe" task.

## Verification log (WebSearch, 11 searches)
| Claim | How verified | Result |
|---|---|---|
| Suetonius, *Divus Iulius* 56: Caesar's cipher, "D pro A" | search, Latin text on Studentville + Thayer listing | verified |
| Galileo's 1610 anagram "smaismrmilmepoetaleumibunenugttauiras" = *Altissimum planetam tergeminum observavi*; Kepler's misreading about Mars' moons, one character off | search (MathPages, Mental Floss, others) | verified |
| GCHQ: Ellis ~1970, Cocks 1973 (RSA equivalent), Williamson 1974; made public Dec 1997 | search (Wikipedia, Schneier 1998, NSA Hall of Honor) | verified |
| Gidney (Google), May 2025, arXiv 2505.15917: RSA-2048 in under a week with under 1M noisy qubits (20M in 2019) | search (arXiv, Google blog) | verified |
| 2026 estimates down to tens of thousands of qubits, under unproven assumptions (Alice & Bob Oct 2026 ≈22,593 cat qubits; Oratomic Mar 2026); current hardware hundreds to low thousands of qubits | search (The Quantum Insider, Physics World; secondary) | verified from secondary sources, hedged in the text |
| EU PQC roadmap (June 2025): start by end of 2026, high-risk by 2030, full by 2035 | search (EC digital-strategy page) | verified |
| NIST IR 8547: deprecation after 2030, disallowance after 2035; final reportedly Oct 27, 2026 | search (secondary: CSA, Encryption Consulting, postquantum.com) | verified from secondary sources; text only says "prime scadenze 2030, abbandono entro 2035" |
| FIPS 203/204/205 (ML-KEM, ML-DSA, SLH-DSA), August 2024 | known with certainty; FN-DSA/FIPS 206 search showed it's still a draft, so it's not mentioned | memory + partial search |
| Chat Control: Council mandate Nov 26, 2025 on voluntary detection; detection in private messages still open in trilogues as of Oct 2026 | search (eucrim, EFF, Council docs, Reclaim the Net) | verified as of Oct 2026; outcome of the Dec 8 2026 talks unknown, so the text says "in autunno 2026 ... restava aperto" |
| Simon Singh, *Codici & segreti. La storia affascinante dei messaggi cifrati dall'antico Egitto a Internet*, BUR Rizzoli (2001 ed., ISBN 8817125393) | 3 searches; confirmed via Open Library listing | verified (title, publisher); the Italian chapter numbering is not verified, so the text says "il capitolo sulla chiave pubblica" without a number |

Computation check: I ran toy RSA in Python (p=3, q=11, e=3, d=7): 4→31→4, 5→26→5, 2→8→2; signature on h=4 → 16, and 16³ mod 33 = 4. Also 61×53 = 3233, and a 2048-bit n has 617 decimal digits.

## Cited from memory (canonical, not searched)
RSA 1977; Shor 1994; Bleichenbacher 1998; ROBOT 2017; Kocher 1996 timing attacks; SIKE broken by Castryck–Decru in 2022 (about 1 hour on a single core, while it was a round-4 NIST candidate); Lorenzo Valla and the Donation of Constantine (1440); InterPARES / Luciana Duranti (since 1999); eIDAS qualified signatures; the WhatsApp "codice di sicurezza"; Chrome enabling hybrid X25519+Kyber/ML-KEM by default in 2024.

## Open uncertainties
- "Chrome lo fa di default dal 2024": from memory (Chrome 124, April 2024, X25519Kyber768, later X25519MLKEM768). I'm confident but didn't search it.
- The NIST IR 8547 final text (Oct 2026) is only confirmed through secondary sources. I didn't read the NIST PDF.
- The 2026 quantum resource estimates are vendor or preprint claims with differing assumptions. The reply labels them "con ipotesi ancora da dimostrare".
- Chat Control status after the Dec 8 2026 political talks is unknown, and the reply is hedged to autumn 2026.
- The Kepler "one letter off" detail rests on one source (MathPages-style accounts). The sources disagree on Kepler's exact Latin, so the reply doesn't quote it.
- No extra file was produced. The skill suggests files for long roadmaps, decks or schedules. An EXPLAIN reply within budget doesn't need one, and the answer key fits inline.
