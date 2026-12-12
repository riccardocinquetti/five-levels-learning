# Test dell'esercizio U01 / ex02: numeri in formato italiano scritti come testo.
# Lancia i test da QUESTA cartella con:   python -m pytest -v
# Non modificare questo file: e' la specifica che soluzione.py deve rispettare.

from soluzione import numero_da_testo


def test_virgola_decimale():
    assert numero_da_testo("0,250") == 0.25


def test_intero_scritto_come_testo():
    assert numero_da_testo("12") == 12.0


def test_restituisce_un_float():
    risultato = numero_da_testo("12")
    assert isinstance(risultato, float), "la funzione deve restituire un float, non una stringa o un int"


def test_separatore_delle_migliaia():
    # il punto separa le migliaia, la virgola i decimali
    assert numero_da_testo("1.250,75") == 1250.75


def test_spazi_attorno_al_numero():
    # dalle celle Excel arrivano spesso spazi in piu'
    assert numero_da_testo(" 3,5 ") == 3.5
