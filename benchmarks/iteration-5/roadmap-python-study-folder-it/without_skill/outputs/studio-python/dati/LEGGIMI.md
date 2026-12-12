# Dati di esercizio

**Tutto inventato**: codici, prezzi, masse e fornitori non corrispondono a niente di reale. Puoi usarli con me o con chiunque senza problemi di riservatezza.

È la distinta di un piccolo riduttore a due alberi (rapporto 48/16), su 3 livelli e 20 righe.

| File | Com'è fatto | Come lo produrrebbe Excel |
|---|---|---|
| `distinta_base_esempio.xlsx` | Foglio `Distinta` con numeri veri e celle vuote, foglio `Note` | Salvataggio normale |
| `distinta_base_esempio_ansi.csv` | Separatore `;`, virgola decimale, codifica Windows-1252 (cp1252) | "CSV (delimitato dal separatore di elenco)" su Windows in italiano |
| `distinta_base_esempio_utf8.csv` | Separatore `;`, virgola decimale, UTF-8 con BOM | "CSV UTF-8" |

Colonne: `Livello; Codice; Descrizione; Quantità; UM; Materiale; Fornitore; Prezzo unitario; Valuta; Massa unitaria kg; Rev`

- `Livello`: 0 è il gruppo finale, 1 i suoi componenti, 2 i componenti dei sottogruppi.
- Gli assiemi (`ASS-...`, fornitore `Interno`) non hanno prezzo né massa: si calcolano dai figli.
- Prezzi in EUR, USD e CHF.
- I file contengono **di proposito** qualche errore tipico delle distinte vere. Li scoprirai negli esercizi ponte: non cercarli adesso.

Non modificare questi file: se vuoi sperimentare, lavora su una copia.
