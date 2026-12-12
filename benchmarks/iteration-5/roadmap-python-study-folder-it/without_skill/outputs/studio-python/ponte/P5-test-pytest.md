# P5. Test automatici con pytest

**Dopo**: CS50P settimana 5 (Unit Tests) · **Tempo**: circa 1 ora · **File**: `numeri.py`, `test_numeri.py`

## Il contesto

`numero_it` (P3) finirà in ogni tuo script che legge file di Excel. Se un giorno la modifichi e la rompi, devi accorgertene subito, non quando un report esce con prezzi sbagliati.

## Cosa deve fare

1. Sposta `numero_it` in un file `numeri.py`, senza `main` o con `main` protetto da `if __name__ == "__main__":`.
2. Crea `test_numeri.py` con almeno 5 funzioni di test, ciascuna su un gruppo di casi:
   - `test_interi`
   - `test_virgola_decimale`
   - `test_migliaia`
   - `test_spazi`
   - `test_errori`: usa `with pytest.raises(ValueError):`
3. Usa almeno tutti i casi della tabella di P3, più quello della trappola `"12.50"` con la regola che hai deciso tu.
4. Lancia i test:
   ```
   .venv\Scripts\python -m pytest
   ```

## Il passo che quasi tutti saltano

Rompi apposta la funzione (per esempio togli lo `strip`), rilancia i test e controlla che **almeno un test fallisca**. Poi rimettila a posto. Un test che non hai mai visto fallire non sai se ti protegge davvero.

## Bonus

Testa anche `converti(importo, tasso)` di P4, senza rete. Attento ai decimali: `0.1 + 0.2 == 0.3` è falso in Python. Cerca `pytest.approx`.

## Domande per la revisione

- Perché `numeri.py` non deve eseguire niente quando viene importato?
- Quale caso limite ti è venuto in mente solo scrivendo i test?
