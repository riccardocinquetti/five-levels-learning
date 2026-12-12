# P6. Report dei costi da CSV ed Excel

**Dopo**: CS50P settimana 6 (File I/O) · **Tempo**: 2-3 ore, anche in due sessioni · **File**: `p6_report_csv.py`, `p6_report_excel.py`

Questo è il cuore del tuo obiettivo: dal file della distinta a un report per fornitore.

## Le regole sui dati (valgono per tutte e tre le parti)

- Le righe con fornitore `Interno` sono assiemi: si saltano.
- Le righe con fornitore esterno ma **senza prezzo** sono anomalie: non bloccano il programma, finiscono in un elenco a parte.
- Costo di una riga = quantità × prezzo unitario × cambio verso EUR. Per ora usa cambi fissi: USD 0.92, CHF 1.08, EUR 1. Nel bonus li prendi dall'API.
- Qui moltiplichi solo la quantità della riga, perché tutti gli assiemi della distinta di esempio hanno quantità 1. Il caso generale lo risolvi in P8.

## Parte A: CSV (`p6_report_csv.py`)

1. **Prima l'errore, apposta.** Apri `../dati/distinta_base_esempio_ansi.csv` con `encoding="utf-8"` e guarda cosa succede. Poi aprilo con `encoding="cp1252"`, la codifica con cui Excel su Windows in italiano salva "CSV (delimitato dal separatore di elenco)".
2. **Poi l'altro file.** Apri `../dati/distinta_base_esempio_utf8.csv` con `encoding="utf-8"` e stampa le chiavi della prima riga: la prima chiave ha un carattere invisibile davanti, il BOM che Excel mette nei "CSV UTF-8". Rifallo con `encoding="utf-8-sig"`.
3. Leggi con `csv.DictReader(file, delimiter=";")`. Per quantità e prezzi usa `numero_it` da P3/P5.
4. Calcola, per ogni fornitore, il numero di righe e il costo in EUR.
5. Scrivi `report_fornitori.csv` ordinato dal costo più alto, con colonne `Fornitore;Righe;Costo EUR`, separatore `;`, virgola decimale e `encoding="utf-8-sig"`, così Excel in italiano lo apre bene con un doppio clic. Verificalo aprendolo davvero in Excel.
6. Stampa a video le anomalie.

## Parte B: Excel con openpyxl (`p6_report_excel.py`)

1. Leggi `../dati/distinta_base_esempio.xlsx`, foglio `Distinta`, con `openpyxl.load_workbook` e `iter_rows(min_row=2, values_only=True)`. Nota la differenza: qui i numeri sono già numeri, niente `numero_it`, e le celle vuote arrivano come `None`.
2. Stesso calcolo della parte A. Se hai scritto bene la parte A, la funzione di calcolo è la stessa: cambia solo la lettura.
3. Scrivi `report_fornitori.xlsx` con due fogli:
   - `Per fornitore`: intestazione in grassetto, larghezze delle colonne sensate, costi con formato `#,##0.00`;
   - `Anomalie`: codice e descrizione delle righe senza prezzo.

## Parte C (facoltativa): lo stesso con pandas

Con `pandas.read_excel` e `groupby`, il calcolo della parte B sta in circa 10 righe. Fallo **dopo** A e B: pandas è potente proprio perché ora sai cosa fa al posto tuo.

## Controlla i tuoi risultati (cambi fissi)

| Fornitore | Righe | Costo EUR |
|---|---|---|
| Fornitore Epsilon | 2 | 227,00 |
| Fornitore Alfa | 5 | 219,20 |
| Fornitore Delta (US) | 2 | 21,53 |
| Fornitore Gamma (CH) | 2 | 8,10 |
| Fornitore Beta | 5 | 6,84 |
| **Totale** | | **482,67** |

Anomalie: 1 riga, `COM-200610` (olio, prezzo mancante).

## Bonus

Sostituisci i cambi fissi con quelli del giorno, riusando P4: **una chiamata per valuta, non una per riga**.

## Domande per la revisione

- Perché è meglio indicare sempre `encoding=...` quando apri un file? (Indizio: dalla 3.15 Python usa UTF-8 per default, mentre la tua collega con un Python più vecchio su Windows no.)
- Come hai fatto a riusare lo stesso calcolo per CSV ed Excel? Se non ci sei riuscito, cosa lo impediva?
