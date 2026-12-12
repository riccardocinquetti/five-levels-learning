# P7. Codici articolo e quote con le espressioni regolari

**Dopo**: CS50P settimana 7 (Regular Expressions) · **Tempo**: circa 1,5 ore · **File**: `p7_codici.py`

## Parte A: validare i codici

Nella distinta di esempio un codice valido è fatto così: prefisso `ASS`, `MEC` o `COM`, un trattino e 6 cifre. Per esempio `MEC-104520`.

1. Scrivi una funzione `codice_valido(codice)` che restituisce `True` o `False` usando `re.fullmatch` (oppure `re.search` con `^` e `$`).
2. Leggi `../dati/distinta_base_esempio.xlsx` e stampa i codici non validi con il **numero di riga di Excel**, così chi corregge il file li trova subito (l'intestazione è la riga 1).
3. Bonus: dai anche il motivo (minuscole, trattino mancante, numero di cifre sbagliato).

**Risultato atteso**: 2 codici non validi, alla riga 9 (`MEC10458`) e alla riga 16 (`mec-104570`).

## Parte B: estrarre le quote dalle descrizioni

Le descrizioni contengono informazioni utili scritte a mano: `Albero uscita Ø30 x 250`, `Vite TCEI M8x25 ISO 4762 8.8`, `Anello di tenuta 20x35x7 NBR`.

Scrivi una funzione per ciascun tipo, che restituisce i numeri trovati (o `None`):

| Funzione | Cerca | Esempio |
|---|---|---|
| `diametro(descr)` | `Ø` seguito da cifre | `Albero uscita Ø30 x 250` → 30 |
| `vite(descr)` | `M` + diametro + `x` + lunghezza | `Vite TCEI M8x25 ...` → (8, 25) |
| `tre_quote(descr)` | tre numeri separati da `x` | `Anello di tenuta 20x35x7 NBR` → (20, 35, 7) |

**Risultati attesi** sulla distinta di esempio:

- `diametro`: 5 righe (4 da Ø30 e 1 da Ø20).
- `vite`: solo la vite, (8, 25). Attenzione: `Rondella piana ISO 7089 M8` **non** deve corrispondere, perché non ha la lunghezza.
- `tre_quote`: i due anelli di tenuta, ma anche la linguetta `8x7x40`. Non è un errore della regex: è una scoperta sui dati. Come lo gestiresti?

## Domande per la revisione

- Perché `re.search(r"MEC-\d{6}", "XMEC-1234567")` trova qualcosa, anche se il codice non è valido?
- Una regex che "funziona su tutti gli esempi" è corretta? Come lo verifichi? (Indizio: P5.)
