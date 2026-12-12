# P3. Numeri all'italiana

**Dopo**: CS50P settimana 3 (Exceptions) · **Tempo**: circa 1 ora · **File**: `p3_numeri.py`

## Il problema

Un CSV salvato da Excel con impostazioni italiane contiene numeri come `12,50` o `1.234,50`. Per Python sono testo, e `float("12,50")` dà `ValueError` (domanda B3 del test d'ingresso). Questa funzione la riuserai in P5, P6 e nel progetto finale: falla bene.

## Cosa deve fare

1. Una funzione `numero_it(testo)` che restituisce un `float`:
   - toglie gli spazi all'inizio e alla fine;
   - toglie i punti delle migliaia e trasforma la virgola decimale in punto;
   - se il testo è vuoto o non è un numero, **solleva** `ValueError` con un messaggio chiaro, per esempio `raise ValueError(f"Numero non valido: {testo!r}")`.
2. Un `main()` che chiede `Valore: ` finché non riceve un numero valido (`try`/`except ValueError`), poi stampa `Letto: 1234.5`.

## Controlla i tuoi risultati

| Input | Risultato atteso |
|---|---|
| `7` | 7.0 |
| `12,50` | 12.5 |
| `  3,4  ` | 3.4 |
| `1.234,50` | 1234.5 |
| `1.234.567,8` | 1234567.8 |
| `-0,8` | -0.8 |
| (vuoto) | `ValueError` |
| `abc` | `ValueError` |
| `12,5,0` | `ValueError` |

## Il caso trappola (pensaci prima di scrivere codice)

Che cosa deve restituire `numero_it("12.50")`? Se togli tutti i punti diventa `1250`, cioè un prezzo cento volte più alto, **senza nessun errore**. È il bug peggiore: quello silenzioso. Decidi tu la regola (per esempio: il punto è ammesso solo se seguito da gruppi di esattamente 3 cifre, altrimenti `ValueError`), scrivila in un commento e implementala.

## Domande per la revisione

- Meglio che `numero_it` restituisca `None` quando sbaglia, o che sollevi un'eccezione? Perché?
- Dove deve stare il `try`: dentro `numero_it` o in `main`?
