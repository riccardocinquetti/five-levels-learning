# five-levels-learning

[![CI](https://github.com/riccardocinquetti/five-levels-learning/actions/workflows/ci.yml/badge.svg)](https://github.com/riccardocinquetti/five-levels-learning/actions/workflows/ci.yml)
[![Licenza: MIT](https://img.shields.io/badge/licenza-MIT-blue.svg)](LICENSE)

Una skill per Claude che trasforma il formato dei video WIRED *5 Levels of Difficulty* (bambino → adolescente → universitario → dottorando → esperto) in un sistema di apprendimento completo, per **qualsiasi argomento** e in **qualsiasi lingua**.

I video mostrano i gradini della scala. Questa skill costruisce **le scale tra un gradino e l'altro**: cosa cambia salendo di livello, cosa devi sapere, come impararlo (metodi, libri, articoli, video, corsi, comunità) e come dimostrare di esserci arrivato.

*English summary [below](#english).*

## Cosa fa

| Modalità | Esempio di richiesta | Cosa ottieni | Esempio reale |
|---|---|---|---|
| **Spiega** | "Spiegami la crittografia a chiave pubblica in 5 livelli" | Lo stesso concetto ai 5 livelli: esempi scelti sulla persona, analogie con i loro limiti, un'autoverifica per livello | [01](examples/01-spiega-crittografia/response.md) |
| **Colloca** | "A che livello sono sulla Rivoluzione francese?" | Il livello attuale con le prove, separando sapere e saper fare, più un'autoverifica di massimo 8 domande | [02](examples/02-colloca-rivoluzione-francese/response.md) |
| **Roadmap** | "Voglio capire l'armonia jazz, ho 5 ore a settimana" | Il passaggio al livello successivo: concetti soglia, prerequisiti, metodi con il perché, risorse verificate con modo d'uso e tempi, piano settimanale, esame finale senza IA, primo passo da fare oggi; più roadmap completa, mazzo Anki e calendario. Se Claude può scrivere file, anche una cartella di studio che fa di ogni sessione successiva una sessione della skill | [03](examples/03-roadmap-chitarra-jazz/response.md), [04 (EN)](examples/04-roadmap-interpretability-en/response.md) |
| **Tutor** | "Interrogami sul ciclo di Krebs" | Una domanda alla volta: prima provi tu, poi suggerimenti graduali, poi un biglietto d'uscita e flashcard | — |
| **Esame** | "Sono davvero L3 sulle derivate?" | Una prova con la rubrica scritta prima, una soglia dell'80% e recupero mirato sui punti mancati | — |

Il metodo segue le prove scientifiche disponibili a dicembre 2026:
- richiamo attivo e ripasso distanziato (Anki con FSRS);
- esempi svolti che sfumano e autospiegazione;
- concetti soglia e curricolo a spirale;
- pratica deliberata.

L'IA fa da **tutor, non da stampella**: prima provi da solo, ci sono verifiche senza IA, e si tiene conto degli studi 2025–2026 sull'illusione di aver imparato. Indice degli esempi, con le imprecisioni note di ciascuno: [examples/](examples/README.md).

## Installazione

**App di Claude (web, desktop):** scarica [`dist/five-levels-learning.skill`](dist/five-levels-learning.skill) e caricalo nella sezione Skill delle impostazioni.

**Claude Code:** copia la cartella della skill tra le tue skill personali.

```bash
git clone https://github.com/riccardocinquetti/five-levels-learning.git
cp -r five-levels-learning/five-levels-learning ~/.claude/skills/
```

La skill si attiva da sola quando chiedi di imparare, studiare, ripassare, essere interrogato o ricevere un piano di studio. Non serve nominare WIRED né i livelli.

## Struttura

```
five-levels-learning/          la skill (è questa cartella che va installata)
├── SKILL.md                   istruzioni principali
├── references/                approfondimenti caricati solo quando servono
│   ├── levels.md              i 5 livelli: registro, esempi, domande di verifica, collocazione
│   ├── bridges.md             i 4 passaggi tra livelli e la scheda per costruirli
│   ├── learning-science.md    metodi basati sulle prove, IA e apprendimento 2025–2026, bibliografia
│   ├── resources.md           come cercare e verificare le risorse, catalogo (con sezione italiana)
│   ├── domains.md             come cambia la scala per famiglia di discipline; CEFR, Elo, cinture…
│   ├── tutoring.md            protocollo da tutor, registro, prompt per qualsiasi IA, cartella di studio
│   └── examples.md            esempio completo per calibrare la qualità
├── assets/
│   ├── roadmap_template.md    modello della roadmap
│   └── study_rules_template.md  regole del tutor per la cartella di studio (es. CLAUDE.md)
├── scripts/                   Python 3.10+, solo libreria standard
│   ├── make_anki_deck.py      domande/risposte → mazzo Anki importabile, con tag per livello
│   ├── review_schedule.py     piano di ripasso distanziato (.md + calendario .ics), --lang, --skip
│   └── check_links.py         controlla gli URL di una roadmap
└── evals/                     i 5 casi di test (non inclusi nel pacchetto)
dist/five-levels-learning.skill  pacchetto pronto da installare
examples/                      un output reale per ogni modalità
benchmarks/                    tutte le esecuzioni di test, i voti e i risultati sull'attivazione
tools/build_skill.py           validazione e build del pacchetto
tests/                         test degli script e del pacchetto
```

## Come è stata verificata

Cinque casi realistici sono stati eseguiti con e senza la skill. Ogni risposta è stata giudicata da un valutatore indipendente, che ha controllato ogni verifica e confrontato con ricerche web almeno 5 risorse per caso. I casi:
- crittografia spiegata a un'insegnante di lettere;
- piano sulla Rivoluzione francese;
- armonia jazz alla chitarra;
- interpretabilità degli LLM (in inglese);
- Python per un ingegnere meccanico che vuole seguire CS50P con Claude come tutor (cartella di studio).

| Iterazione | Con la skill | Senza skill | Cosa è cambiato |
|---|---|---|---|
| 1 | 100% (41/41) | 78% | prima versione |
| 2 | 98% (47/48) | 73% | riassunto in testa, tetti di lunghezza, verifiche finali senza IA, personalizzazione |
| 3 | 94% (49/52) | 69% | verifica più severa: la chat non deve ripetere il file |
| 4 (conferma, jazz) | 100% (14/14) | 64% | istruzioni chiarite su cosa va in chat e cosa nel file |
| 5 (nuovo caso, Python) | 100% (14/14) | 29% | regole sull'IA della risorsa principale, cartella di studio con regole del tutor, registro ed esercizi con test |

Senza skill il modello resta forte sui contenuti e sulle fonti. La skill aggiunge la **struttura didattica**:
- autovalutazione e distinzione tra sapere e saper fare;
- concetti soglia e risorsa principale con tempi;
- esami finali controllabili e senza IA;
- regole d'uso dell'IA e primo passo da fare oggi.

**Attivazione automatica:** 26/26. Su 26 richieste, ciascuna ripetuta 3 volte, la skill scatta su tutte e 14 quelle di apprendimento e su nessuna delle 12 simili ma fuori tema.

**Accuratezza:** nessuna risorsa inventata in nessuna esecuzione con la skill. I valutatori hanno ricontrollato più di 40 posizioni di accordi e tablature, i conti RSA e una ventina di fatti storici, senza trovare errori.

Dettagli, metodo e limiti in [benchmarks/](benchmarks/README.md). Il confronto affiancato è in [`benchmarks/review-iteration-3.html`](benchmarks/review-iteration-3.html): scaricalo e aprilo nel browser.

## Limiti noti

- **Link verificati tramite ricerca web, non aperti uno per uno:** l'ambiente di test non permetteva connessioni dirette. Prima di usare una roadmap, lancia `check_links.py` sul tuo computer (vedi sotto).
- **Più lenta e più cara:** con la skill una risposta richiede circa il doppio di tempo e token, perché verifica le fonti e prepara roadmap, mazzo Anki e calendario.
- **Poche esecuzioni:** ogni caso è stato eseguito una volta per configurazione, quindi le percentuali sono indicative.
- **Ultimi ritocchi non ritestati:** gli ultimi chiarimenti alle istruzioni (calendario generato prima della tabella settimanale, chiave dell'autovalutazione solo nel file) non sono passati da un nuovo test completo.
- **Cartella di studio misurata su un solo caso:** il quinto caso, `roadmap-python-study-folder-it`, è stato eseguito una volta per configurazione (14/14 contro 4/14). Quattro delle verifiche usano il vocabolario della skill, quindi una risposta senza skill non può superarle; il confronto più utile è nelle note di [`benchmarks/iteration-5/`](benchmarks/iteration-5/benchmark.json).

## Gli script

Funzionano anche da soli, senza Claude:

```bash
# flashcard (tabella Markdown, blocchi D:/R: o Q:/A:, JSON, TSV) → file da importare in Anki
python five-levels-learning/scripts/make_anki_deck.py carte.md --deck "Jazz::L1-L2" --topic "Armonia jazz" -o mazzo.txt

# piano di ripasso distanziato (+1, +3, +7, +14, +30 giorni) in Markdown e calendario .ics
python five-levels-learning/scripts/review_schedule.py --start 2026-12-14 --titles "Note guida|ii-V-I|Blues in Fa" \
  --gap-days 2 --lang it --skip 2026-12-24,2026-12-25 --out-md piano.md --out-ics piano.ics

# controllo dei link di una roadmap (esce con 1 se ce n'è almeno uno rotto)
python five-levels-learning/scripts/check_links.py roadmap.md
```

## Sviluppo

```bash
python -m unittest discover -s tests -v   # test (solo libreria standard)
python tools/build_skill.py               # valida la skill e ricostruisce dist/five-levels-learning.skill
python tools/build_skill.py --check       # fallisce se dist/ non è allineato al sorgente
```

Dopo ogni modifica alla cartella `five-levels-learning/`, ricostruisci il pacchetto e fai il commit anche di `dist/`. La CI controlla che sia aggiornato, lancia i test su Linux e Windows ed esegue la validazione: per quella installa `pyyaml`, che in locale è facoltativo. Le versioni sono descritte nel [CHANGELOG](CHANGELOG.md).

## English

**five-levels-learning** is a Claude skill that turns WIRED's *5 Levels of Difficulty* format (child → teen → college student → grad student → expert) into a learning system for any topic, in any language. It has five modes:
- **explain** a concept at all five levels, with personalised examples and stated analogy limits;
- **place** the learner on the ladder, with knowing and doing assessed separately;
- **build the bridge** to the next level: threshold concepts, prerequisites, methods with the reason for each, verified resources with how to use them and the time they take, a weekly plan with spaced review, a checkable AI-free exit test and a first step for today; when Claude can write files, also a study folder (tutor rules, progress log, exercises with tests) that makes every later session a session of the skill;
- **tutor** one question at a time;
- **examine** whether a level is really reached.

The methods follow the evidence as of December 2026: retrieval and spacing, worked examples, threshold concepts, deliberate practice, and AI used as a tutor rather than a crutch.

**Install:** upload [`dist/five-levels-learning.skill`](dist/five-levels-learning.skill) in Claude's Skills settings, or copy [`five-levels-learning/`](five-levels-learning/) into `~/.claude/skills/` for Claude Code.

**Results:** over five test iterations, replies with the skill met 94–100% of the assertions, against 29–78% without it. Trigger accuracy was 26/26. Graders found no invented resources. See [benchmarks/](benchmarks/README.md) and one real output per mode in [examples/](examples/README.md). The skill's own instructions are in English and its output follows the learner's language.

## Licenza

[MIT](LICENSE).

*WIRED e "5 Levels" sono marchi dei rispettivi titolari. Questo progetto si ispira al formato, non è affiliato a WIRED e non ne riproduce i contenuti.*
