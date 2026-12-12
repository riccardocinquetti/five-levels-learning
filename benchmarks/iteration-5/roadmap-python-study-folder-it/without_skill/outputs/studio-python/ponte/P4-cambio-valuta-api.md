# P4. Cambio valuta da un'API web

**Dopo**: CS50P settimana 4 (Libraries) · **Tempo**: circa 1,5 ore · **File**: `p4_cambio.py`

## Il contesto

Nella distinta di esempio alcuni prezzi d'acquisto sono in USD e in CHF. Per sommarli serve il cambio del giorno. Lo prendi dall'API gratuita **Frankfurter** (https://frankfurter.dev): non serve una chiave e risponde in JSON.

Prova prima nel browser, poi in Python:

```
https://api.frankfurter.dev/v2/rate/usd/eur
```

Risposta (verificata l'11 dicembre 2026; i valori cambiano ogni giorno lavorativo):

```json
{"date":"2026-12-11","base":"USD","quote":"EUR","rate":0.92388}
```

## Cosa deve fare

Si lancia da riga di comando con importo e valuta:

```
.venv\Scripts\python p4_cambio.py 250 USD
250.00 USD = 230.97 EUR (cambio del 2026-12-11, fonte Frankfurter)
```

## Requisiti

1. Argomenti con `sys.argv`. Se il numero di argomenti è sbagliato: `sys.exit("Uso: python p4_cambio.py IMPORTO VALUTA")`.
2. Importo non numerico: esci con un messaggio chiaro. Se vuoi accettare `250,50`, importa `numero_it` da P3.
3. La chiamata con `requests.get(url, timeout=10)`: **sempre** con il timeout, altrimenti il programma può restare appeso all'infinito.
4. Valuta inesistente: l'API risponde con codice HTTP 422 e un JSON come `{"status":422,"message":"invalid currency: XYZ"}`. Il tuo programma deve stampare un messaggio comprensibile, non un traceback.
5. Rete assente o proxy aziendale che blocca: cattura `requests.RequestException` e stampa un messaggio.
6. Tieni il calcolo in una funzione separata, `converti(importo, tasso)`, che non usa la rete: in P5 la testerai.

## Controlla i tuoi risultati

- `250 USD`: circa 231 EUR (con il cambio dell'11/12/2026: 230.97).
- `100 EUR`: deve restituire 100.00 EUR. Decidi tu se chiamare comunque l'API o gestirlo prima.
- `100 XYZ`: messaggio d'errore leggibile.
- `abc USD`: messaggio d'errore leggibile.
- Nessun argomento: messaggio d'uso.

## Bonus

Fai stampare il cambio verso EUR di USD, CHF e GBP in una tabellina. Leggi la documentazione dell'API per vedere se si può fare con una sola chiamata.

## Domande per la revisione

- Che differenza c'è tra `risposta.status_code`, `risposta.raise_for_status()` e `risposta.json()`?
- Perché è una buona idea separare `converti` dalla chiamata di rete?
