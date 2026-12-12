# P8. La distinta multilivello come oggetto

**Dopo**: CS50P settimana 8 (Object-Oriented Programming) · **Tempo**: circa 2 ore · **File**: `p8_distinta.py`

## Il problema vero

In una distinta multilivello la quantità scritta su una riga è **per un pezzo del padre**. Se il sottogruppo albero uscita servisse 2 volte, servirebbero 4 cuscinetti 6206, non 2. Excel questo non lo fa da solo: Python sì.

La colonna `Livello` indica la gerarchia: una riga di livello 2 appartiene all'ultima riga di livello 1 che la precede. Una riga è una **foglia** (un pezzo da comprare o produrre) se la riga successiva non ha un livello maggiore.

## Cosa deve fare

1. Una classe `Riga` con gli attributi utili (livello, codice, descrizione, quantità, prezzo, valuta, massa) e un `__str__` leggibile.
2. Una classe `Distinta` con:
   - un metodo di classe `da_excel(percorso)` che legge `../dati/distinta_base_esempio.xlsx` e restituisce una `Distinta` (riusa la lettura di P6);
   - `quantita_esplose(n_gruppi=1)`: un dizionario `{codice: quantità totale}` **solo per le foglie**, con le quantità moltiplicate lungo la gerarchia;
   - `massa_totale(n_gruppi=1)` e `costo_totale(cambi, n_gruppi=1)`;
   - `__len__`, che restituisce il numero di righe.
3. Un `main()` che stampa quantità esplose, massa e costo per 1 e per 50 gruppi.

Indizio di metodo, non di codice: scorri le righe in ordine e tieni a mente "il moltiplicatore attuale per ogni livello". Pensaci su carta con la distinta davanti prima di scrivere.

## Controlla i tuoi risultati (cambi fissi USD 0.92, CHF 1.08)

| Caso | Foglie | Massa | Costo |
|---|---|---|---|
| 1 gruppo | 17 | 17,443 kg | 482,67 EUR (l'olio senza prezzo è escluso dal costo, non dalla massa) |
| 50 gruppi | 17 | | `COM-200301` (viti): 600 pz · `COM-200118` (cuscinetti 6206): 100 pz |
| 1 gruppo, ma con quantità 2 su `ASS-100010` (cambiala nel codice, non nel file) | 17 | 21,407 kg | 648,78 EUR, e `COM-200118` = 4 |

## Domande per la revisione

- Perché `da_excel` è un metodo di classe e non una funzione normale?
- Se domani la distinta arriva da un CSV, cosa cambi? Solo una cosa, idealmente.
- Questa classe ti servirà nel progetto finale? (Se sì, ricorda: lì il codice lo riscrivi tu da zero, vedi `../05-cs50-e-ia.md`.)
