# U01 · Esercizio 02: numeri "all'italiana" scritti come testo

**Unità:** U01 Basi (Automate the Boring Stuff, 3ª ed., cap. 1: `float()`, `int()`, `str()`) · **Tempo indicativo:** 30–40 minuti

## Il problema
Quando esporti una distinta da Excel in italiano, i numeri arrivano come **testo** e con la **virgola decimale**:
`"0,250"`, `"1.250,75"` (il punto separa le migliaia). Python vuole il punto come separatore decimale:
`float("0,250")` si ferma con un `ValueError`. Provalo nella console di Python prima di cominciare.

## Cosa devi fare
1. In questa cartella crea un file `soluzione.py`.
2. Scrivi una funzione `numero_da_testo(testo)` che riceve una stringa con un numero in formato italiano
   e **restituisce** un `float`.

Esempi:

| Chiamata | Risultato atteso |
|---|---|
| `numero_da_testo("0,250")` | `0.25` |
| `numero_da_testo("12")` | `12.0` |
| `numero_da_testo("1.250,75")` | `1250.75` |

Il testo è sempre in formato italiano: virgola per i decimali, punto (facoltativo) per le migliaia.

## Un aiuto, non la soluzione
Ti serve un **metodo delle stringhe** che vedremo meglio in U08 (cap. 8). Prova prima a cercarlo da solo:
nella console di Python scrivi `help(str)` e cerca un metodo che *sostituisce* un pezzo di testo con un altro.
Poi chiediti: in che **ordine** devi fare le sostituzioni perché `"1.250,75"` diventi `1250.75`?

## Come verifichi
Dal terminale, **in questa cartella**:

```
python -m pytest -v
```

Quando la soluzione è giusta, vedrai `5 passed`. Non modificare `test_soluzione.py`.

## Quando è finito
Quando i test passano **e** sai spiegare al tutor perché l'ordine delle sostituzioni conta, con un esempio che va storto nell'ordine sbagliato.
