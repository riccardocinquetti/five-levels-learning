# Changelog

## Non rilasciato

**La roadmap passa dalla skill** (due problemi emersi nell'uso reale, dicembre 2026)
- **Regole sull'IA della risorsa principale.** Prima di scegliere come risorsa principale un corso con esercizi valutati, la roadmap legge le sue regole sull'uso dell'IA. Se vietano IA esterne sugli esercizi (CS50P, per esempio, ammette solo le IA di CS50), il tutor della skill non può aiutare sulla pratica: il corso non diventa la risorsa principale, ma resta come lezioni facoltative in parallelo o come verifica esterna senza IA. Meglio un testo (libro, documentazione ufficiale) su cui il tutor si può basare, con esercizi scritti dal tutor. In `SKILL.md`, `resources.md` §1 e §3, `bridges.md`, `learning-science.md` §7 e nel modello della roadmap.
- **Cartella di studio.** Se Claude può scrivere file, la roadmap prepara una cartella che fa di ogni sessione successiva una sessione della skill: un file di regole per il tutor (per esempio `CLAUDE.md`) che carica la skill in modalità TUTOR o EXAM e vieta di scrivere le soluzioni dell'allievo; un registro dei progressi letto a inizio sessione e aggiornato alla fine; per la programmazione, esercizi in cartelle con consegna e test scritti prima che l'allievo scriva codice. Nuovi `tutoring.md` §8 e `assets/study_rules_template.md`; il registro di `tutoring.md` §5 ora ha il ponte in corso e la tabella degli esami; il modello della roadmap ha la sezione "Come funziona una sessione".
- Nuovo caso di test `roadmap-python-study-folder-it` (14 verifiche). Iterazione 5 dei benchmark: 14/14 con la skill, 4/14 senza (`benchmarks/iteration-5/`, confronto in `benchmarks/review-iteration-5.html`).
- `build_skill.py`: controlla i rimandi a `references/`, `scripts/` e `assets/` in tutti i file Markdown del pacchetto, non solo in `SKILL.md`.

**Correzioni**
- `review_schedule.py`, `make_anki_deck.py`: su Windows, con l'output rediretto (code page cp1252), il messaggio finale andava in errore (`UnicodeEncodeError`, codice di uscita 1) per la freccia `→` o per un nome di file non latino, anche se i file erano già stati scritti. Ora i caratteri che la console non sa mostrare escono come `\uXXXX`; vale anche con `python -I`, dove `PYTHONIOENCODING` non ha effetto. `check_links.py` usa la stessa protezione, estesa a stderr.
- `review_schedule.py`: `--skip` sposta anche le sessioni passate con `--plan` al primo giorno non saltato (prima si spostavano solo i ripassi); i ripassi partono dalla nuova data e le sessioni spostate sono elencate nell'output.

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
- `make_anki_deck.py`: un file Markdown che inizia con un link non viene più scambiato per JSON; i `<br>` nelle tabelle restano ritorni a capo; l'input da tastiera o da pipe (`-`) è letto come UTF-8 anche su Windows.
- `check_links.py`: non va più in errore su Windows quando l'output è rediretto e un URL contiene caratteri non latini.
- Pacchetto: i file di testo vengono archiviati con fine riga LF e in un ordine che non dipende dal sistema operativo; `--check` confronta il contenuto dell'archivio, non i byte compressi, quindi un checkout Windows risulta allineato.

**Repository**
- `tools/build_skill.py`: validazione e build riproducibile del pacchetto; `--check` verifica che `dist/` sia aggiornato.
- `tests/`: 23 test con la sola libreria standard.
- CI su Linux e Windows, con Python 3.10 e con l'ultima versione stabile; i test simulano anche un checkout con fine riga CRLF e una console Windows non UTF-8.
- Un esempio per ogni modalità in `examples/`.
