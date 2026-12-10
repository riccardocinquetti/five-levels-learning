# Notes: explain-public-key-crypto-it (with skill)

## Mode and how the skill was applied
- Mode: **EXPLAIN**. Read `SKILL.md`, `references/levels.md` (required for EXPLAIN) and `references/examples.md` (calibration). I did not open the `evals/` folder.
- Single-turn simulation, so no placement questions. I assumed L1–L2 in one line in "In breve". Each level's "Mettiti alla prova" doubles as a self-check ("l'ultimo livello a cui rispondi senza esitare"), with answers at the end so it can be checked.
- Personalisation for an adult literature teacher (per levels.md, "Adults at L1–L2"): no childish props. L1 uses Suetonius/Caesar and padlocks left in the staff room. L2 uses *Hamlet* V.2 (the seal) and school-life cases (registro elettronico, signed circulars). L4 uses Manzoni, *Promessi sposi* cap. XXVII (letterati as man-in-the-middle). L5 uses Impagliazzo's five worlds framed as a Calvino-like imaginary geography. One line at the top says the levels measure knowledge of the topic, not age.
- Structure follows the skill: In breve → five levels (hook, explanation, examples and non-examples, analogy with its limit from L2, check question, ⤴ next level) → thread → one misconception per step → solutions → offer (placement, bridge, quiz, classroom version).
- Length: about 2,060 words that contain letters (2,214 by `wc -w`, which counts math tokens). That is about 3% over the 2,000-word EXPLAIN budget; Italian runs longer than English. I made two trimming passes and cut items such as Chen 2024, the ROBOT detail and the HQC line.
- No extra file. The skill puts long material in files for ROADMAP; EXPLAIN is complete in chat. The Anki deck and classroom activity are offered, not produced.

## Tools used
- `Read` / `Bash`: the skill files and outputs directory; word counts.
- `Bash` (python3): checked the toy RSA arithmetic. p=3, q=11 → n=33, φ=20, e=3, d=7; 4³ mod 33 = 31; 31⁷ mod 33 = 4, and the shortcut (−2)⁷ = −128 ≡ 4 also holds. Decryption is correct for every m in [0, 33). Exercise: p=5, q=11, e=3 → n=55, φ=40, d=27, c=8, and it decrypts back to 2.
- `WebSearch` (14 queries) and `WebFetch` (2 attempts, both blocked by network policy: it.wikisource.org, blog.cloudflare.com).

## What I verified, and how
| Claim | Status |
|---|---|
| Suetonius, *Divus Iulius* 56: "quartam elementorum litteram, id est D pro A" | Verified (search, Latin text on a study site) |
| Manzoni, *Promessi sposi* cap. XXVII, letterato "parte intende, parte frantende" | Verified via search (several copies of the 1840 text and dictionary citations). Wikisource fetch blocked. Only that phrase is quoted; the rest is paraphrased. |
| Simon Singh, *Codici & segreti*, Rizzoli/BUR 2001, ISBN 9788817125390 | Verified (ibs.it, lafeltrinelli, libraccio, Rizzoli author page) |
| CAD defines firma digitale via a correlated public/private key pair | Verified that both the old and the current wording mention the key pair. Paraphrased, not quoted, because the wording changed after eIDAS. |
| NIST FIPS 203/204/205 final (Aug 2024); FN-DSA (FIPS 206) not final | FIPS 203–205 verified. FIPS 206 status comes only from secondary sources (draft submitted Aug 2025, final expected late 2026–2027), so the reply hedges it ("per quanto ho potuto verificare"). |
| EU PQC roadmap June 2025: start by end 2026, high-risk by end 2030, all by 2035 | Verified (digital-strategy.ec.europa.eu) |
| Cloudflare: more than a third of human traffic on hybrid ML-KEM, March 2025 | Verified via search snippet of a Cloudflare post. A later "~70%" figure exists but its date was unconfirmed (fetch blocked), so I used the dated figure. |
| Gidney & Ekerå 2019 (~20M qubits); Gidney May 2025 (<1M qubits, <1 week, arXiv 2505.15917) | Verified |
| 2026 quantum estimates below 100k physical qubits (Iceberg Feb 2026, Oratomic Mar 2026, Alice & Bob Oct 2026 ~22.6k) | Found in secondary press. The reply calls them theoretical proposals. |
| RSA-260 (862 bits) factored 3 Sep 2026 (Eric Lu, Cognition); RSA-896 factored 19 Sep 2026 (Stephen Weis, with Claude), GPU + AI agents, no new math | Several secondary sources; the RSA-896 factors are published and checkable. The reply says "circa 900 bit" and does not name the people. One source also reports RSA-270 (Nov 2026); I did not use it. |
| Chat Control (EU CSAR) still in trilogue late 2026; press reports encrypted content provisionally excluded | Mixed and conflicting sources. The reply hedges it explicitly and says no final text was found. |

From memory, not searched (canonical, high confidence): Diffie–Hellman 1976; RSA 1977; GCHQ (Ellis, Cocks, Williamson) declassified in 1997; *Hamlet* V.2 signet episode; Goldwasser–Micali 1982; Bleichenbacher 1998; Kocher 1996; the 2012 shared-prime RSA key studies (Lenstra et al.; Heninger et al.); TLS 1.3 (RFC 8446, 2018); DigiNotar 2011; PGP 1991; Shor 1994; Impagliazzo's five worlds (1995); SIKE broken by Castryck–Decru (2022); Rainbow broken by Beullens (2022).

## Open uncertainties
- FIPS 206 and the HQC draft status as of December 2026. I could not reach csrc.nist.gov directly.
- The current global share of post-quantum TLS traffic. The 2025 figure is used; the real 2026 share is probably higher.
- The final state of Chat Control (sources conflict on whether trilogues concluded).
- Small simplifications I chose not to flag in the text: "per il teorema di Eulero" strictly needs gcd(m, n) = 1 (the result holds for all m by the CRT); "molte chiavi RSA" in 2012 means a small percentage (~0.2–0.5%) of keys.
- The Calvino comparison for Impagliazzo's worlds is a stylistic bridge, not a claim of influence.
