# Python per l'automazione (Excel, CSV, API web): piano in 5 livelli
*Per te, ingegnere meccanico · creato il 12/12/2026 · risorse controllate il 12/12/2026 (ogni voce ha la sua etichetta)*

> **In breve**
> Sei circa a **Lettura L2 (fragile) / Scrittura L1**: capisci a grandi linee il codice che ti scrive un'AI, ma non lo produci da solo. Obiettivo: **L3**, script tuoi che leggono Excel e CSV, chiamano API e producono report.
> Prossimo ponte: **"Dal leggere allo scrivere"**, circa 45 h ≈ 8 settimane (esame sabato 6/2/2027). Testo guida: ***Automate the Boring Stuff with Python*, 3ª ed.**
> **Oggi (≤25 min):** autoverifica, installazione di Python e pytest, sessione S0 in questa cartella (§6).

## 0. Profilo
- **Livello attuale:** Lettura ~L2 (fragile) / Scrittura L1. *Prova:* dal tuo messaggio, leggi e "più o meno" capisci macro VBA e script Python generati da un'AI, ma da solo non sapresti scriverli. È un'ipotesi: la conferma l'autoverifica (domande in chat, chiave qui sotto).
- **Livello obiettivo:** L3, cioè scrivere da solo strumenti di automazione affidabili per il tuo lavoro. L4 (strumenti per i colleghi) è facoltativo, in §3.
- **Tempo:** 6 h a settimana · **Lingua:** sessioni in italiano, testo guida in inglese (gratuito online) con riferimento ufficiale in italiano · **Vincoli:** PC su cui puoi installare programmi; se è un PC aziendale bloccato, chiedi all'IT Python 3.15 e VS Code oppure usa il PC di casa.
- **Che cosa cambia nel piano per via del tuo profilo:**
  - Esempi ed esercizi su distinte base, codici articolo, masse e materiali, **sempre con dati inventati**: mai file o codice dell'azienda negli esercizi né in chat.
  - Il primo ostacolo "da Excel" è previsto: una variabile non è una cella che si ricalcola (concetto soglia 1).
  - Gli export CSV di Excel in italiano (separatore `;`, virgola decimale) entrano già nel Ponte 1 (ex02, U09), perché sono il pane quotidiano dei tuoi report.
  - Saper leggere codice AI è un vantaggio: lo usiamo negli esercizi di tracciamento. Il punto debole è la scrittura, quindi il Ponte 1 punta lì (l'asse in ritardo frena l'altro).
  - CS50P resta, ma non come guida del piano (motivo in §2, Risorse).

**Chiave dell'autoverifica** (le 7 domande sono nella risposta in chat; correggile con il tutor nella sessione S0).
1. **[L1]** È un file di testo con istruzioni Python, eseguite in ordine dall'alto in basso dall'interprete Python. Serve Python installato; lo lanci con `python report.py` dal terminale (o con "Run" nell'editor). *Solido* = interprete + esecuzione in ordine.
2. **[L2 lettura]** Stampa solo `vite M6 6`: la vite passa da 4 a 6, il dado resta a 4 e `4 > 4` è falso.
3. **[L2 lettura]** Stampa `7.5` e poi `33`: con una stringa, `*` ripete il testo (`"3"` due volte), non moltiplica. *Solido* = entrambe le righe, con il perché del `33`.
4. **[L2 scrittura]** Per esempio:
   ```python
   totale = 0
   for m in masse:
       totale = totale + m
   print(totale)   # 4.7
   ```
   *Solido* = accumulatore inizializzato **prima** del ciclo, aggiornato dentro, stampato **dopo**.
5. **[L3]** Con il separatore predefinito (la virgola) la riga si spezza nel punto sbagliato: `['A-102;Acciaio S235;0', '250']`. Si sistema con `csv.reader(f, delimiter=";")` e convertendo `"0,250"` (virgola → punto, poi `float`); con pandas, `read_csv(..., sep=";", decimal=",")`. Bonus: attenzione alla codifica del file (`encoding=...`). *Solido* = separatore + virgola decimale.
6. **[L3]** Un 503 **non** genera un'eccezione da solo: lo script prosegue e si rompe più avanti (per esempio su `.json()`) o elabora una pagina d'errore; se il server non risponde, senza `timeout` lo script può restare appeso, oppure si ferma con un traceback (`ConnectionError`). Va scritto: `timeout=...`, `response.raise_for_status()` (o il controllo di `status_code`), `try/except requests.exceptions.RequestException` con un messaggio chiaro, eventualmente un nuovo tentativo dopo un'attesa. *Solido* = almeno "503 non solleva da solo" + timeout + gestione dell'eccezione.
7. **[L4]** Almeno tre fra: validazione dei file in ingresso con errori chiari (colonne e tipi attesi); test automatici con file di esempio, anche "storti"; dipendenze fissate (ambiente virtuale + `requirements.txt` o `pyproject.toml`) e installazione documentata; controllo di versione (git) e versioni numerate; log; distribuzione come comando o eseguibile; integrazione continua. *Solido* = tre misure con il perché.

**Punteggio.** Il tuo livello è il più alto in cui hai risposto bene a **tutto**; se hai sbagliato una domanda sotto, quella si ripassa per prima.
| Risultato | Che cosa vuol dire | Da dove parti |
|---|---|---|
| 1 sbagliata | L1 ancora da consolidare | Ponte 1 (§2) da U01; S0 un po' più lunga |
| 1 giusta, 2 o 3 sbagliate | Lettura L1 / Scrittura L1 | Ponte 1 (§2) invariato, con più esercizi di tracciamento nelle prime due settimane |
| 1–3 giuste, 4 sbagliata | **Lettura L2 / Scrittura L1 (la mia ipotesi)** | Ponte 1 (§2) così com'è |
| 1–4 giuste, 5 o 6 sbagliate | L2 su entrambi gli assi | In S0 chiedi "facciamo l'esame del Ponte 1": se lo passi, Ponte 2 (§3); se no, Ponte 1 solo sulle unità mancate |
| 1–6 giuste, 7 sbagliata | L3 | Esame del Ponte 2 (§3); se lo passi, il piano cambia: chiedi al tutor di ricalibrarlo verso L4 |
| Tutte giuste | L4 o più | Questo piano non fa per te: chiedine uno nuovo |
| Miste (es. 5 giusta ma 4 sbagliata) | Profilo frastagliato: conosci concetti che non sai ancora scrivere | Il livello è quello sotto la prima domanda sbagliata: qui Ponte 1 (§2), con le domande mancate in testa ai riscaldamenti |

## 1. La scala per Python applicato all'automazione
| Livello | Com'è in questo campo | Sai… | Compito tipico | Equivalente professionale (approssimativo) |
|---|---|---|---|---|
| **L1** | Sai che uno script è una sequenza di istruzioni eseguite in ordine; ne lanci uno ricevuto da altri | dire a grandi linee che cosa fa uno script; eseguirlo; cambiare il nome del file d'ingresso | lanciare uno script che converte un CSV | utente curioso |
| **L2** | Hai il modello mentale: tipi, variabili, `if`, cicli, funzioni, liste, dizionari, file | prevedere l'output di uno script di 30 righe; scrivere **da solo** programmi brevi; leggere un traceback | da un CSV inventato di distinta, sommare le masse per materiale | programmatore principiante |
| **L3** | Scrivi da zero strumenti di 100–300 righe con librerie (openpyxl, pandas, requests), gestione degli errori, test (pytest), ambiente virtuale; leggi la documentazione | automatizzare un report reale: leggere più Excel, pulire, aggregare, chiamare un'API, scrivere un Excel formattato | report mensile delle distinte con prezzi convertiti in EUR via API, con test | junior developer |
| **L4** | Progetti strumenti usati da altri: struttura a pacchetto, dipendenze bloccate, validazione dei dati, log, test automatici e CI, prestazioni, compromessi (file o database, pandas o alternative) | distribuire un tool ai colleghi e mantenerlo; leggere il codice delle librerie | un tool di reparto con installazione, versioni e test automatici | sviluppatore mid–senior |
| **L5** | Crei librerie, standard e architetture adottati da altri; contribuisci a progetti open source; insegni a tutti e cinque i livelli | definire come si automatizza in azienda; far accettare un contributo a una libreria come openpyxl o pandas | una libreria interna adottata da più reparti | staff / principal engineer |

📍 Sei qui: **Lettura L2 (fragile) / Scrittura L1** → 🎯 Obiettivo: **L3**. Le corrispondenze professionali sono indicative.

## 2. Il tuo prossimo ponte: Scrittura L1 → L2, "Dal leggere allo scrivere"

**La svolta.** Da *riconoscere* il codice a *produrlo*. Leggere uno script dell'AI è riconoscimento: il testo è lì e lo segui. Scrivere è richiamo e generazione: parti da un file vuoto, scegli le istruzioni, prevedi lo stato del programma, e quando si rompe leggi l'errore e lo sistemi. È la differenza fra leggere una tavola e modellare il pezzo in CAD partendo da una specifica. **Dove l'analogia non regge:** in CAD la geometria la vedi subito; lo stato di un programma (i valori delle variabili) è invisibile finché non lo tracci a mente o lo esegui. Per questo il ponte insiste sul tracciamento.

**Concetti soglia.**
1. **Il programma ha uno stato che cambia una riga alla volta.** Ostico perché il codice dell'AI lo leggi come un testo, non come un processo; e da Excel arriva l'idea che `totale = a + b` si aggiorni da solo quando cambia `a`: non succede, il conto è fatto una volta. Quando scatta, sai tracciare qualunque ciclo a mente.
2. **Funzioni: ingressi → `return` → uscita** (e non `print`). Ostico perché `print` "sembra" restituire qualcosa. Quando scatta, spezzi un problema in pezzi che si testano uno per uno, ed è così che funzionano i test di questa cartella.
3. **La distinta come lista di dizionari** (una riga = un dizionario colonna → valore), con l'aliasing: due nomi possono indicare la *stessa* lista. Quando scatta, il passaggio da una tabella Excel ai dati in Python diventa naturale.

**Checklist delle conoscenze.**
- [ ] ⚠ Strumenti: installare Python con l'install manager, usare il terminale (`cd`, `dir`, `python file.py`), `python -m pip install`, VS Code, lanciare `python -m pytest -v` e leggerne l'output
- [ ] Tipi `int`, `float`, `str`, `bool`; conversioni; perché `"3" * 2` dà `"33"`; perché `0.1 + 0.2` non dà esattamente `0.3` e a che cosa serve `round()`
- [ ] Variabili e assegnazione (non sono celle Excel con formula)
- [ ] Confronti, `and`/`or`/`not`, `if`/`elif`/`else`
- [ ] Cicli `for` su liste e su `range`, `while`, accumulatori (somma, conteggio, massimo), `break`/`continue`
- [ ] Funzioni: parametri, `return` contro `print`, valori predefiniti, variabili locali
- [ ] Traceback letto dal basso; `NameError`, `TypeError`, `ValueError`, `KeyError`, `IndexError`; `try`/`except`
- [ ] Liste: indici, slicing, `append`, metodi, aliasing
- [ ] Dizionari: chiavi e valori, `.get()`, `.items()`, contare e raggruppare per chiave
- [ ] Stringhe: `strip`, `split`, `replace`, `upper`, f-string, formattazione dei numeri
- [ ] File: leggere e scrivere testo, `pathlib`, codifica ⚠ (gli export di Excel non sono sempre UTF-8)
- [ ] CSV: modulo `csv`, `DictReader`, separatore `;` e virgola decimale

**Come acquisirlo** (metodo → quanto spesso → perché funziona).
1. **Prevedi, poi esegui:** prima di lanciare qualunque frammento scrivi che cosa stamperà, poi controlla (anche passo passo in Python Tutor). In ogni sessione. *Perché:* la previsione seguita da un riscontro costruisce il modello mentale dell'esecuzione e fa emergere le misconcezioni.
2. **Esercizi con i test scritti prima**, in `esercizi/`: tentativo prima, aiuti un gradino alla volta. 2–5 a sessione. *Perché:* generare la soluzione fissa più che rileggerla (effetto generazione), e il test dà un riscontro immediato e oggettivo.
3. **Esempio svolto → completamento → da zero:** a ogni unità nuova il tutor parte da un esempio su un problema simile e da esercizi a pezzi mancanti, poi toglie il supporto. *Perché:* chi inizia impara di più studiando soluzioni, ma il supporto va ridotto man mano (effetto inversione dell'expertise).
4. **Riscrittura a memoria:** il sabato riscrivi da zero, senza guardare, un esercizio della settimana prima. *Perché:* pratica di richiamo distanziata.
5. **Flashcard in Anki (FSRS), 5 minuti al giorno,** su sintassi, messaggi d'errore e trappole: le crea il tutor dai tuoi errori. *Perché:* ripetizione distanziata.
6. **Al lavoro, "prima io":** quando chiedi all'AI una macro o uno script, prima scrivi in 3 righe che cosa ti aspetti che faccia, o abbozza lo scheletro in 10 minuti, poi confronta. *Perché:* trasforma un'abitudine passiva in pratica di generazione.

**Risorse**
- **Testo guida:** *Automate the Boring Stuff with Python*, 3ª ed. — Al Sweigart (No Starch Press, 2025) · libro · inglese · **gratis online** con licenza Creative Commons (cartaceo a pagamento) · https://automatetheboringstuff.com — *Perché questo:* scritto per chi non è programmatore e vuole automatizzare lavoro d'ufficio; i capitoli successivi coprono proprio il tuo obiettivo (cap. 14 Excel con openpyxl, cap. 18 CSV e JSON, cap. 13 `requests` e un'API meteo). È un testo, quindi il tutor ci si può appoggiare capitolo per capitolo e scrivere gli esercizi. *Come usarlo:* un capitolo per unità (tabella sotto). La lettura è il passo "impara" della sessione e sta dentro le 6 h: se leggi prima, la sessione si accorcia. Le "Practice Questions" di fine capitolo le fai a libro chiuso nel quiz del sabato. *Tempo:* 15–20 h di lettura nel Ponte 1, già comprese nelle sessioni. *[verificato il 12/12/2026: edizione, licenza e indice dei capitoli sul sito; anno dalle schede editoriali]*
- **Spiegazioni in video, facoltative:** **CS50P**, *CS50's Introduction to Programming with Python* — David J. Malan, Harvard · video-lezioni · inglese (sottotitoli) · gratis · https://cs50.harvard.edu/python/ — *Perché non è la guida del piano:* la sua politica di onestà accademica considera non ragionevole usare AI diverse da quelle di CS50 (cita ChatGPT, Claude, Copilot, Gemini) che suggeriscono o completano risposte o codice; ammette solo i suoi strumenti (CS50 Duck). Quindi io non posso farti da tutor sui suoi problem set, e un piano che si regge sulle sessioni con il tutor non può poggiare su quegli esercizi. *Come usarlo qui:* (a) come **lezioni parallele** quando un argomento non ti entra dal libro: Week 0 ↔ U01, Week 1 ↔ U02, Week 2 ↔ U03, Week 3 ↔ U05, Week 6 ↔ U09 (Week 4 e Week 5 servono nel Ponte 2); (b) come **verifica esterna senza AI** dopo il Ponte 1: fai i problem set da solo con le sue regole (solo CS50 Duck, mai il tutor di questa cartella). Con almeno il 70% su ogni problema e sul progetto finale c'è il certificato CS50 gratuito. *Tempo:* 1–2 h a lezione, da prendere dentro le 6 h, non in aggiunta. *Regola:* per ogni ora di video, almeno tre di esercizi. *[verificato il 12/12/2026: pagine del corso, dell'onestà accademica e del certificato]*
- **Vedere il codice che gira:** Python Tutor — Philip Guo · https://pythontutor.com · gratis — incolla il tuo frammento ed eseguilo passo passo per controllare le tue previsioni. Usa solo la visualizzazione: se il sito ti propone aiuti AI, non usarli. *Tempo:* minuti, dentro le sessioni. *[classico, citato a memoria; link controllato]*
- **Riferimento in italiano:** Tutorial ufficiale di Python in italiano — Python Software Foundation · https://docs.python.org/it/3/tutorial/ · gratis · traduzione parziale, documentazione di Python 3.15 — per la definizione ufficiale di un costrutto in italiano. È scritto per chi programma già: consultalo, non usarlo come primo libro. *[verificato il 12/12/2026]*
- **Pratica extra (facoltativa):** traccia Python di Exercism — https://exercism.org/tracks/python · gratis · esercizi con test e mentori volontari. Solo se ti avanza tempo. *[classico, citato a memoria; link controllato]*

**Pratica e progetto.** U10, mini-progetto `riepilogo_distinta`: legge una distinta base CSV **inventata**, esportata "all'italiana" (`;` e virgola decimale); calcola la massa totale per materiale e il numero di pezzi per codice; segnala le righe con dati mancanti o non numerici; scrive `riepilogo.csv`. Il tutor scrive compito e test; tu scrivi tutto il codice. È la versione in piccolo del report che vuoi automatizzare.

**Piano settimanale** (date copiate da `calendario/calendario.md`; orario indicativo 21:00, spostalo pure nel calendario. Mar e gio 75 min, sab 120 min, ripassi da 5–15 min quasi ogni giorno: in totale 5,5–6 h a settimana. Nessuna sessione né ripasso il 24, 25, 26 e 31 dicembre, l'1 e il 6 gennaio. Nei giorni di sessione il ripasso è all'inizio della sessione).
| Settimana | Sessioni (ciclo: prevedi → impara → genera → richiama → riscontro → distanzia) | ATBS | Ripassi nei giorni senza sessione, e controlli |
|---|---|---|---|
| 0 | **sab 12/12** S0: autoverifica, installazione, primo lancio dei test (≤25 min) | — | — |
| 1 | mar 15/12 U01 Basi: espressioni, tipi, variabili · gio 17/12 U01 Conversioni e prima funzione (ex01, ex02) · sab 19/12 U02 Flusso di controllo + quiz | cap. 1–2 | ripassi 16, 18, 20/12; quiz senza AI del sabato (10 min) |
| 2 | mar 22/12 U02 Condizioni composte e casi limite · dom 27/12 U03 Cicli `for` e `while` (settimana di Natale: 2 sessioni) | cap. 2–3 | ripasso 23/12 |
| 3 | mar 29/12 U03 Accumulatori: somme, conteggi, massimi · sab 2/1 U04 Funzioni + quiz | cap. 3–4 | ripassi 28, 30/12, 3/1 |
| 4 | mar 5/1 U04 Parametri, `return`, ambito delle variabili · gio 7/1 U05 Debug, traceback, eccezioni · sab 9/1 U06 Liste + quiz | cap. 4–6 | ripassi 8, 10/1 |
| 5 | mar 12/1 U06 Metodi, slicing, alias · gio 14/1 U07 Dizionari · sab 16/1 U07 Liste di dizionari: la distinta come tabella + quiz | cap. 6–7 | ripassi 13, 15, 17/1 |
| 6 | mar 19/1 U08 Stringhe · gio 21/1 U08 Pulire codici articolo e descrizioni · sab 23/1 U09 Leggere e scrivere file + quiz | cap. 8, 10 | ripassi 18, 20, 22, 24/1 |
| 7 | mar 26/1 U09 CSV all'italiana · gio 28/1 U10 Mini-progetto, parte 1 · sab 30/1 U10 Mini-progetto, parte 2 + quiz misto | cap. 18 (parte CSV) | ripassi 27, 29, 31/1 |
| 8 | mar 2/2 ripasso misto e prova d'esame simulata · gio 4/2 ripasso mirato sugli errori · **sab 6/2 ESAME Ponte 1** | — | ripassi 1, 3, 5/2 |

**Esame d'uscita (boss fight), senza AI.** Sabato 6/2/2027, 120 minuti, preparato prima dal tutor in `esami/ponte1/`. Senza appunti, senza internet, senza AI (né tutor né editor); è ammesso solo `help()` dentro Python. Promosso = tutti e quattro i criteri, senza misconcezioni critiche (per esempio confondere `return` e `print`).
1. **Scrivere:** 4 esercizi nuovi con test (uno su un file CSV all'italiana): tutti i test verdi entro 75 minuti.
2. **Tracciare:** prevedi l'output di 4 frammenti (cicli, liste con alias, dizionari, funzioni): almeno 3 esatti, verificati eseguendoli.
3. **Correggere:** 2 script rotti con il loro traceback: trovi riga e causa e li sistemi, test verdi.
4. **Spiegare:** spieghi riga per riga una tua soluzione d'esame; il tutor la valuta con una griglia scritta prima.

**Trappole.**
- *"Quando lo leggo lo capisco"*: è l'illusione di fluidità del codice letto. Rimedio: scrivi sempre prima di guardare qualunque soluzione; riscrittura a memoria il sabato.
- *Tutorial infinito:* guardare lezioni di CS50P senza scrivere. Rimedio: almeno 3 ore di esercizi per ogni ora di video.
- *"Solo per questa volta" all'AI:* chiedere il codice dell'esercizio, o accettare il completamento automatico dell'editor. Rimedio: AI di VS Code spenta in questa cartella (`.vscode/settings.json`), scala degli aiuti del tutor.
- *Saltare i messaggi d'errore:* il traceback è la prima fonte di aiuto, si legge dal basso.
- *Dati aziendali negli esercizi:* solo dati inventati; i file veri arrivano nel Ponte 2, e solo nel rispetto delle regole aziendali.

**Tempo stimato.** ~45 h ≈ 8 settimane al tuo ritmo, feste comprese *(stima di massima)*.

## 3. I ponti successivi (anteprima, da ricalibrare dopo ogni esame)

### Ponte 2, L2 → L3: "Dallo script all'automazione affidabile" (febbraio → luglio 2027 circa)
- **La svolta:** da programmi che funzionano su dati di esempio a strumenti che lavorano su file veri e servizi esterni, con librerie, gestione degli errori e test. Leggere la documentazione diventa una competenza centrale.
- **Concetti soglia:** (1) la tabella come oggetto: con pandas si opera su colonne intere, non riga per riga come in un ciclo; (2) HTTP e JSON come contratto: richiesta, codice di stato, errori e tempi d'attesa; (3) l'ambiente come parte del programma: ambiente virtuale, dipendenze, versioni.
- **Unità:** U11 ambienti virtuali, pip, moduli, script da riga di comando (ATBS cap. 12, App. A) · U12 test con pytest · U13 Excel con openpyxl (cap. 14) · U14 pandas: lettura, pulizia, `groupby`, `merge` · U15 JSON e API web con `requests` (cap. 13 "Accessing a Weather API", cap. 18 JSON) · U16 errori robusti, log, organizzazione dei file (cap. 11) · U17 progetto.
- **Testo guida:** ATBS 3ª ed., capitoli indicati. **Di supporto:** *Python for Data Analysis*, 3ª ed. — Wes McKinney (O'Reilly, 2022), gratis online in versione open access su https://wesmckinney.com/book/ (cap. 5–8 e 10) *[verificato il 12/12/2026]*. Attenzione: è scritto per pandas 1.x, mentre pandas 3.0 (21/1/2026) ha cambiato alcuni comportamenti predefiniti (copy-on-write, tipo stringa dedicato): in caso di dubbio vale la documentazione ufficiale, https://pandas.pydata.org/docs/ *[verificato il 12/12/2026]*. Documentazione di `requests` (https://requests.readthedocs.io), di openpyxl (https://openpyxl.readthedocs.io) e di pytest (https://docs.pytest.org) come riferimento *[classici, citati a memoria; link controllati]*. CS50P Week 4 (Libraries) e Week 5 (Unit Tests) come lezioni facoltative.
- **Progetto (dal tuo lavoro):** `report_distinte`: legge le distinte (Excel, inventate o anonimizzate e solo se le regole aziendali lo permettono) di una cartella, le valida, aggrega per codice, materiale e fornitore, converte i prezzi d'acquisto in EUR con l'API gratuita Frankfurter (https://frankfurter.dev, nessuna chiave richiesta; le risposte vanno salvate in cache perché il servizio pubblico non garantisce disponibilità *[verificato il 12/12/2026]*), scrive un Excel formattato, con test pytest.
- **Esame d'uscita, senza AI:** 3 ore su una cartella di file Excel/CSV mai visti e la specifica di un'API: lo script produce un report identico a quello di riferimento (verificato dai test del tutor), gestisce file mancanti, righe sbagliate e API non raggiungibile, include 3 test scritti da te. È ammessa solo la documentazione ufficiale (Python, pandas, openpyxl, requests): niente AI, forum o codice tuo vecchio.
- **Tempo:** ~100–120 h ≈ 4–5 mesi a 6 h a settimana *(stima di massima)*.

### Ponte 3, L3 → L4 (facoltativo, se vorrai dare strumenti ai colleghi): "Dal mio script al software per altri"
- **La svolta:** il codice lo usano e lo mantengono altri: contano installazione, versioni, robustezza e manutenibilità più della singola funzione.
- **Concetti soglia:** la manutenibilità come requisito; i compromessi (file o database, semplicità o generalità).
- **Testo guida:** Python Packaging User Guide (https://packaging.python.org) e un testo avanzato come *Fluent Python* di Luciano Ramalho (O'Reilly) *[classici, citati a memoria: verifica l'edizione più recente prima di comprarlo]*; revisione del codice da parte di un collega sviluppatore.
- **Esame d'uscita:** un tuo strumento usato da almeno 3 colleghi per un mese, con installazione documentata, test automatici che girano a ogni modifica e nessun malfunzionamento bloccante aperto.
- **Tempo:** da mesi ad anni.

## 4. Il tuo stack di studio con l'AI
- **Tutor:** questa cartella, con la skill five-levels-learning in modalità TUTOR, appoggiata al capitolo di ATBS dell'unità (§5). Fuori dalla cartella, per un quiz al volo dal telefono, il prompt in fondo a §5.
- **Richiamo e distanziamento:** Anki con lo scheduler FSRS (https://apps.ankiweb.net, gratis su desktop, web e Android) per le carte create a fine sessione; `calendario/calendario.ics` da importare in Outlook o Google Calendar per sessioni e ripassi.
- **Verifiche senza AI:** quiz di 10 minuti ogni sabato; esame del Ponte 1 il 6/2/2027; facoltativo, i problem set di CS50P fatti con le sue regole.
- **Persone:** un collega che programma, per una revisione del mini-progetto U10 (codice e dati inventati, quindi condivisibile); i mentori di Exercism se fai la traccia Python; la community italiana Python Italia (https://www.python.it) *[citata a memoria; link controllato]*.
- **Al lavoro:** l'AI puoi continuare a usarla per il lavoro vero, ma con la regola "prima io" (§2, metodo 6) e nel rispetto delle regole aziendali su AI e dati.

## 5. Come si svolge una sessione
- **La cartella:** `CLAUDE.md` contiene le regole del tutor · `diario.md` è la memoria tra le sessioni · `piano.md` è questo piano · `esercizi/` contiene compiti e test (scritti dal tutor) e le tue `soluzione.py` (scritte solo da te) · `esami/` e `schede/` (flashcard) li crea il tutor quando servono · in `calendario/` ci sono `calendario.ics` da importare, `calendario.md` leggibile e `sessioni.json`, la sorgente per rigenerarlo · `.vscode/settings.json` spegne l'AI integrata di VS Code solo qui.
- **Per iniziare:** apri una **nuova** sessione di Claude Code in questa cartella (dal terminale: `cd` nella cartella, poi `claude`; oppure scegli la cartella nell'app desktop) e scrivi **"Iniziamo la sessione"**. `CLAUDE.md` carica la skill in modalità tutor; il tutor legge il diario e ti dice che cosa ripassare e qual è l'unità successiva. Una sessione nuova ogni volta costa meno e parte pulita: la memoria è nel diario.
- **Dentro una sessione** (75 o 120 min): richiamo di riscaldamento → obiettivo → previsione → spiegazione breve con un esempio e un non-esempio → esercizi (prima il tentativo, aiuti un gradino alla volta) → spieghi tu → biglietto d'uscita, nuove carte, aggiornamento del diario.
- **Esami:** scrivi **"Facciamo l'esame del Ponte 1"**. Griglia e test sono preparati prima; niente aiuti; correzione alla fine.
- **Fuori dalla cartella** (es. quiz dal telefono), incolla in qualunque assistente:
  > Interrogami su Python, unità {unità} di *Automate the Boring Stuff with Python* (3ª ed.), al livello L2 su una scala a 5 livelli. Una domanda alla volta: richiamo, previsione dell'output di brevi frammenti di codice e domande "perché", con anche argomenti delle unità precedenti: {elenco}. Prima di dirmi se ho ragione chiedimi quanto sono sicuro (1–5). Non scrivere codice al posto mio. Alla fine elenca i miei errori, soprattutto quelli fatti con sicurezza alta, e fanne flashcard nel formato "domanda ; risposta".

## 6. Primo passo oggi (≤25 min)
1. **Autoverifica (8 min):** rispondi a mano, senza AI né internet, alle 7 domande della risposta in chat.
2. **Installazione (12 min):** da https://www.python.org/downloads/ scarica il **Python install manager** (è il metodo consigliato su Windows; a dicembre 2026 installa Python 3.15) e accetta le proposte di configurazione. Poi, in un terminale, `python --version` e `python -m pip install pytest`. Installa VS Code (https://code.visualstudio.com) se non lo hai. *[metodo d'installazione verificato sulla documentazione ufficiale il 12/12/2026]*
3. **Sessione S0 (5 min):** apri Claude Code in questa cartella e scrivi "Iniziamo la sessione". Il tutor corregge l'autoverifica, registra il risultato nel diario e ti fa lanciare `python -m pytest -v` in `esercizi/U01_basi/ex01_massa_riga`: deve fallire con `ModuleNotFoundError`, ed è giusto così. Il codice lo scrivi martedì e giovedì.
