# Progetto finale CS50P: proposta

**Quando**: si decide nella settimana 22 (10-16 maggio 2027), si costruisce nelle settimane 23-24, si consegna nella 25 (entro il 6 giugno 2027).

**Chi aiuta**: l'idea e il confronto con i requisiti li discutiamo insieme. Il codice lo scrivi tu, e se ti blocchi chiedi al CS50 Duck (vedi `../05-cs50-e-ia.md`). Le classi e le funzioni degli esercizi ponte le hai scritte con i miei indizi: nel progetto le **riscrivi da zero**. Le idee che hai capito sono tue, il codice va riscritto.

## L'idea: "Controllo distinta"

Un programma da riga di comando che prende una distinta Excel e produce un report pronto per acquisti e produzione:

```
python project.py distinta.xlsx --gruppi 50
```

1. Valida i codici articolo e segnala le righe con errori, con il numero di riga di Excel.
2. Esplode le quantità multilivello per N gruppi.
3. Converte i prezzi in EUR con i cambi del giorno (API Frankfurter), con cambi di riserva se la rete non risponde.
4. Scrive `report_distinta.xlsx` con quattro fogli: Riepilogo, Per fornitore, Fabbisogno, Anomalie.

È lo strumento di cui hai bisogno al lavoro, in piccolo, ed esercita tutto CS50P: funzioni, condizioni, cicli, eccezioni, librerie, test, file, regex, classi, `argparse` (settimana 9).

## Tre livelli di ambizione

Scegli all'inizio della settimana 23 in base al calendario (vedi le regole "Se resti indietro" in `../03-piano.md`):

| Livello | Contenuto | Quando sceglierlo |
|---|---|---|
| **Minimo** | Validazione codici + costo per fornitore con cambi fissi + report Excel a un foglio | Se arrivi alla settimana 23 in ritardo |
| **Standard** | Tutto il punto 1-4 qui sopra | Se sei in pari |
| **Esteso** | + input anche da CSV italiano + confronto tra due revisioni della distinta (righe aggiunte, tolte, quantità cambiate) | Se sei in anticipo, oppure dopo la consegna, nella fase 2 |

## Controllo dei requisiti ufficiali

Requisiti da https://cs50.harvard.edu/python/project/ (verificati il 12/12/2026: ricontrollali prima di iniziare).

- [ ] Scritto in Python
- [ ] `project.py` nella cartella principale, con `main` e **almeno 3 altre funzioni** definite al livello più esterno (non dentro classi o altre funzioni)
- [ ] `test_project.py` nella cartella principale, con test pytest per **almeno 3** di quelle funzioni, ognuno chiamato `test_` + nome della funzione
- [ ] `requirements.txt` con le librerie installate con pip, una per riga (qui: `openpyxl`, `requests`, più `pytest` se lo usi)
- [ ] `README.md`: titolo, URL del video, descrizione su più paragrafi di cosa fa ogni file e delle scelte di progetto (indicativamente 500 parole)
- [ ] Video di **massimo 3 minuti** su YouTube, anche "non in elenco" ma non privato. All'inizio: titolo, nome, username GitHub ed edX, città e paese, data
- [ ] Impegno chiaramente maggiore di un problem set
- [ ] Consegna con il comando `submit50` indicato nella pagina, più il modulo per il video
- [ ] **Solo dati inventati**: niente codici, prezzi o fornitori dell'azienda, né nel codice né nel video

## Un principio per i test (il resto del design è tuo)

La pagina del progetto dice che progettazione e realizzazione spettano interamente a te, nei limiti dei requisiti: per questo qui non trovi la scomposizione in funzioni. Un solo principio generale, già visto in P4 e P5: le funzioni più facili da testare sono quelle "pure", che ricevono dati e restituiscono un risultato senza toccare rete o file. Tieni la rete e i file ai bordi del programma.

## Pianificazione (circa 18 ore + consegna)

| Settimana | Obiettivo |
|---|---|
| 22 | Proposta scritta qui sotto, livello scelto, file di prova inventato |
| 23 | Lettura dell'Excel, validazione, esplosione delle quantità; i primi 3 test passano |
| 24 | Cambi da API con riserva, report Excel, `argparse`, gestione errori, gli altri test |
| 25 | README, video, consegna. Poi il certificato |

## La tua proposta (da compilare nella settimana 22)

- Titolo:
- Livello scelto (minimo / standard / esteso):
- Cosa fa, in 3 righe:
- Le funzioni che testerò:
- Cosa lascio fuori di proposito:
