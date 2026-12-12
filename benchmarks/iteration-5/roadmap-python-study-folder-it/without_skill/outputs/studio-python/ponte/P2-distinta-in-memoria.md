# P2. Totali di una distinta in memoria

**Dopo**: CS50P settimana 2 (Loops) · **Tempo**: circa 1,5 ore · **File**: `p2_distinta.py`

## Dati

Copia questa lista all'inizio del file. È una lista di dizionari: ogni dizionario è una riga di distinta.

```python
DISTINTA = [
    {"codice": "MEC-104520", "descrizione": "Albero uscita", "qta": 1, "prezzo": 38.50, "fornitore": "Fornitore Alfa"},
    {"codice": "MEC-104533", "descrizione": "Ruota dentata", "qta": 1, "prezzo": 112.00, "fornitore": "Fornitore Alfa"},
    {"codice": "COM-200207", "descrizione": "Anello elastico", "qta": 2, "prezzo": 0.35, "fornitore": "Fornitore Beta"},
    {"codice": "MEC-104540", "descrizione": "Carcassa", "qta": 1, "prezzo": 185.00, "fornitore": "Fornitore Epsilon"},
    {"codice": "COM-200301", "descrizione": "Vite TCEI M8x25", "qta": 12, "prezzo": 0.18, "fornitore": "Fornitore Beta"},
    {"codice": "COM-200315", "descrizione": "Rondella M8", "qta": 12, "prezzo": 0.04, "fornitore": "Fornitore Beta"},
]
```

## Cosa deve fare

1. **Tabella allineata**: codice, descrizione, quantità, prezzo unitario e totale riga, in colonne. Usa le f-string con larghezza, per esempio `f"{testo:<20}"` e `f"{numero:>8.2f}"`.
2. **Totale per un gruppo**: somma di quantità × prezzo.
3. **Numero di gruppi**: chiedi `Quanti gruppi produci? ` e ripeti la domanda finché l'utente non scrive un intero positivo. Usa un ciclo `while` e i metodi delle stringhe, per esempio `.isdigit()`: le eccezioni arrivano nella settimana 3. Poi stampa il costo totale del lotto.
4. **Costo per fornitore**: costruisci un dizionario `{fornitore: costo}` con un ciclo e stampalo.

## Controlla i tuoi risultati

- Totale per un gruppo: **338.84**
- Con 50 gruppi: **16942.00**
- Per fornitore (un gruppo): Fornitore Alfa 150.50, Fornitore Beta 3.34, Fornitore Epsilon 185.00
- Input `-3`, `abc`, `0` e riga vuota devono far ripetere la domanda.

## Bonus

Ordina la stampa per fornitore dal più costoso al meno costoso (cerca `sorted` con `key=` nella documentazione).

## Domande per la revisione

- Che differenza c'è tra `for riga in DISTINTA` e `for i in range(len(DISTINTA))`? Quale preferisci qui e perché?
- Perché `.isdigit()` da sola non basta a escludere lo `0`?
