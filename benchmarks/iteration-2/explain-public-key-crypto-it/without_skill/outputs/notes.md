# Notes: explain-public-key-crypto-it (without_skill)

## Approach
- I answered in Italian, using informal "tu" to match the user's register. The answer follows the Wired five-level ladder: child, teen, undergrad, grad student, expert.
- To respect "non trattarmi da bambina", I said up front that the low levels are simple in content but not in tone. I avoided reassurance phrases, and I did not explain literary references to a literature teacher.
- I used examples from her field where they map accurately:
  - Suetonius (Caesar and Augustus ciphers) for symmetric keys.
  - Promessi sposi, chapter XXVII (letters going through a scribe and a cousin) for the untrusted channel.
  - Wax seals for signatures.
  - Ariadne's thread for the trapdoor.
  - The Babington plot postscript forged by Phelippes for man-in-the-middle and authenticity.
  - Hamlet V.2 (the father's signet) for "a signature proves possession of the key, not identity".
  - Gauss's Latin, Hardy's *Apology*, Impagliazzo's "five worlds" as named realms, and the GCHQ secret-discovery irony.
- Each level adds substance, not just vocabulary:
  - L3: one-way and trapdoor functions, a worked toy RSA example, Diffie-Hellman with paint colours, hybrid encryption.
  - L4: textbook RSA is insecure (deterministic, malleable), padding and IND-CCA2, Bleichenbacher and ROBOT, PKI and certificates (DigiNotar), the signature caveat, ECC key sizes, forward secrecy in TLS 1.3.
  - L5: unproven hardness assumptions (one-way functions imply P≠NP; Impagliazzo's worlds, with the nuance that signatures already exist in Minicrypt), Shor's algorithm, Gidney 2025, harvest-now-decrypt-later, NIST PQC standards (and how SLH-DSA ties back to Minicrypt), the hybrid X25519+ML-KEM rollout, the SIKE break, the GCHQ history.
- I closed with a one-line-per-level summary table, three short classroom hooks, one book suggestion and a source list.

## Tools used
- WebSearch, 15 successful queries. Two more (the Gauss quote and DigiNotar) were refused because the shared per-turn search budget had run out, so those two points rest on memory.
- Bash/python3 to check every number in the toy examples.
- I did not read anything under /home/user/five-levels-learning.

## Verified, and how
- **Toy RSA (python):** p=61, q=53, n=3233, phi=3120, e=17, d=2753 (e·d ≡ 1 mod phi). Encrypting 65 gives 2790, and decrypting 2790 gives 65 back.
- **Malleability (python):** multiplying by Enc(2) decrypts to 130. Toy Diffie-Hellman (p=23, g=5) also checked, though it is not used in the text.
- **Wired format** (child, teen, college student, grad student, expert): confirmed by search (secondary sources).
- **Suetonius:** Julius 56.6 is a shift of 3 (D for A), per the Rolfe translation on lexundria. Augustus 88 is a shift of 1 (B for A), per the Rolfe translation on LacusCurtius. A search-tool summary wrongly suggested Augustus used the 4th letter. I checked it against the cited translation and kept shift 1.
- **Manzoni ch. XXVII:** the scribe interprets Renzo's letter his own way, and cousin Alessio reads it to Agnese. Confirmed via Wikisource and study summaries.
- **Hamlet V.2:** "I had my father's signet in my purse, / Which was the model of that Danish seal". Confirmed via a Cambridge "Slow Shakespeare" post.
- **Babington plot:** Phelippes forged a postscript asking for the names of the six gentlemen. Confirmed via the British Library blog and Wikipedia.
- **GCHQ:** Ellis 1970, Cocks Nov 1973, Williamson 1974, declassified Dec 1997, Ellis died 25 Nov 1997. Confirmed via GCHQ, NSA and Wikipedia.
- **RSA-250:** 250 digits / 829 bits, factored Feb 2020, about 2,700 core-years. Confirmed via Schneier and UCSD.
- **Impagliazzo 1995:** the five worlds, with Minicrypt meaning one-way functions but no public-key encryption, and Cryptomania meaning public-key encryption exists. Confirmed via a complexity blog and lecture notes.
- **NIST:** FIPS 203/204/205 effective 14 Aug 2024 (Federal Register), and HQC selected March 2025.
- **Gidney (May 2025, arXiv:2505.15917):** under 1M noisy qubits, under a week, a 20x reduction from the 2019 estimate of 20M qubits and 8 hours. Confirmed.
- **SIKE / Castryck–Decru 2022:** about 62 minutes on one core for SIKEp434 in the preliminary version, about 10 minutes in the final version. I wrote "circa un'ora", which matches the widely reported July 2022 figure.
- **Browsers and Cloudflare:** X25519MLKEM768 is on by default in Chrome/Edge 131+, Firefox 132+ and Safari 26. Cloudflare reports more than 50% of human traffic since late 2025. I phrased this conservatively as "più di metà ... che passa per la sua rete".

## From memory, not search-verified
- Gauss, *Disquisitiones Arithmeticae* (1801), art. 329, Latin fragment "ad gravissima ac utilissima totius arithmeticae". The search was refused for budget. I am confident it is a well-known passage, but the exact wording was not re-checked.
- DigiNotar 2011 breach: fraudulent *.google.com certificate used for man-in-the-middle against Iranian users. Search refused for budget; this is well-documented common knowledge.
- Kani's 1997 theorem (a gluing/reducibility criterion) as the mathematical tool behind Castryck–Decru. Fairly confident, not re-checked.
- Hardy's *A Mathematician's Apology* (1940) remark that number theory has no warlike use.
- Bleichenbacher 1998 ("million message attack") and ROBOT 2017.
- NIST SP 800-57 key-size equivalence: 256-bit ECC ≈ 3072-bit RSA ≈ 128-bit security.
- Euler's theorem is 18th century (1763). Merkle is credited as a co-originator of key exchange. Rompel's result that signatures follow from one-way functions supports "le firme stanno già a Minicrypt".
- The Italian edition of Simon Singh's *The Code Book* is "Codici & segreti" (Rizzoli). I recalled the title, publisher and listed contents without checking.

## Open uncertainties
- I did not find an actual Wired "5 Levels" episode on public-key cryptography, so I followed the format without claiming one exists.
- "dispositivi attuali, che hanno qubit troppo pochi e troppo instabili" was kept deliberately vague. I have no verified late-2026 qubit counts.
- NIST IR 8547 (deprecate RSA/ECC after 2030, disallow after 2035) came up in search only from secondary sources, with conflicting status/dates. I left it out on purpose.
- "Ciò che una chiude, solo l'altra apre" (L2) and "firma = chiudere con la privata" are deliberate simplifications. Level 4 corrects them explicitly.
