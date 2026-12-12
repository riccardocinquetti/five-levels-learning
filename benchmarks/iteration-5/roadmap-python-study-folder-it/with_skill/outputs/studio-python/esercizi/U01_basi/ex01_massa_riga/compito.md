# U01 · Esercizio 01: massa di una riga di distinta base

**Unità:** U01 Basi (Automate the Boring Stuff, 3ª ed., cap. 1) · **Tempo indicativo:** 20–30 minuti

## Il problema
In una distinta base ogni riga ha una **quantità** e una **massa unitaria** in kg.
Ti serve la massa totale della riga, arrotondata a **3 decimali** (i grammi).

## Cosa devi fare
1. In questa cartella crea un file `soluzione.py`.
2. Dentro scrivi una funzione `massa_riga(quantita, massa_unitaria_kg)` che **restituisce** (`return`)
   la massa totale della riga in kg, arrotondata a 3 decimali con la funzione integrata `round()`.

Esempio:

| Chiamata | Risultato atteso |
|---|---|
| `massa_riga(4, 0.25)` | `1.0` |
| `massa_riga(3, 1.23456)` | `3.704` |

## La forma di una funzione (su un problema diverso)
Le funzioni le vedremo bene in U04. Per ora basta questa forma, mostrata su un altro calcolo:

```python
def area_rettangolo(base_mm, altezza_mm):
    return base_mm * altezza_mm
```

`def` dà il nome, tra parentesi ci sono gli ingressi, `return` consegna il risultato a chi ha chiamato la funzione.
Assomiglia a una formula di Excel con un nome. **Dove l'analogia non regge:** una cella con formula si ricalcola da sola quando cambiano gli ingressi, una funzione Python fa il conto solo quando la chiami.

## Come verifichi
Apri il terminale **in questa cartella** e lancia:

```
python -m pytest -v
```

- **Prima di scrivere il codice** lancia i test una volta. Vedrai un errore `ModuleNotFoundError: No module named 'soluzione'`: è normale, il test ti sta dicendo che cosa manca. Leggi sempre l'errore partendo dall'ultima riga.
- Quando la soluzione è giusta, vedrai `5 passed`.
- Non modificare `test_soluzione.py`: è la specifica che la tua soluzione deve rispettare.

## Quando è finito
Quando i test passano **e** sai spiegare al tutor, riga per riga, che cosa fa il tuo codice e perché serve `round()`.
