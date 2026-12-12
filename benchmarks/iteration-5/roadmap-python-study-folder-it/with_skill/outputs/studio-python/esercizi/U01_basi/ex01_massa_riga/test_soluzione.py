# Test dell'esercizio U01 / ex01: massa di una riga di distinta base.
# Lancia i test da QUESTA cartella con:   python -m pytest -v
# Non modificare questo file: e' la specifica che soluzione.py deve rispettare.

from soluzione import massa_riga


def test_esempio_del_compito():
    assert massa_riga(4, 0.25) == 1.0


def test_arrotonda_a_tre_decimali():
    # 3 x 1,23456 kg = 3,70368 kg  ->  3,704 kg
    assert massa_riga(3, 1.23456) == 3.704


def test_viti_piccole():
    # 12 x 0,0125 kg: senza arrotondamento Python darebbe 0.15000000000000002
    assert massa_riga(12, 0.0125) == 0.15


def test_quantita_zero():
    assert massa_riga(0, 3.2) == 0


def test_restituisce_un_numero():
    risultato = massa_riga(2, 1.5)
    assert risultato is not None, "la funzione deve RESTITUIRE il valore con return, non stamparlo con print"
    assert risultato == 3.0
