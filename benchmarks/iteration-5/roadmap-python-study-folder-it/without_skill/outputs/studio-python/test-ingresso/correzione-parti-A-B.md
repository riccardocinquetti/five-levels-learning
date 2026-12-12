# Correzione delle parti A e B

Aprila **solo dopo** aver finito la parte C. Tutte le risposte sono state verificate eseguendo il codice.

## Parte A

| | Output esatto | Cosa misura | Se hai sbagliato |
|---|---|---|---|
| A1 | `MEC-104520_revB` poi `10` | Concatenazione di stringhe, `len` | `+` tra stringhe le attacca senza spazi; `len` conta i caratteri, trattino compreso |
| A2 | `lotto medio` | `if/elif/else` e confini | `10 > 10` è falso, quindi si passa a `elif`: i casi al confine sono la fonte di bug più comune |
| A3 | `24` | Accumulatore in un ciclo | 2·2 + 4·2 + 6·2 = 4 + 8 + 12 |
| A4 | `vite M8` poi `rondella` | Dizionari, `.items()`, `>=` | `.items()` restituisce le coppie chiave-valore; 12 >= 12 è vero |
| A5 | `7.5` poi `None` | `print` contro `return` | **La domanda più importante del test.** `costo` stampa ma non restituisce niente, quindi `risultato` vale `None`. Una funzione che non ha `return` restituisce `None` |
| A6 | `3` | `split`, spacchettamento, `int` | Si sommano solo le righe che iniziano con "MEC": 2 + 1. Senza `int(q)` sarebbe un errore, perché `q` è testo |
| A7 | `[1, 2, 3, 9]` | Liste e riferimenti | `copia = valori` non copia la lista: dà un secondo nome **alla stessa** lista. Per una copia vera serve `valori.copy()` |

## Parte B

**B1.** Errore `TypeError: can't multiply sequence by non-int of type 'float'`. `input` restituisce **sempre testo**: `"4"` non è il numero 4. Correzione: `quantita = int(input("Quantità: "))`, oppure `float(...)` se ammetti decimali. Curiosità: con un intero, `"4" * 3` non dà errore ma `"444"`.

**B2.** Stampa `2` invece di `8`. Il `return` è dentro il ciclo, quindi la funzione esce al primo giro. Correzione: sposta `return totale` a sinistra, allo stesso livello del `for`. In Python l'indentazione **è** la logica.

**B3.** Errore `ValueError: could not convert string to float: '12,50'`. Python vuole il punto come separatore decimale. Correzione minima: `float("12,50".replace(",", "."))`. Ma attenzione a `"1.234,50"`, che ha il punto delle migliaia: lo risolvi per bene nell'esercizio ponte P3. Con i CSV di Excel in italiano questo problema lo incontrerai ogni settimana.

## Parte C

Nessuna correzione scritta: portami `c1.py`, `c2.py` e `c3.py` alla prima sessione, anche se non funzionano. Mi interessa più dove ti sei bloccato che il risultato.
