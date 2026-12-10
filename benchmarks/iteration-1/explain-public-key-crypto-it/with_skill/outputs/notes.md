# Notes: explain-public-key-crypto-it (with_skill)

## How the skill was followed
- Read `SKILL.md`, then `references/levels.md` (required before any multi-level explanation), `references/examples.md` (to calibrate), `references/domains.md` (engineering/formal family, edge cases), `references/learning-science.md` (examples/analogies, concreteness fading) and `references/resources.md` (Italian section, no-web rules). I did not open the eval grader file.
- Mode: **EXPLAIN**. I gave no separate placement step. I stated the assumption in one line instead: the user is a beginner on this topic and can skip ahead. Per levels.md §3 "Adults at L1–L2", the register is adult at every level; only the resolution changes.
- Core idea in one sentence at the top. Each level has: an opening question (hook), the explanation, personalised examples, a self-check ("Mettiti alla prova") and "⤴ what the next level adds". From L2 on there is an analogy with its stated limit (Symposium *sýmbolon*) and a non-example (Penelope's bed = shared-secret authentication; Caesar cipher; the school portal password).
- Personalisation for a liceo literature teacher: Suetonius DJ 56 (Caesar cipher), Plato *Symposium* 191d, *Odyssey* XXIII, Plautus *Amphitruo* (man-in-the-middle), Poe's *Gold-Bug* (frequency analysis), the SATOR square (palindrome survives textbook RSA), Dante's birth year as the plaintext, Mary Stuart's letters (harvest-now-decrypt-later), Lorenzo Valla (long-term authenticity), plus school life: .p7m files from the school office, the electronic register, AgID certifiers.
- Closing per the skill: the common thread, one misconception per step, the solution to the L3 exercise, two concrete "do now" tasks (explain one level down; inspect a real certificate), one labelled reading suggestion, and offers to place her, build the next bridge, quiz her, or turn this into a class lesson.
- Simplifications are flagged in the text: the padlock is a number in reality (L1); RSA vs other trapdoors (L2); "signing = encrypting with the private key" is a textbook-RSA-only myth (L3 and misconceptions).
- The response is longer than the skill's rough length guide (about 2,800 words in total; L2–L5 each 450–600 words, against a guide of 120–400). I trimmed once from about 3,400. I kept the rest because each block carries a required move (hook, mechanism, analogy plus limit, non-example, check, next).

## Tools used
- Read and Bash: read the skill files; compute and verify every toy RSA number with Python.
- WebSearch: 15 searches before the session's shared search budget ran out. WebFetch was blocked by network policy (arxiv.org and radar.cloudflare.com did not resolve), so verification relies on search-result snippets.
- `scripts/check_links.py` was not run, because the sandbox has no direct HTTP access. All URLs in the response came from search results, but none was opened directly.

## Verified by computation (Python)
- p=61, q=53 → n=3233, φ=3120, e=17, d=2753 (17·2753 = 46801 = 15·3120 + 1).
- 1265^17 mod 3233 = 1818 and 1818^2753 mod 3233 = 1265.
- Letter-by-letter (A=1…): SATOR → 615, 1, 3023, 3031, 2100; ROTAS → reversed; TENET → 3023, 3086, 2549, 3086, 3023 (palindrome preserved; A → 1).
- Exercise: p=5, q=11, e=3 → n=55, φ=40, d=27, 4^3 mod 55 = 9, 9^27 mod 55 = 4.
- 2048-bit n has 617 decimal digits.

## Verified by web search (snippets, December 2026)
- Suetonius DJ 56: the D-for-A cipher (Studentville Latin text; Rolfe translation on Lexundria).
- Mary Stuart's ciphered letters 1578–1584: misfiled at the BnF, decrypted by Lasry, Biermann and Tomokiyo, *Cryptologia* 2023, DOI 10.1080/01611194.2022.2160677 (NPR, Smithsonian and others). Outlets give 57 or about 50 letters, so the response says "una cinquantina".
- Plautus *Poenulus* tessera hospitalis: checked but not used in the end.
- NIST: HQC selected in March 2025. FIPS 206 (FN-DSA) was still a draft in the snippets, so I did not mention its status.
- Gidney (May 2025, arXiv 2505.15917): RSA-2048 with fewer than 1M noisy qubits in under a week, against 20M qubits and 8 h in 2019. Google noted machines with relevant error rates have about 100–1000 qubits.
- Google Quantum AI and others (about 30–31 March 2026, ePrint 2026/625, arXiv 2603.28846): ECDLP-256 with about 1200–1450 logical qubits, fewer than 500k physical qubits, runtime in minutes.
- EU Coordinated Implementation Roadmap (June 2025): start by end of 2026, critical infrastructure by 2030, everything by 2035.
- Cloudflare: 73% of human traffic post-quantum as of 1 Dec 2026, in the post "Post-quantum cryptography is still safe" (blog.cloudflare.com/pq-is-still-safe). This comes from secondary reports and snippets; I could not read the post itself.
- Anthropic lattice papers (30 Nov 2026): four papers, the lead one "Galactic quasi-polynomial quantum algorithms for integral and module lattices", with a Lean 4 formalisation and described as AI-assisted. The speedup holds only as the ring degree grows, while ML-KEM and ML-DSA fix the degree at 256, so the attack is impractical ("galactic") at standard parameters. Cloudflare and CIRG say the deployed standards remain safe but long-term confidence in structured lattices is lower. I added a conflict-of-interest note in the response (I am an Anthropic model) and flagged that the papers are not yet peer-reviewed.

## From memory, not re-verified this session (high confidence unless noted)
- Historical and technical facts: RSA 1977; Diffie–Hellman 1976; Shor 1994; Kocher 1996; Bleichenbacher 1998; ROBOT 2017; Heninger et al. and Lenstra et al. 2012 (shared RSA factors); FIPS 203/204/205 in August 2024; SIKE broken by Castryck–Decru in 2022; Rainbow broken by Beullens in 2022 ("Breaking Rainbow takes a weekend on a laptop"); Ajtai 1996 and Regev 2005; Yilei Chen's April 2024 LWE claim, with a bug found within about 10 days; Mosca's inequality; ML-DSA-44 signatures of 2420 bytes against 64 for Ed25519; BSI and ANSSI favouring hybrids against NSA CNSA 2.0 accepting pure ML-KEM; GCHQ (Ellis, Cocks, Williamson) before 1976; RSA-250 (829 bits, 2020) as the factoring record, labelled in the text as "the record I know of".
- Medium confidence:
  - NIST IR 8547 timeline (2024 draft: deprecate weaker parameters from 2030, disallow from 2035). It is phrased as "proposto nel 2024" because its final status is unverified.
  - "Chat Control" proposal from 2022. The current status of the negotiation is explicitly marked as unverified in the response.
  - Simon Singh, *Codici & segreti* (Rizzoli). The edition is marked as unverified in the response.
- Literary references (Symposium 191d *sýmbolon*, Odyssey XXIII bed test, Amphitruo, Poe's *Gold-Bug*, SATOR square, Valla 1440) are standard and were not searched.

## Open uncertainties
- The Anthropic lattice result is only about 9 days old, and expert assessment may change. The response says so.
- The exact Cloudflare percentage comes from secondary sources (they reported 71–73% in Oct–Dec 2026).
- Links were not checked with `check_links.py`, because there was no network access from the shell.
- The response is long for a chat turn. A shorter variant could drop the PKI point in L3 and the values bullet in L5.
