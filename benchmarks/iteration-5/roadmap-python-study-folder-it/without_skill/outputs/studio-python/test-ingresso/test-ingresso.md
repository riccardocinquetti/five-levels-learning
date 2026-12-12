# Test d'ingresso (circa 75 minuti)

Serve a misurare due cose separate: quanto **leggi** (parti A e B) e quanto **scrivi** (parte C). Non è un esame: un risultato basso è un'informazione utile quanto uno alto.

**Regole**: niente IA e niente ricerche su internet. Puoi usare solo la documentazione ufficiale (https://docs.python.org/3/) nella parte C. Cronometrati.

---

## Parte A: prevedi l'output (15 minuti)

Per ogni frammento scrivi **esattamente** cosa stampa, senza eseguirlo. Scrivi le risposte in fondo a questo file o su un foglio.

**A1**
```python
codice = "MEC-104520"
rev = "B"
print(codice + "_rev" + rev)
print(len(codice))
```

**A2**
```python
quantita = 10
if quantita > 10:
    print("lotto grande")
elif quantita > 5:
    print("lotto medio")
else:
    print("lotto piccolo")
```

**A3**
```python
totale = 0
for q in [2, 4, 6]:
    totale = totale + q * 2
print(totale)
```

**A4**
```python
pezzi = {"vite M8": 12, "rondella": 12, "dado": 4}
for nome, qta in pezzi.items():
    if qta >= 12:
        print(nome)
```

**A5**
```python
def costo(qta, prezzo):
    print(qta * prezzo)

risultato = costo(3, 2.5)
print(risultato)
```

**A6**
```python
righe = ["MEC-1;2", "COM-7;10", "MEC-3;1"]
tot = 0
for r in righe:
    codice, q = r.split(";")
    if codice.startswith("MEC"):
        tot += int(q)
print(tot)
```

**A7**
```python
valori = [3, 1, 2]
valori.sort()
copia = valori
copia.append(9)
print(valori)
```

---

## Parte B: trova l'errore (10 minuti)

Per ognuno: cosa succede quando gira, perché, e come lo correggeresti.

**B1** (l'utente scrive `4`)
```python
quantita = input("Quantità: ")
prezzo = 2.5
print("Totale:", quantita * prezzo)
```

**B2** (dovrebbe restituire la somma di tutte le quantità)
```python
def somma_quantita(righe):
    totale = 0
    for r in righe:
        totale += r["qta"]
        return totale

print(somma_quantita([{"qta": 2}, {"qta": 5}, {"qta": 1}]))
```

**B3** (il prezzo arriva da un CSV salvato da Excel in italiano)
```python
prezzo = float("12,50")
print(prezzo * 4)
```

Non correggerti ancora: la correzione contiene indizi utili per la parte C.

---

## Parte C: scrivi da zero (massimo 15 minuti per esercizio)

Crea i file in questa cartella (`c1.py`, `c2.py`, `c3.py`) e lanciali con `python c1.py`. Se dopo 15 minuti non funziona, fermati e lascia il file com'è: lo guardiamo insieme. **Non c'è correzione scritta di proposito**: me li porti alla prima sessione.

**C1. Totale riga d'ordine.** Il programma chiede la quantità e il prezzo unitario. Se la quantità è almeno 100 applica uno sconto del 10%. Stampa il totale con 2 decimali.
```
Quantità: 120
Prezzo unitario: 1.5
Totale: 162.00 (sconto 10% applicato)
```

**C2. Riga più costosa.** Parti da questa lista, che copi nel file così com'è:
```python
righe = [
    ("MEC-104520", 1, 38.50),
    ("COM-200118", 2, 6.80),
    ("COM-200301", 12, 0.18),
    ("MEC-104540", 1, 185.00),
]
```
Ogni tupla è (codice, quantità, prezzo unitario). Stampa il costo totale della lista (somma di quantità × prezzo) e il codice della riga con il costo più alto.

**C3. (difficile, va bene non riuscirci)** Leggi il file `../dati/distinta_base_esempio_utf8.csv` (separatore `;`) e stampa quante righe di dati contiene, esclusa l'intestazione, e quante hanno come fornitore `Fornitore Beta`.

---

## Correzione di A e B

Solo adesso apri `correzione-parti-A-B.md`. In A vale un punto ogni risposta esatta in ogni dettaglio (maiuscole, spazi, righe). In B vale un punto ogni errore di cui hai capito sia la causa sia la correzione.

---

## Parte D: autovalutazione (5 minuti)

Da 1 (per niente) a 5 (senza esitazioni):

| Affermazione | Voto |
|---|---|
| So spiegare la differenza tra `print` e `return` | |
| So quando un valore è testo e quando è numero, e come convertirlo | |
| Davanti a un messaggio d'errore so trovare la riga e il motivo | |
| So scrivere un ciclo `for` senza guardare un esempio | |
| So cos'è un dizionario e quando usarlo | |

## Come leggere il risultato

| Risultato | Cosa significa | Cosa cambia nel piano |
|---|---|---|
| A almeno 6/7, B almeno 2/3, C1 e C2 non finiti | **Livello 1 confermato**: leggi bene, scrivere è la lacuna | Niente, il piano è fatto per questo caso |
| A almeno 6/7, B 3/3, C1 e C2 finiti in tempo | Sei a cavallo tra 1 e 2 | Le settimane CS50P 0-2 andranno più veloci: il tempo risparmiato va in riserva, non in nuovi argomenti |
| A 4/7 o meno | La lettura è più fragile di quanto pensavi: succede spesso con il codice scritto dall'IA | Guarda sempre anche gli "shorts" di CS50P, i video brevi di approfondimento, e fai P1-P3 con cura |
| C3 riuscito | Ottimo segnale | Nessuna modifica: CSV e file li rifai in modo rigoroso nella settimana 6 |

Segna i punteggi in `../04-progressi.md`.
