# Piano di studio: dicembre 2026 - giugno 2027 (poi fase 2)

## I numeri da cui parte il piano

- **CS50P** ha 10 settimane di contenuti (0-9), 9 problem set (la settimana 9 non ne ha) e un progetto finale. Le lezioni durano in tutto circa 16 ore di video.
- CS50 stima **10-20 ore per ogni problem set**. Con 6 ore a settimana, una "settimana CS50P" ti prende in media 2-3 settimane di calendario. È normale: CS50P non è un corso da 10 settimane per chi ci mette 6 ore a settimana.
- **Scadenza ufficiale** del corso: 30 giugno 2027, 23:59 UTC (l'1:59 del 1° luglio, ora italiana). Il lavoro consegnato vale per il certificato solo se è tutto dentro questa scadenza. Lo staff può prorogarla di 6 o 12 mesi, e il lavoro si conserva se hai consegnato almeno un esercizio nel periodo in corso, ma la proroga non è garantita. Il piano quindi chiude il 6 giugno e lascia 3 settimane di margine.
- **Totale previsto**: 25 settimane per circa 150 ore, più 3 settimane di riserva.

## La settimana tipo (6 ore)

Tre sessioni da 2 ore, per esempio martedì e giovedì sera più sabato mattina. Se preferisci, quattro da 1,5 ore.

| Sessione | Cosa fai |
|---|---|
| **Lezione** (nelle settimane che la prevedono) | Guardi la lezione con cs50.dev aperto accanto: metti in pausa, prevedi cosa stampa l'esempio, riscrivilo a mano, poi lancialo. A fine lezione scrivi 5 righe di appunti con parole tue in `cs50p/`. |
| **Pratica** | Problem set. Regola dei 25 minuti: se sei bloccato da 25 minuti, rileggi la consegna, aggiungi dei `print` per vedere i valori, poi chiedi al CS50 Duck. |
| **Ponte** (circa 1-1,5 ore nelle settimane indicate) | Esercizio in `ponte/` sui dati di distinta, con me come tutor. |
| **Chiusura** (5 minuti, sempre) | Aggiorni `04-progressi.md`. |

Una regola valida per tutto il corso: **scrivi tu ogni carattere**. Niente copia-incolla dal video, niente codice generato. È lì che il livello 1 diventa livello 2.

## Calendario

"L" = lezione della settimana CS50P, "PS" = problem set, "P" = esercizio ponte.

| Sett. | Date | CS50P | Ponte e altro |
|---|---|---|---|
| 1 | 14-20 dic 2026 | Setup (`02-setup.md`) + **L0** Functions, Variables | Test d'ingresso (75 min) |
| 2 | 21-27 dic | **PS0** (5 problemi): consegnalo entro il 27 | Settimana di Natale: se salta, recuperi nella 3 |
| 3 | 28 dic - 3 gen 2027 | **L1** Conditionals + inizio **PS1** | |
| 4 | 4-10 gen | Fine **PS1** | **P1** massa di una barra |
| 5 | 11-17 gen | **L2** Loops + inizio **PS2** | |
| 6 | 18-24 gen | Fine **PS2** | **P2** totali di una distinta in memoria |
| 7 | 25-31 gen | **L3** Exceptions + inizio **PS3** | |
| 8 | 1-7 feb | Fine **PS3** | **P3** numeri all'italiana + **CHECKPOINT A** |
| 9 | 8-14 feb | **L4** Libraries + **PS4** (6 problemi) | |
| 10 | 15-21 feb | **PS4** | |
| 11 | 22-28 feb | Fine **PS4** | **P4** cambio valuta da API |
| 12 | 1-7 mar | **L5** Unit Tests + **PS5** | |
| 13 | 8-14 mar | Fine **PS5** | **P5** test con pytest |
| 14 | 15-21 mar | **L6** File I/O + **PS6** | |
| 15 | 22-28 mar | **PS6** | Pasqua il 28 |
| 16 | 29 mar - 4 apr | Fine **PS6** | **P6** report da CSV ed Excel + **CHECKPOINT B** |
| 17 | 5-11 apr | **L7** Regular Expressions + **PS7** | Di solito la settimana CS50P più dura: le diamo 3 settimane di calendario |
| 18 | 12-18 apr | **PS7** | |
| 19 | 19-25 apr | Fine **PS7** | **P7** codici articolo con le regex |
| 20 | 26 apr - 2 mag | **L8** Object-Oriented Programming + **PS8** | |
| 21 | 3-9 mag | Fine **PS8** | **P8** la distinta come oggetto |
| 22 | 10-16 mag | **L9** Et Cetera (niente problem set) | Proposta del progetto finale + **CHECKPOINT C** |
| 23 | 17-23 mag | Progetto finale: struttura e funzioni principali | |
| 24 | 24-30 mag | Progetto finale: test e rifinitura | |
| 25 | 31 mag - 6 giu | README, video di 3 minuti, consegna | **TRAGUARDO**: certificato CS50P |
| 26-28 | 7-27 giu | Riserva | Se sei in pari: inizia la fase 2 |

## Checkpoint

Ogni checkpoint ha due parti: le consegne (verificabili sul Gradebook) e una **prova senza rete** che ti preparo io in sessione: niente IA, niente appunti, solo la documentazione ufficiale di Python.

| Checkpoint | Data | Consegne | Prova senza rete | Esito |
|---|---|---|---|---|
| **A** | 7 feb 2027 | PS0-PS3 superati (almeno 70% su ogni problema) | Uno script nuovo in 30 minuti: input, ciclo, condizioni, funzione, `try/except` | Livello 2 raggiunto |
| **B** | 4 apr 2027 | PS0-PS6 superati, P4 e P6 fatti | In 45 minuti: leggi un CSV, aggrega per una colonna, scrivi un CSV di report | Livello 2 consolidato, le basi del livello 3 ci sono |
| **C** | 16 mag 2027 | PS0-PS8 superati | Proposta del progetto confrontata con i requisiti (vedi `progetto-finale/proposta.md`) | Si parte col progetto |
| **Finale** | 6 giu 2027 (al massimo 30 giu) | Progetto consegnato | Spieghi a voce, in 5 minuti, ogni funzione del progetto | Livello 3 |

## Se resti indietro

Misura il ritardo ai checkpoint, non ogni giorno.

- **Fino a 1 settimana**: nessuna modifica, la riserva serve a questo.
- **2 settimane o più al checkpoint A o B**:
  1. gli esercizi ponte del blocco successivo diventano facoltativi, tranne P4 e P6, che puoi spostare a dopo il progetto finale;
  2. se puoi, per 3-4 settimane passa a 7-8 ore;
  3. **non saltare mai le lezioni o i problem set**: per il certificato servono tutti.
- **PS8 non consegnato entro il 23 maggio**: riduci il progetto finale al minimo richiesto (`main` più 3 funzioni testate, README, video) e tieni le idee extra per la fase 2.
- **Al 1° giugno manca più di un problem set oltre al progetto**: il certificato entro il 30 giugno è a rischio. Controlla nelle FAQ del corso se la scadenza è stata prorogata. In ogni caso l'obiettivo vero, scrivere Python da solo, non dipende dal certificato.

## Fase 2: da luglio 2027 (circa 10 settimane, stesso ritmo)

Obiettivo: livello 4, cioè strumenti veri che usano anche i colleghi. Ti preparo il dettaglio settimanale al checkpoint finale, partendo da dove sarai arrivato. Le direzioni sono queste:

1. **pandas per i report**: raggruppamenti, tabelle pivot e **confronto tra due revisioni di distinta** (cosa è cambiato tra rev. C e rev. D).
2. **Excel come prodotto finito** con openpyxl: formati, larghezze, filtri, formattazione condizionale, più fogli.
3. **API vere**: chiavi API tenute fuori dal codice (variabili d'ambiente), paginazione, limiti di chiamate, gestione degli errori di rete.
4. **Uno strumento per il tuo reparto**, con l'autorizzazione di IT e responsabile sui dati: git per le versioni, uno script lanciabile con doppio clic o dall'Utilità di pianificazione di Windows, un README per i colleghi.

Risorse principali per la fase 2: *Automate the Boring Stuff with Python* (3ª ed.), capitoli 14 (Excel) e 18 (CSV e JSON), e *Python for Data Analysis* (3ª ed.) per pandas. Link in `06-risorse.md`.
