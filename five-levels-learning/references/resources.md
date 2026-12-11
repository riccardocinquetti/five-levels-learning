# Finding, verifying and presenting resources

Recommending resources is where AI help most often fails learners: invented books, dead links, a pile of 30 items nobody will open. This file is the protocol, plus a catalogue of reliable cross-domain platforms, with their status checked in December 2026.

Contents
1. The protocol: search → verify → select → present
2. Quality signals and red flags
3. The resource mix per bridge
4. Query templates (EN + IT)
5. Catalogue of reliable platforms (verified)
6. Italian-language resources
7. Paywalls and legal access
8. If you have no web access

---

## 1. Protocol

1. **Search** for the *specific* topic and bridge, using the query templates (§4) and the bridge's resource types (`bridges.md`). Search in English *and* in the learner's language.
2. **Verify** every candidate before recommending it:
   - It exists: open or search the page and confirm the title and author or creator.
   - Metadata: year or edition, publisher or platform, length, language, price (free / freemium / paid).
   - Level: check the table of contents, syllabus or first minutes against the bridge's knowledge checklist.
   - Status: the course is still available, the channel is still active, the edition is current (fast fields).
   - Reputation: author credentials, reviews from expert communities, adoption in syllabi (Open Syllabus).
   - AI rules, for any course or platform with graded work: read its academic-honesty policy, terms or FAQ on AI use. Some ban outside AI on their exercises. CS50's courses, for example, allow only CS50's own AI tools, such as the CS50 Duck, on their problem sets (https://cs50.harvard.edu/python/honesty/, checked December 2026). A plan made with this skill is carried out in TUTOR sessions, so such a course **cannot be the spine**. Say so in the plan, with the reason, and use the course for optional parallel lectures, or as an independent AI-free check done under its own rules.
3. **Select** a small, complementary set (§3). Prefer the one excellent resource over three good ones.
4. **Present** each item in this format:
   > **Title** — Author/Creator (year) · type · language · cost · link
   > *Why this one:* … *How to use it:* chapters, episodes or modules, in what order, with what activity. *Time:* ~N hours. *Alternative:* …
5. **Before handing over a long plan**, run `scripts/check_links.py` on it if you can execute code with network access. Replace or flag dead links.

## 2. Quality signals and red flags

**Signals:** the author actually works in the field (a researcher, teacher or practitioner with a track record); used in university syllabi or recommended by expert communities; explanations that state limits and uncertainty; exercises *with* solutions or feedback; a recent edition in fast-moving fields; citations to primary sources.

**Red flags:** "master X in 7 days"; no named author; content farms and AI-generated listicles ("Top 10 books on X" pages with affiliate links and no discussion of content); undated material in fast fields; pages that sell certificates with no real assessment; channels that only entertain and never test you.

## 3. The resource mix per bridge

| Job | B1 (L1→L2) | B2 (L2→L3) | B3 (L3→L4) | B4 (L4→L5) |
|---|---|---|---|---|
| **Spine** | one excellent explainer series or intro book | one standard textbook *or* one complete university course | a graduate textbook or handbook + 2–3 review articles | your own project + the frontier literature |
| **Explain** | explainer videos, simulations, encyclopedias | lecture videos, open lecture notes | seminar talks, summer-school lectures | conference talks, researcher blogs and podcasts |
| **Practise** | quizzes, demos, drawing | problem sets with solutions | reproduce a result, write a mini-review | produce and submit work |
| **Feedback** | AI tutor, a friend | study group, forum, office hours, AI tutor grounded in the spine | reading group, mentor, community review | peer review, juries, collaborators |
| **Reference** | Wikipedia, Treccani, Britannica | the standard reference text | specialist encyclopedias, handbooks | journals, proceedings |

Aim for 3–6 items per bridge in total. More is clutter.

**Prefer a text spine when the plan runs through the tutor.** A book, an open textbook or the official documentation can be quoted, uploaded and grounded on chapter by chapter, and the practice is made of exercises the tutor writes, so no course rule stands in the way. A course is a good spine only when its rules let the tutor help with its practice (§1); otherwise it becomes a supporting *explain* item or an external check.

## 4. Query templates

Replace `{t}` with the topic, and combine with a site filter when useful (`site:ocw.mit.edu`, `site:openstax.org`, `site:arxiv.org`, `site:youtube.com`).

| Need | English | Italiano |
|---|---|---|
| Intuitive explanation | `{t} explained simply`, `{t} for beginners`, `{t} animation` | `{t} spiegato semplice`, `{t} per principianti` |
| Misconceptions | `{t} common misconceptions` | `{t} errori comuni`, `{t} falsi miti` |
| Simulation | `{t} interactive simulation` | `{t} simulazione interattiva` |
| Textbook | `{t} undergraduate textbook`, `best textbook for {t} reddit` | `{t} manuale universitario`, `{t} libro di testo` |
| Course | `{t} course syllabus`, `{t} lecture notes pdf`, `site:ocw.mit.edu {t}` | `{t} corso universitario`, `{t} dispense`, `{t} videolezioni` |
| Practice | `{t} problem set solutions`, `{t} exercises with solutions` | `{t} esercizi svolti`, `{t} temi d'esame` |
| Literature | `{t} review`, `{t} survey`, `{t} annual review`, `{t} handbook` | — (use English) |
| Frontier | `{t} open problems`, `{t} workshop 2026`, `{t} roadmap` | — |
| Community | `{t} subreddit`, `{t} discord`, `{t} forum`, `{t} reading group` | `{t} gruppo di studio`, `{t} forum italiano` |
| Skills | `{t} drills`, `{t} beginner routine`, `{t} masterclass` | `{t} esercizi`, `{t} lezione` |

## 5. Catalogue of reliable platforms

Status checked in December 2026. These are *starting points* for finding topic-specific resources. Always recommend a specific course, book or video, not just a platform.

### Explainers and intuition (mostly L1–L2, some L3)
| Platform | URL | Levels | Notes |
|---|---|---|---|
| Khan Academy | https://www.khanacademy.org | L1–L3 | Free; math, science, economics, humanities; exercises with feedback; Italian interface available |
| Crash Course | https://thecrashcourse.com | L2 | Free video courses across sciences and humanities |
| TED-Ed | https://ed.ted.com | L1–L2 | Short animated lessons |
| PhET Interactive Simulations | https://phet.colorado.edu | L1–L3 | Free science and math simulations, many languages including Italian |
| 3Blue1Brown | https://www.3blue1brown.com | L2–L4 | Visual math; series on linear algebra, calculus, neural networks |
| Kurzgesagt | https://www.youtube.com/@kurzgesagt | L1–L2 | Animated science; Italian-language channel exists |
| Veritasium | https://www.youtube.com/@veritasium | L2–L3 | Science explanations that confront misconceptions |
| Wikipedia | https://en.wikipedia.org | L1–L3 | A good map and starting point; follow its references; check the talk page on contested topics |
| Britannica | https://www.britannica.com | L1–L3 | Edited encyclopedia |

### Courses and open textbooks (L2–L3, some L4)
| Platform | URL | Levels | Notes |
|---|---|---|---|
| MIT OpenCourseWare | https://ocw.mit.edu | L3–L4 | Free MIT courses: syllabi, lecture notes, problem sets, exams, many videos |
| Open Yale Courses | https://oyc.yale.edu | L3 | Free full lecture courses (humanities, sciences) |
| OpenStax | https://openstax.org | L2–L3 | Free peer-reviewed textbooks (Rice University) |
| LibreTexts | https://libretexts.org | L2–L3 | Open textbook library across STEM and humanities |
| Open Textbook Library | https://open.umn.edu/opentextbooks | L2–L3 | Catalogue of reviewed open textbooks |
| Coursera | https://www.coursera.org | L2–L4 | University courses; auditing is often free; paid certificates |
| edX | https://www.edx.org | L2–L4 | University courses; free audit for many |
| Stanford Online | https://online.stanford.edu | L3–L4 | Free and paid Stanford courses |
| Open Syllabus (Explorer) | https://www.opensyllabus.org | L3–L4 | Shows which texts are most assigned in millions of university syllabi: the best way to find the canonical textbook of a field |
| Feynman Lectures on Physics (online) | https://www.feynmanlectures.caltech.edu | L3–L4 | Free official online edition |
| Very Short Introductions (OUP) | https://academic.oup.com/very-short-introductions | L2–L3 | 700+ compact introductions by experts, across all fields; cheap paperbacks and ebooks; the online collection is through library or institutional subscription |

### Research literature (L3–L5)
| Tool | URL | Notes |
|---|---|---|
| Google Scholar | https://scholar.google.com | Broad search; "Cited by" enables forward chaining |
| Semantic Scholar | https://www.semanticscholar.org | Free AI-assisted discovery, TLDRs, citation graphs |
| OpenAlex | https://openalex.org | Open catalogue of scholarly works; free API |
| arXiv | https://arxiv.org | Preprints: physics, math, CS, quantitative biology, statistics, EE, economics |
| bioRxiv / medRxiv | https://www.biorxiv.org · https://www.medrxiv.org | Biology and health preprints (not peer-reviewed: say so) |
| SSRN | https://www.ssrn.com | Social science, law and economics preprints |
| Annual Reviews | https://www.annualreviews.org | Authoritative review articles across ~50 disciplines |
| Cochrane Library | https://www.cochranelibrary.com | Systematic reviews in health care |
| Stanford Encyclopedia of Philosophy | https://plato.stanford.edu | Expert-written, peer-reviewed, free |
| Connected Papers | https://www.connectedpapers.com | Visual graph of related papers |
| ResearchRabbit | https://www.researchrabbit.ai | Citation-based discovery and alerts; relaunched in 2025 in partnership with Litmaps; freemium |
| Elicit | https://elicit.com | AI literature search and data extraction; verify its outputs |
| Consensus | https://consensus.app | AI search over research claims; verify its outputs |
| Hugging Face Papers | https://huggingface.co/papers | Trending AI/ML papers (Papers with Code was shut down in July 2025 and now redirects here) |
| Unpaywall | https://unpaywall.org | Finds legal open-access copies of papers |
| OATD | https://oatd.org | Open-access theses and dissertations |

### Practice, feedback and community
| Platform | URL | Notes |
|---|---|---|
| Anki | https://apps.ankiweb.net | Spaced repetition; use the FSRS scheduler; free on desktop, web and Android |
| Art of Problem Solving | https://artofproblemsolving.com | Math problem solving, community, books (strong L2–L4 math) |
| Project Euler | https://projecteuler.net | Math and programming problems |
| Exercism | https://exercism.org | Programming practice with mentoring, many languages |
| Lichess | https://lichess.org | Free chess: puzzles, studies, analysis (a model for skill practice) |
| Stack Exchange | https://stackexchange.com | Q&A communities per field (math, physics, history, music…) |
| Meetup | https://www.meetup.com | Local study groups and practitioner communities |

### AI study tools (check availability; plans change)
| Tool | URL | Use for |
|---|---|---|
| Gemini Notebook (formerly NotebookLM, renamed July 2026) | https://notebooklm.google.com (old links redirect to the new address) | Quizzes, flashcards and audio/video overviews grounded in *your* sources; also inside the Gemini app |
| Claude | https://claude.ai | Learning style or Socratic tutoring; projects with uploaded course material |
| ChatGPT | https://chatgpt.com | Study mode (where available) |
| Gemini | https://gemini.google.com | Guided Learning |

### Domain starter hubs (examples; verify topic-specific items)
- **Mathematics**: 3Blue1Brown; Khan Academy; MIT OCW 18.xx; Art of Problem Solving; Paul's Online Math Notes (https://tutorial.math.lamar.edu); Math Stack Exchange.
- **Computer science**: CS50 (https://cs50.harvard.edu); MIT OCW 6.xx; The Missing Semester (https://missing.csail.mit.edu); Exercism; official language and framework documentation.
- **Physics, chemistry, biology**: PhET; OpenStax; Feynman Lectures; MIT OCW; HHMI BioInteractive (https://www.biointeractive.org).
- **Economics**: CORE Econ, *The Economy 2.0* (https://www.core-econ.org; ebooks at https://books.core-econ.org), free under Creative Commons, with separate Microeconomics and Macroeconomics volumes; Marginal Revolution University (https://mru.org).
- **Philosophy**: SEP; Internet Encyclopedia of Philosophy (https://iep.utm.edu).
- **History and humanities**: Crash Course; Open Yale Courses; BBC *In Our Time* podcast (https://www.bbc.co.uk/programmes/b006qykl); primary-source collections such as Europeana (https://www.europeana.eu) and the Internet Archive (https://archive.org).
- **Music**: musictheory.net (https://www.musictheory.net); Open Music Theory (https://viva.pressbooks.pub/openmusictheory); IMSLP scores (https://imslp.org).
- **Languages**: CEFR descriptors (Council of Europe); graded readers; language exchanges (Tandem, HelloTalk); Anki.
- **Data science and ML**: fast.ai (https://www.fast.ai); Kaggle Learn (https://www.kaggle.com/learn); scikit-learn documentation.

## 6. Italian-language resources

At L1–L3, prefer these when the quality fits:
| Resource | URL | Notes |
|---|---|---|
| Treccani | https://www.treccani.it | Encyclopedia and vocabulary; authoritative |
| RaiPlay, the "Scuola e Learning" section | https://www.raiplay.it | Educational video from the RAI public broadcaster. In 2026 the Rai Scuola TV channel's content moved into this RaiPlay section (thousands of videos by subject) |
| Federica Web Learning (Università di Napoli Federico II) | https://www.federica.eu | Free MOOCs in Italian (and English) |
| EduOpen | https://learn.eduopen.org | Free MOOCs from a network of Italian universities |
| Khan Academy in italiano | https://it.khanacademy.org | Italian interface and translated content |
| Zanichelli | https://www.zanichelli.it | Major Italian publisher of school and university textbooks (paid); many have online exercises |
| Wikipedia in italiano | https://it.wikipedia.org | Starting point; compare with the English page for depth |

From L4 up, most literature is in English. Say so, and suggest strategies: read with a bilingual glossary, use AI translation for first passes, keep English terms in flashcards.

## 7. Paywalls and legal access

Legal routes to suggest: open-access versions (Unpaywall, arXiv or other preprints, the author's homepage), university or public library access (including digital lending), interlibrary loan, emailing the author (most are happy to share), older editions of textbooks (often fine for L2–L3), and the free audit tracks of courses. Do not recommend shadow libraries or pirated copies.

## 8. If you have no web access

- Recommend only canonical resources you are **certain** exist: famous textbooks (author + title), major platforms from §5, widely known channels.
- For topic-specific items you can't verify, give **search instructions** instead: "Search MIT OCW for '{t}' and pick the course whose syllabus covers A, B, C".
- Label the section: "Resources to verify: I couldn't check availability or editions."
- Never write a specific URL, ISBN, edition number or paper title from memory unless you are highly confident it is real.
