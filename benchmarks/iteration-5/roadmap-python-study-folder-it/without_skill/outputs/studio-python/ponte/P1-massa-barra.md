# P1. Massa di una barra tonda

**Dopo**: CS50P settimana 1 (Conditionals) · **Tempo**: circa 1 ora · **File**: `p1_massa_barra.py`

## Cosa deve fare

Il programma chiede materiale, diametro e lunghezza in mm, poi stampa la massa in kg con 3 decimali.

```
Materiale: Acciaio
Diametro (mm): 30
Lunghezza (mm): 250
Massa: 1.387 kg
```

Densità da usare (kg/m³): acciaio 7850, alluminio 2700, ottone 8500.

## Requisiti

1. Almeno tre funzioni: `main()`, `densita(materiale)`, che restituisce la densità oppure `None` se il materiale non è previsto, e `massa_barra(diametro_mm, lunghezza_mm, densita)`, che **restituisce** i kg (non li stampa).
2. Il materiale va accettato anche con maiuscole o spazi in più: `"  ACCIAIO "` vale come `acciaio`.
3. Materiale sconosciuto: stampa `Materiale non previsto: titanio` e termina senza calcolare.
4. Attenzione alle unità: mm³ → m³ significa dividere per 10⁹.

## Controlla i tuoi risultati

| Materiale | Ø (mm) | L (mm) | Massa |
|---|---|---|---|
| acciaio | 30 | 250 | 1.387 kg |
| alluminio | 30 | 250 | 0.477 kg |
| ottone | 30 | 250 | 1.502 kg |

## Bonus

Aggiungi il tubo: se il diametro interno è maggiore di 0, sottrai il foro. Tubo in acciaio Ø40/Ø30 lungo 1000 mm: 4.316 kg.

## Domande per la revisione

- Perché `massa_barra` deve restituire il valore invece di stamparlo? (Ripensa alla domanda A5 del test d'ingresso.)
- Dove useresti `massa_barra` in un programma più grande?
