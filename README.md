# five-levels-learning

Una skill per Claude che trasforma il formato dei video WIRED *5 Levels of Difficulty* (bambino → adolescente → universitario → dottorando → esperto) in un sistema di apprendimento completo, per **qualsiasi argomento** e in **qualsiasi lingua**.

I video mostrano i gradini della scala. Questa skill costruisce **le scale tra un gradino e l'altro**: cosa cambia salendo di livello, cosa devi sapere, come impararlo (metodi, libri, articoli, video, corsi, comunità) e come dimostrare di esserci arrivato.

## Cosa fa

| Modalità | Esempio di richiesta | Cosa ottieni |
|---|---|---|
| **Spiega** | "Spiegami la crittografia a chiave pubblica in 5 livelli" | Lo stesso concetto ai 5 livelli: esempi scelti sulla persona, analogie con i loro limiti, un'autoverifica per livello |
| **Colloca** | "A che livello sono sulla Rivoluzione francese?" | Il livello attuale con le prove, separando sapere e saper fare, più un'autoverifica di massimo 8 domande |
| **Roadmap** | "Voglio capire l'armonia jazz, ho 5 ore a settimana" | Il passaggio al livello successivo: concetti soglia, prerequisiti, metodi con il perché, risorse verificate (come usarle e quanto tempo richiedono), piano settimanale, esame finale senza IA, primo passo da fare oggi |
| **Tutor** | "Interrogami sul ciclo di Krebs" | Una domanda alla volta: prima provi tu, poi suggerimenti graduali, poi un biglietto d'uscita e flashcard |
| **Esame** | "Sono davvero L3 sulle derivate?" | Una prova con la rubrica scritta prima, una soglia dell'80% e recupero mirato sui punti mancati |

Il metodo segue le prove scientifiche disponibili a dicembre 2026:
- richiamo attivo e ripasso distanziato (Anki con FSRS);
- esempi svolti che sfumano e autospiegazione;
- concetti soglia e curricolo a spirale;
- pratica deliberata.

L'IA fa da **tutor, non da stampella**: prima provi da solo, ci sono verifiche senza IA, e si tiene conto degli studi 2025–2026 sull'illusione di aver imparato.

## Installazione

Scarica [`dist/five-levels-learning.skill`](dist/five-levels-learning.skill) e caricalo tra le Skill nelle impostazioni di Claude. In Claude Code puoi anche copiare la cartella [`five-levels-learning/`](five-levels-learning/) in `~/.claude/skills/`.

La skill si attiva da sola quando chiedi di imparare, studiare, ripassare, essere interrogato o ricevere un piano di studio. Non serve nominare WIRED né i livelli.

## Struttura

```
five-levels-learning/          la skill
├── SKILL.md                   istruzioni principali
├── references/                approfondimenti caricati solo quando servono
│   ├── levels.md              i 5 livelli: registro, esempi, domande di verifica, collocazione
│   ├── bridges.md             i 4 passaggi tra livelli e la scheda per costruirli
│   ├── learning-science.md    metodi basati sulle prove, IA e apprendimento 2025–2026, bibliografia
│   ├── resources.md           come cercare e verificare le risorse, catalogo (con sezione italiana)
│   ├── domains.md             come cambia la scala per famiglia di discipline; CEFR, Elo, cinture…
│   ├── tutoring.md            protocollo da tutor, prompt da copiare per qualsiasi IA
│   └── examples.md            esempio completo per calibrare la qualità
├── assets/roadmap_template.md modello della roadmap
├── scripts/                   Python 3, solo libreria standard
│   ├── make_anki_deck.py      domande/risposte → mazzo Anki importabile, con tag per livello
│   ├── review_schedule.py     piano di ripasso distanziato (.md + calendario .ics), --lang, --skip
│   └── check_links.py         controlla gli URL di una roadmap
└── evals/                     i 4 casi di test con le verifiche
dist/five-levels-learning.skill  pacchetto pronto da installare
benchmarks/                    tutte le esecuzioni di test, i voti e i risultati sull'attivazione
examples/chitarra-jazz/        un output reale: risposta, roadmap, mazzo Anki, calendario
```

## Come è stata verificata

Quattro casi realistici sono stati eseguiti con e senza la skill. Ogni risposta è stata giudicata da un valutatore indipendente, che ha controllato ogni verifica e confrontato con ricerche web almeno 5 risorse per caso. I casi:
- crittografia spiegata a un'insegnante di lettere;
- piano sulla Rivoluzione francese;
- armonia jazz alla chitarra;
- interpretabilità degli LLM (in inglese).

| Iterazione | Con la skill | Senza skill | Cosa è cambiato |
|---|---|---|---|
| 1 | 100% (41/41) | 78% | prima versione |
| 2 | 98% (47/48) | 73% | riassunto in testa, tetti di lunghezza, verifiche finali senza IA, personalizzazione |
| 3 | 94% (49/52) | 69% | verifica più severa: la chat non deve ripetere il file |
| 4 (conferma, jazz) | 100% (14/14) | 64% | istruzioni chiarite su cosa va in chat e cosa nel file |

Senza skill il modello resta forte sui contenuti e sulle fonti. La skill aggiunge la **struttura didattica**:
- autovalutazione e distinzione tra sapere e saper fare;
- concetti soglia e risorsa principale con tempi;
- esami finali controllabili e senza IA;
- regole d'uso dell'IA e primo passo da fare oggi.

**Attivazione automatica:** 26/26. Su 26 richieste, ciascuna ripetuta 3 volte, la skill scatta su tutte e 14 quelle di apprendimento e su nessuna delle 12 simili ma fuori tema. Dati in [`benchmarks/trigger-eval/`](benchmarks/trigger-eval/).

**Accuratezza:** nessuna risorsa inventata in nessuna esecuzione con la skill. I valutatori hanno ricontrollato più di 40 posizioni di accordi e tablature, i conti RSA e una ventina di fatti storici, senza trovare errori.

Il confronto affiancato si apre in [`benchmarks/review-iteration-3.html`](benchmarks/review-iteration-3.html): scaricalo e aprilo nel browser.

## Limiti noti

- **Link verificati tramite ricerca web, non aperti uno per uno:** l'ambiente di test non permetteva connessioni dirette. Prima di usare una roadmap, lancia `python scripts/check_links.py roadmap.md` sul tuo computer.
- **Più lenta e più cara:** con la skill una risposta richiede circa il doppio di tempo e token, perché verifica le fonti e prepara roadmap, mazzo Anki e calendario.
- **Poche esecuzioni:** ogni caso è stato eseguito una volta per configurazione, quindi le percentuali sono indicative.
- **Ultimi ritocchi non ritestati:** gli ultimi chiarimenti alle istruzioni (calendario generato prima della tabella settimanale, chiave dell'autovalutazione solo nel file) non sono passati da un nuovo test completo.

## Uso degli script

```bash
python five-levels-learning/scripts/make_anki_deck.py carte.md --deck "Jazz::L1-L2" --topic "Armonia jazz" -o mazzo.txt
python five-levels-learning/scripts/review_schedule.py --start 2026-12-14 --titles "Note guida|ii-V-I|Blues in Fa" --gap-days 2 --lang it --skip 2026-12-24,2026-12-25 --out-md piano.md --out-ics piano.ics
python five-levels-learning/scripts/check_links.py roadmap.md
```

## Licenza

[MIT](LICENSE).

*WIRED e "5 Levels" sono marchi dei rispettivi titolari. Questo progetto si ispira al formato, non è affiliato a WIRED e non ne riproduce i contenuti.*
