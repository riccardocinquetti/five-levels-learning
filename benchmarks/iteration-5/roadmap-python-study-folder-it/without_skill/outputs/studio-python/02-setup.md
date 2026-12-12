# Setup (una volta sola, circa 2 ore)

Lavorerai in due posti:

- **cs50.dev** (VS Code nel browser, fornito da CS50): per lezioni e problem set. Non si installa niente, ed è lì che girano `check50` e `submit50`.
- **Il tuo PC**: per gli esercizi ponte sui dati di lavoro e, dopo CS50P, per le automazioni vere.

Se usi il PC aziendale, chiedi prima all'IT se puoi installare Python e VS Code. Se la risposta tarda, la parte 1 funziona da qualsiasi browser e la parte 2 puoi farla sul PC di casa.

---

## Parte 1: CS50P (circa 45 minuti)

1. **Account GitHub personale.** Crealo su github.com con la tua email personale, non quella aziendale. Il tuo avanzamento in CS50P è legato allo username GitHub: se lo cambi, o se l'account viene disattivato (per esempio quando cambi azienda), perdi i progressi.
2. Apri https://cs50.harvard.edu/python/ e vai su **Problem Set 0**. In testa alla pagina ci sono i passi di iscrizione: compila il modulo di iscrizione, apri il link d'invito al corso, accedi con GitHub, autorizza CS50, spunta la casella che dà accesso allo staff e clicca **Join course**.
3. Entra in https://cs50.dev con lo stesso account GitHub. Si apre VS Code nel browser: chiudi le schede di benvenuto e nel terminale scrivi `update50`. Se te lo chiede, clicca **Rebuild now**.
4. Entra in https://cs50.ai (stesso account): è il **CS50 Duck**, il tutor IA ammesso dal corso per i problem set.
5. Salva tra i preferiti il tuo **Gradebook**: https://cs50.me/cs50p. Ogni consegna superata compare lì dopo pochi minuti.
6. Certificato: quello gratuito di CS50 arriva se prendi almeno il 70% su **ogni** problema e sul progetto finale. Quello "verified" di edX è a pagamento e per il tuo obiettivo non serve.

Ogni problema si prova con `check50` e si consegna con `submit50`: lo "slug" da usare è scritto nella pagina di ciascun problema.

---

## Parte 2: Python sul tuo PC (circa 45 minuti)

### Installa Python

Su Windows il metodo attuale è il **Python install manager**. Scegli una delle tre strade:

- da https://www.python.org/downloads/ (file MSIX: doppio clic, poi Installa);
- dal Microsoft Store ("Python install manager");
- da PowerShell:
  ```
  winget install 9NQ7512CXL7T -e --accept-package-agreements --disable-interactivity
  ```

Poi apri un **nuovo** terminale e verifica:

```
python --version
```

Deve rispondere `Python 3.15.x` (a oggi la più recente è la 3.15.3 dell'8 dicembre 2026). `py list` ti mostra le versioni installate.

Nota utile per i tuoi file: dalla 3.15 Python legge e scrive i file di testo in UTF-8 se non specifichi niente. I CSV salvati da Excel in italiano spesso non sono in UTF-8. Ci torniamo nell'esercizio ponte P6: per ora ti basta sapere che indicheremo sempre la codifica.

### Installa VS Code

Da https://code.visualstudio.com, poi dalla barra Estensioni installa **Python** (editore: Microsoft).

### Prepara l'ambiente per gli esercizi ponte

Metti la cartella `studio-python` dove preferisci, per esempio in `Documenti`. Poi apri un terminale **dentro** `studio-python\ponte` e lancia:

```
py -m venv .venv
.venv\Scripts\python -m pip install requests openpyxl pandas pytest
.venv\Scripts\python prova_setup.py
```

- La prima riga crea un "ambiente virtuale": una copia di Python riservata a questi esercizi, così le librerie non si mescolano con altro.
- La seconda installa le quattro librerie che useremo.
- La terza verifica che tutto funzioni: deve chiudere con `Tutto pronto.`

In VS Code: **File > Apri cartella** e scegli `studio-python`. Poi Ctrl+Shift+P, **Python: Select Interpreter**, e scegli quello in `ponte\.venv`.

Se una libreria non si installasse sulla 3.15, installa la 3.14 (`py install 3.14`), ricrea l'ambiente con `py -V:3.14 -m venv .venv` e ripeti.

---

## Parte 3: abitudini (5 minuti)

- Tieni questa cartella in un posto con backup (per esempio OneDrive).
- Il codice dei problem set resta su cs50.dev: non copiarlo qui, così non lo leggo nemmeno per sbaglio quando apriamo la cartella, e non pubblicarlo online (vedi `05-cs50-e-ia.md`).
- Il codice degli esercizi ponte va in `ponte/`, un file per esercizio (`p1_massa_barra.py` e così via).
