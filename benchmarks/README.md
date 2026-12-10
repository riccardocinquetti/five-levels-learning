# Benchmark

I risultati completi dei test con cui la skill è stata sviluppata, seguendo il metodo di valutazione di *skill-creator*. Ogni caso è stato eseguito con la skill (`with_skill`) e senza (`without_skill`) da agenti separati. Ogni risposta è stata poi giudicata da un valutatore indipendente.

## Struttura

```
iteration-N/
├── benchmark.json / benchmark.md        riepilogo: pass rate, tempi, token, note di analisi
└── <caso>/
    ├── eval_metadata.json               richiesta dell'utente e verifiche (assertion) di quell'iterazione
    ├── with_skill/ | without_skill/
    │   ├── outputs/                     risposta (response.md), file consegnati, note di lavoro (notes.md)
    │   ├── grading.json                 verdetto per ogni verifica con le prove, fatti controllati, feedback
    │   └── timing.json                  token e durata dell'esecuzione
trigger-eval/                            test di attivazione automatica della skill
review-iteration-3.html                  confronto affiancato (scaricalo e aprilo nel browser)
```

## Le iterazioni

| Iterazione | Con la skill | Senza skill | Verifiche aggiunte | Correzioni alla skill dopo i risultati |
|---|---|---|---|---|
| 1 | 41/41 (100%) | 32/41 (78%) | — | risposte troppo lunghe (2.800–5.500 parole), la chat copiava il file |
| 2 | 47/48 (98%) | 35/48 (73%) | riassunto e lunghezza; personalizzazione | riassunto di 80 parole al massimo; rimandi di una riga al file |
| 3 | 49/52 (94%) | 36/52 (69%) | riassunto di 90 parole al massimo e rimandi al file invece di ripeterlo | cosa va in chat e cosa nel file per ogni sezione |
| 4 | 14/14 (100%) | 9/14 (64%) | conferma solo sul caso jazz | ultimi chiarimenti, non ritestati |

**Come leggere le baseline.** Il modello e le richieste non cambiano, quindi le baseline delle iterazioni 2–4 sono **le stesse risposte dell'iterazione 1**, copiate. Per le verifiche già esistenti valgono i voti dell'iterazione 1; quelle aggiunte dopo sono state giudicate a parte. Ogni nota lo indica nel campo `evidence`.

**Limiti.** Ogni caso è stato eseguito una volta per configurazione, quindi le percentuali sono indicative e non statistiche.

## Test di attivazione (`trigger-eval/`)

Misura se Claude carica la skill quando dovrebbe e solo allora, con richieste realistiche ripetute 3 volte ciascuna:
- `eval_set.json` → `results-seq.json`, `log-seq.txt`: prima descrizione, **18/20**. Mancate "interrogami sul ciclo di Krebs" e "piano per il B2 di tedesco".
- `eval_set_v2.json` → `results-v2.json`, `log-v2.txt`: descrizione attuale, **26/26**, con 6 richieste nuove non usate per ritoccarla.

Un primo tentativo eseguito in parallelo aveva dato 0/60 per un artefatto del banco di prova: ogni processo vedeva le copie della skill degli altri. È stato scartato e rifatto in sequenza.

## Rigenerare la pagina di confronto

Serve la skill *skill-creator*:

```bash
python <skill-creator>/eval-viewer/generate_review.py benchmarks/iteration-3 \
  --skill-name five-levels-learning --benchmark benchmarks/iteration-3/benchmark.json \
  --previous-workspace benchmarks/iteration-2 --static review.html
```
