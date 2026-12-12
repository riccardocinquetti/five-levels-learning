## Il tuo livello: 1 su 5, "lettore" (provvisorio)

Ho usato una scala pratica, pensata per chi vuole automatizzare il proprio lavoro con Python:

0. nessuna esposizione
1. **lettore**: capisci uno script scritto da altri, ma da pagina bianca non parti ← **tu oggi**
2. scrittore guidato: scrivi da zero script da 20-50 righe
3. autonomo su piccoli strumenti: report da Excel/CSV, API, test ← **giugno 2027**
4. strumenti usati anche dai colleghi ← fase 2, da luglio
5. esperto

È provvisorio perché si basa solo sulla tua descrizione. E leggere codice ben scritto da un'IA dà una sensazione di comprensione più forte di quella reale. Nella cartella c'è un test d'ingresso di 75 minuti: misura separatamente quanto leggi e quanto scrivi, e dice se il piano va accelerato.

Hai già vantaggi veri. Una distinta base è una tabella e un albero, cioè proprio le strutture dati che userai di più. Le formule di Excel sono già programmazione. E hai problemi reali da risolvere, che sono il motivo migliore per non mollare.

## Una correzione importante: CS50P e il tutor IA

La politica di onestà accademica di CS50P vieta l'aiuto di IA diverse da quella del corso sui problem set e sul progetto finale, e **cita Claude per nome**. Per quelli il tutor è il **CS50 Duck** (cs50.ai), che ti guida senza darti la soluzione. Fa bene anche al tuo obiettivo: i problem set sono proprio il punto in cui passi da "leggo" a "scrivo".

Ci dividiamo così:
- **Io non tocco il codice dei problem set.**
- **Io ti seguo su**: concetti delle lezioni, ripasso, prove ai checkpoint, problemi di installazione.
- **8 esercizi "ponte"**, uno dopo ogni settimana del corso. Portano ciò che hai appena imparato sulla tua distinta base: numeri all'italiana, API dei cambi valuta, report da CSV ed Excel, codici articolo con le regex, distinta multilivello esplosa. Lì ti faccio da tutor completo, con indizi a scalini e revisione del codice.

## Il piano in numeri

- CS50 stima **10-20 ore per ogni problem set**. Con 6 ore a settimana, ogni settimana del corso ti prende 2-3 settimane di calendario.
- **Scadenza ufficiale del corso: 30 giugno 2027** (23:59 UTC). Il piano parte lunedì 14 dicembre e chiude il **6 giugno 2027**, con 3 settimane di margine. In tutto sono circa 150 ore.
- **Checkpoint**: A il 7 febbraio (livello 2), B il 4 aprile (report da CSV ed Excel da solo), C il 16 maggio (tutti i problem set consegnati). Ogni checkpoint ha una prova "senza rete" e regole già scritte su cosa fare se resti indietro.
- La settimana tipo: tre sessioni da 2 ore (lezione, pratica, ponte), più 5 minuti per aggiornare i progressi.
- Da luglio 2027 c'è la fase 2: pandas, Excel formattato, API con chiave, uno strumento per il tuo reparto.

## Cosa ho preparato: la cartella `studio-python`

- `README.md`: da dove partire e come lavorare con me
- `01-livello.md`: la scala completa, con i criteri per salire di livello
- `02-setup.md`: GitHub, iscrizione, cs50.dev, Python 3.15 e VS Code sul PC
- `03-piano.md`: calendario settimana per settimana, checkpoint, cosa fare se sei in ritardo
- `04-progressi.md`: il tuo registro (consegne, esercizi ponte, diario, concetti da ripassare)
- `05-cs50-e-ia.md`: chi ti aiuta su cosa, e la regola sui dati aziendali
- `06-risorse.md`: link controllati oggi
- `CLAUDE.md`: le mie regole da tutor; se mi apri nella cartella le leggo da solo
- `test-ingresso/`: il test e la correzione delle parti che si autocorreggono
- `ponte/`: gli 8 esercizi, con i risultati attesi già calcolati, più `prova_setup.py` per verificare l'installazione
- `dati/`: una distinta inventata di un riduttore, in xlsx e in due CSV come li salva Excel in italiano (cp1252 e UTF-8 con BOM), con errori messi apposta
- `cs50p/`: il modello per gli appunti delle lezioni
- `progetto-finale/`: un'idea di progetto finale utile al lavoro (controllo distinta con report Excel) e la lista dei requisiti ufficiali

## Questa settimana (14-20 dicembre)

1. Leggi `README.md` e `05-cs50-e-ia.md` (10 minuti).
2. Fai il setup con `02-setup.md`. Usa un account GitHub **personale**: i progressi del corso sono legati allo username. Se il PC è aziendale, chiedi prima all'IT.
3. Fai il test d'ingresso, senza IA.
4. Guarda la lezione 0 di CS50P.
5. Poi aprimi nella cartella e scrivi "Sessione di studio": guardiamo insieme i tuoi esercizi della parte C del test.

Obiettivo della prossima settimana: consegnare il Problem Set 0 entro il 27 dicembre.

Un'ultima cosa: non incollare distinte, prezzi o codici aziendali reali in chat (con me o con altre IA) finché l'azienda non lo autorizza. Per esercitarti ci sono i dati inventati della cartella.
