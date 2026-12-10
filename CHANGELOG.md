# Changelog

## 1.0.0 (2026-12-10)

Prima versione pubblica.

**La skill**
- Cinque modalità: spiega, colloca, roadmap, tutor, esame. Tutte usano la scala a 5 livelli dei video WIRED, intesa come competenza sull'argomento e non come età.
- Schede per costruire i passaggi tra livelli: cosa cambia, concetti soglia, prerequisiti, metodi con il perché, risorse verificate con modo d'uso e tempi, pratica, piano settimanale, esame finale controllabile e senza IA, trappole.
- Riferimenti:
  - i livelli;
  - i passaggi;
  - le prove scientifiche sull'apprendimento, compresi gli studi 2025–2026 su IA e apprendimento;
  - catalogo di risorse con sezione italiana;
  - famiglie di discipline;
  - tutoraggio con prompt da copiare;
  - un esempio completo.
- Risposte a strati: un riassunto di massimo 80 parole con il compito per oggi, il nucleo in chat, il resto in un file.
- Script:
  - `make_anki_deck.py`: mazzi Anki con tag per livello;
  - `review_schedule.py`: ripassi distanziati in `.md` e `.ics`, con `--lang` e `--skip` per le festività;
  - `check_links.py`: controllo dei link.

**Sviluppo: quattro iterazioni di test** (dettagli in [benchmarks/](benchmarks/README.md))
- Iterazione 1: la struttura didattica funziona (100% contro 78% senza skill), ma le risposte sono troppo lunghe e la chat copia il file.
- Iterazione 2: riassunto in testa, tetti di lunghezza, esami finali verificabili e senza IA, personalizzazione obbligatoria, autovalutazione quando non si possono fare domande, priorità nelle ricerche, mappa di lettura per modalità.
- Iterazione 3: tetto di 80 parole per il riassunto, rimandi di una riga al file, etichette "verificato" solo sulle voci davvero cercate.
- Iterazione 4: chiarito cosa del passaggio va in chat (solo "questa settimana" ed esame in 2–3 righe).
- Descrizione riscritta dopo il test di attivazione: da 18/20 a 26/26.

**Correzioni agli script fatte durante la revisione della repo**
- `review_schedule.py`: su Windows il calendario raddoppiava i ritorni a capo (`\r\r\n`) e diventava non valido; ora scrive i byte direttamente.
- `review_schedule.py`, `make_anki_deck.py`, `check_links.py`: accettano file con BOM UTF-8.
- `check_links.py`: non tronca più gli URL con parentesi o apostrofi (per esempio quelli di Wikipedia).
- `make_anki_deck.py`: un file Markdown che inizia con un link non viene più scambiato per JSON; i `<br>` nelle tabelle restano ritorni a capo.

**Repository**
- `tools/build_skill.py`: validazione e build riproducibile del pacchetto; `--check` verifica che `dist/` sia aggiornato.
- `tests/`: 20 test con la sola libreria standard.
- CI su Linux e Windows, Python 3.9 e 3.13.
- Un esempio per ogni modalità in `examples/`.
