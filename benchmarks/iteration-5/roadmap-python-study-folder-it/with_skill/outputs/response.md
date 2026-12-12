**In breve**
Sei a **Lettura L2 (fragile) / Scrittura L1**: segui il codice dell'AI, ma da un file vuoto non parti. Obiettivo: **L3**, script tuoi per report da Excel/CSV e chiamate API (verso luglio 2027). Prossimo ponte: **"Dal leggere allo scrivere"**, 8 settimane, esame il 6/2. Guida: *Automate the Boring Stuff with Python*; CS50P solo in parallelo.
**Oggi (25 min):** autoverifica qui sotto, installa Python e pytest, apri `studio-python` e scrivi "Iniziamo la sessione".

---

## Il tuo livello

Nella programmazione si misurano due cose distinte: **leggere** il codice e **scriverlo**. Tu leggi e "più o meno" capisci macro e script generati da un'AI, quindi in lettura sei circa a **L2**, anche se fragile. Da solo non li scriveresti, quindi in scrittura sei a **L1**. È un profilo frastagliato, ed è tipico di chi usa l'AI da un po'. Il primo ponte punta sulla scrittura, perché è l'asse rimasto indietro e frena anche l'altro.

Questa è un'ipotesi basata sul tuo messaggio. Per confermarla, rispondi a mano a queste domande, senza AI né internet (circa 8 minuti):

1. **[L1]** Hai un file `report.py`. Che cos'è, e che cosa serve per farlo girare sul tuo PC?
2. **[L2 lettura]** Che cosa stampa?
   ```python
   pezzi = {"vite M6": 4, "dado M6": 4}
   pezzi["vite M6"] += 2
   for codice, q in pezzi.items():
       if q > 4:
           print(codice, q)
   ```
3. **[L2 lettura]** Che cosa stampa?
   ```python
   def totale(quantita, prezzo):
       return quantita * prezzo

   print(totale(3, 2.5))
   print(totale("3", 2))
   ```
4. **[L2 scrittura]** Scrivi su carta un ciclo che calcola e stampa la somma di `masse = [1.2, 0.5, 3.0]` senza usare `sum()`.
5. **[L3]** Un CSV esportato da Excel in italiano ha righe come `A-102;Acciaio S235;0,250`. Che cosa succede se lo leggi con `csv.reader` senza opzioni, e come lo sistemi?
6. **[L3]** Il tuo script chiama un'API con `requests.get(url)` e il server risponde 503, oppure non risponde. Che cosa fa lo script se non hai previsto nulla, e che cosa dovresti scrivere?
7. **[L4]** Il tuo script dei report lo useranno 5 colleghi su PC diversi, con file che ogni tanto cambiano formato. Nomina tre cose che metti in piedi perché non si rompa in silenzio.

**Punteggio:** il tuo livello è il più alto in cui hai risposto bene a tutto; se ne sbagli una più in basso, si riparte da lì. Se hai fatto giuste 1–3 e sbagliato la 4, l'ipotesi è confermata: si parte dal Ponte 1. Se hai fatto giusta anche la 4, nella prima sessione chiedi l'esame del Ponte 1 e, se lo passi, si va al Ponte 2. La chiave e la tabella per tutti i casi, risultati misti compresi, sono in `studio-python/piano.md` §0. Nella prima sessione il tutor ti corregge le risposte.

## La scala per Python applicato all'automazione

| Livello | Com'è nel tuo campo | Compito tipico |
|---|---|---|
| **L1** | sai che uno script è una sequenza di istruzioni eseguite in ordine e ne lanci uno ricevuto | lanciare uno script che converte un CSV |
| **L2** 📍 *(lettura)* | hai il modello mentale (tipi, variabili, `if`, cicli, funzioni, liste, dizionari, file), prevedi l'output e scrivi **da solo** programmi brevi | da una distinta CSV inventata, sommare le masse per materiale |
| **L3** 🎯 | scrivi da zero strumenti di 100–300 righe con openpyxl, pandas e requests, gestione degli errori, test e ambiente virtuale | report mensile delle distinte con prezzi convertiti in EUR tramite API |
| **L4** | progetti strumenti che usano e mantengono altri: pacchetti, versioni, validazione, test automatici | un tool di reparto con installazione e aggiornamenti |
| **L5** | crei librerie e standard adottati da altri e contribuisci all'open source | una libreria interna usata da più reparti |

In scrittura sei a L1. Come riferimento professionale, molto approssimativo: L3 corrisponde a un junior developer e L4 a un mid-senior.

## CS50P: sì, ma non come guida del piano

CS50P è un ottimo corso, ma la sua politica di onestà accademica (che ho verificato oggi) non permette di usare sui problem set AI diverse da quelle di CS50. Cita espressamente ChatGPT, Claude, Copilot e Gemini, e ammette solo il loro CS50 Duck. Quindi non posso farti da tutor sui suoi esercizi, e un piano che si regge sulle sessioni con me non può poggiare su quegli esercizi. Lo usiamo in due modi:
- **lezioni video in parallelo**, quando un argomento non ti entra dal libro (la corrispondenza fra settimane del corso e unità del piano è nel file), con almeno tre ore di esercizi per ogni ora di video;
- **verifica esterna senza AI** dopo il Ponte 1: fai i suoi problem set da solo, con le sue regole. Con almeno il 70% su ogni problema e sul progetto finale c'è il certificato CS50 gratuito.

Come guida ho scelto un **testo**, così posso appoggiarmi a un capitolo per volta e scriverti esercizi miei.

## Il prossimo ponte: "Dal leggere allo scrivere" (Scrittura L1 → L2)

**La svolta.** Leggere uno script è riconoscere: il testo è lì e lo segui. Scrivere vuol dire partire da un file vuoto, scegliere le istruzioni, prevedere che cosa succede e, quando si rompe, leggere l'errore e sistemarlo. È la differenza fra leggere una tavola e modellare il pezzo in CAD partendo da una specifica. L'analogia regge fino a un certo punto: in CAD la geometria la vedi subito, mentre lo stato di un programma resta invisibile finché non lo tracci. Per questo, prima di eseguire qualunque codice, scriverai che cosa ti aspetti.

**Concetti soglia.**
1. **Lo stato cambia una riga alla volta.** Una variabile non è una cella Excel con formula: `totale = a + b` fa il conto una volta sola e non si aggiorna se poi cambia `a`.
2. **Funzioni: ingressi → `return`**, che è diverso da `print`. È su questo che si reggono i test degli esercizi.
3. **La distinta come lista di dizionari**: ogni riga è un dizionario colonna → valore. E due nomi possono indicare la stessa lista.

**Che cosa imparerai** (la checklist completa è nel file): installazione, terminale e pytest; tipi e conversioni; `if` e cicli; funzioni; come leggere un traceback ed eccezioni; liste, dizionari e stringhe; file e CSV "all'italiana", con `;` e virgola decimale.

**Risorse.**
- **Guida:** *Automate the Boring Stuff with Python*, 3ª ed., di Al Sweigart (No Starch Press, 2025). È gratis online con licenza Creative Commons su https://automatetheboringstuff.com. Un capitolo per unità: cap. 1–8, 10 e la parte CSV del cap. 18. È scritto per chi automatizza lavoro d'ufficio e più avanti tratta proprio Excel (cap. 14) e le API web (cap. 13). Nel Ponte 1 sono 15–20 h di lettura, già comprese nelle sessioni.
- **Video facoltativi:** CS50P, come detto sopra.
- **Vedere il codice che gira:** Python Tutor (https://pythontutor.com), per controllare le tue previsioni passo passo.
- **Riferimento in italiano:** il tutorial ufficiale di Python, https://docs.python.org/it/3/tutorial/ (traduzione parziale). Da consultare, non da usare come primo libro.

**Progetto (dal tuo lavoro).** Nell'unità U10 scrivi `riepilogo_distinta`. Lo script legge una distinta CSV inventata, esportata "all'italiana", calcola la massa per materiale e i pezzi per codice, segnala le righe sbagliate e scrive un riepilogo. Sempre e solo dati inventati: mai file dell'azienda negli esercizi o in chat.

**Questa settimana**

| Quando | Che cosa |
|---|---|
| **sab 12/12** (oggi, ≤25 min) | S0: autoverifica, installazione, primo lancio dei test |
| mar 15/12, 75 min | U01: espressioni, tipi, variabili (cap. 1) |
| mer 16/12, 5 min | ripasso a libro chiuso |
| gio 17/12, 75 min | U01: conversioni e prima funzione (esercizi ex01 ed ex02, già pronti) |
| ven 18/12, 10 min | ripasso |
| sab 19/12, 120 min | U02: `if`/`elif`/`else` (cap. 2) + quiz di 10 minuti senza AI |
| dom 20/12, 10 min | ripasso |

Durante le feste il carico cala: niente sessioni il 24, 25, 26 e 31 dicembre, né l'1 e il 6 gennaio. Le otto settimane complete sono nel file, con le stesse date del calendario.

**Esame d'uscita, senza AI** (sabato 6/2/2027, 120 minuti, preparato prima dal tutor). Senza appunti, internet né AI:
1. 4 esercizi nuovi con tutti i test verdi in 75 minuti;
2. l'output previsto giusto per almeno 3 frammenti su 4;
3. 2 script rotti corretti partendo dal traceback;
4. la spiegazione, riga per riga, di una tua soluzione.

## Dopo (dettagli nel file, §3)
- **Ponte 2, L2 → L3, "Dallo script all'automazione affidabile"** (feb → lug 2027 circa): openpyxl, pandas, `requests`, test e ambiente virtuale. Si chiude con un progetto `report_distinte` che converte i prezzi con l'API gratuita Frankfurter.
- **Ponte 3, L3 → L4** (facoltativo): strumenti per i colleghi, cioè pacchetti, versioni e test automatici.

## La cartella che ti ho preparato

```
studio-python/
├── CLAUDE.md          regole del tutor (le legge da solo a ogni sessione)
├── piano.md           il piano completo
├── diario.md          la memoria tra le sessioni (prima riga: questo collocamento)
├── calendario/        calendario.ics da importare in Outlook/Google, calendario.md, sessioni.json
├── esercizi/U01_basi/ ex01_massa_riga, ex02_numero_da_testo: compito.md + test_soluzione.py
└── .vscode/           spegne l'AI integrata di VS Code solo in questa cartella
```

- **Per iniziare una sessione:** apri una **nuova** sessione di Claude Code nella cartella (dal terminale `cd studio-python`, poi `claude`) e scrivi **"Iniziamo la sessione"**. Il tutor legge il diario e ti dice che cosa ripassare e su che cosa lavori. Per un esame scrivi "Facciamo l'esame del Ponte 1".
- **Come funziona una sessione:** prima provi tu, poi arrivano gli aiuti, un gradino alla volta. I test li scrivo io, `soluzione.py` la scrivi solo tu: non la tocco mai, al massimo ti indico la riga che fallisce e perché. A fine sessione: 3 domande a libro chiuso, flashcard per Anki e aggiornamento del diario.
- Nel file trovi anche il prompt da usare con qualunque assistente per un quiz dal telefono (§5).

## Oggi (≤25 min)
1. **8 min:** rispondi all'autoverifica qui sopra, a mano.
2. **12 min:** installa il **Python install manager** da https://www.python.org/downloads/ (è il metodo consigliato su Windows; oggi installa Python 3.15). Poi nel terminale lancia `python --version` e `python -m pip install pytest`. Se il PC è aziendale e bloccato, chiedi all'IT.
3. **5 min:** apri Claude Code in `studio-python` e scrivi "Iniziamo la sessione". Il tutor corregge l'autoverifica e ti fa lanciare i test di `ex01_massa_riga`. Devono fallire con `ModuleNotFoundError`, ed è giusto così: è il test che ti dice che cosa manca. Il codice lo scrivi martedì.

*Ho verificato oggi sul web: le regole sull'AI e il certificato di CS50P, l'edizione e l'indice di Automate the Boring Stuff, l'installazione di Python su Windows, l'API Frankfurter, pandas 3.0 e l'impostazione di VS Code che spegne l'AI. I 17 link del piano rispondono tutti. Per ogni risorsa, il file dice se l'ho verificata o se la cito a memoria. I test dei due esercizi li ho provati con una mia soluzione, che non ho salvato nella cartella.*
