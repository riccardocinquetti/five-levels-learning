# Esempi

Output reali prodotti dalla skill nei test: una cartella per modalità. Ogni cartella contiene:
- `prompt.md`: la richiesta dell'utente;
- `response.md`: la risposta in chat;
- i file consegnati all'utente (roadmap, flashcard, mazzo Anki, calendario `.ics`);
- `notes.md`: le note di lavoro, cioè cosa è stato verificato e come, e cosa resta incerto.

Le richieste erano a turno singolo, quindi la skill non poteva fare domande e ha incluso un'autovalutazione.

| Esempio | Modalità | Lingua | Voto | Imprecisioni note (dai valutatori) |
|---|---|---|---|---|
| [01-spiega-crittografia](01-spiega-crittografia/) | Spiega | IT | 12/12 | L5 densa di nomi e date; teorema di Eulero enunciato senza la sua condizione (minore) |
| [02-colloca-rivoluzione-francese](02-colloca-rivoluzione-francese/) | Colloca + piano | IT | 12/13 | La domanda 7 dell'autovalutazione è etichettata L4, ma la mappa mette quel contenuto a L3; in chat il ponte L2→L3 è riassunto in 185 parole invece di una riga |
| [03-roadmap-chitarra-jazz](03-roadmap-chitarra-jazz/) | Roadmap | IT | 14/14 | La tabella settimanale nel file mette sessioni in giorni festivi che il calendario lascia liberi; le domande di autovalutazione sono ripetute nel file |
| [04-roadmap-interpretability-en](04-roadmap-interpretability-en/) | Roadmap | EN | 12/13 | In chat i ponti successivi occupano 539 parole invece di una riga ciascuno; un titolo dice "verified" sopra voci citate a memoria |

Le imprecisioni elencate hanno portato alle ultime regole di SKILL.md (vedi [CHANGELOG](../CHANGELOG.md)). Gli esempi restano come sono stati prodotti, senza ritocchi.

**Cosa i valutatori hanno ricontrollato, senza trovare errori:**
- le tablature e le posizioni degli accordi;
- i conti RSA;
- una ventina di fatti storici;
- l'esistenza di ogni risorsa verificata con ricerca web.

Nessuna risorsa inventata.

I link sono stati verificati tramite ricerca web, non aperti uno per uno: l'ambiente di test bloccava le connessioni dirette. Per controllarli dal tuo computer:

```bash
python five-levels-learning/scripts/check_links.py examples/*/response.md
```
