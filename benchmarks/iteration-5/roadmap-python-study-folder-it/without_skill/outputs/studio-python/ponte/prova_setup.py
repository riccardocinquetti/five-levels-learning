"""Verifica dell'ambiente per gli esercizi ponte.

Lancialo dalla cartella ponte con:
    .venv\\Scripts\\python prova_setup.py

Non serve capirlo adesso: a fine marzo saprai scrivere da solo ogni riga.
"""

import importlib
import sys
from pathlib import Path

ok = True

print("Python", sys.version.split()[0])
if sys.version_info < (3, 11):
    print("  ATTENZIONE: serve Python 3.11 o più recente (pandas lo richiede).")
    ok = False

for nome in ["requests", "openpyxl", "pandas", "pytest"]:
    try:
        modulo = importlib.import_module(nome)
        print(f"  {nome:<9} {getattr(modulo, '__version__', '?')}")
    except ImportError:
        print(f"  {nome:<9} MANCANTE: installalo con .venv\\Scripts\\python -m pip install {nome}")
        ok = False

cartella_dati = Path(__file__).resolve().parent.parent / "dati"
for file in ["distinta_base_esempio.xlsx", "distinta_base_esempio_ansi.csv", "distinta_base_esempio_utf8.csv"]:
    if (cartella_dati / file).exists():
        print(f"  trovato dati/{file}")
    else:
        print(f"  MANCANTE dati/{file}: la cartella dati deve stare accanto a ponte")
        ok = False

try:
    import requests
except ImportError:
    print("  prova API saltata: prima installa requests")
else:
    try:
        risposta = requests.get("https://api.frankfurter.dev/v2/rate/eur/usd", timeout=10)
        print(f"  API cambi raggiungibile (HTTP {risposta.status_code})")
    except requests.RequestException as errore:  # in rete aziendale un proxy può bloccarla
        print(f"  API cambi NON raggiungibile: {errore}")
        print("  Se sei in rete aziendale, riprova da casa o chiedi all'IT del proxy.")
        ok = False

print("Tutto pronto." if ok else "Qualcosa manca: leggi i messaggi sopra.")
