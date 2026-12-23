# Titanic – ANALÝZA

# Sem zapíšeme funkcie, ktoré niečo spočítajú a vrátia výsledok (return).
# Nepatrí sem žiaden input() ani print(), tie zapíšeme do zprava.py.
# Vďaka tomu pôjdu funkcie z tohto súboru testovať.

# Začína sa KROKOM 1: cviceni/01_nacteni.md

import csv
from pathlib import Path

# Zložka, v ktorej leží tento súbor a cesta k dátam v nej.
# Vďaka tomu program dáta nájde, bez ohľadu na to, odkiaľ ho spustíme.
ZLOZKA = Path(__file__).parent
SUBOR = ZLOZKA / "Titanic-Dataset.csv"

#KROK 1
#zoznam slovníkov, jeden slovník na každý riadok súboru
def nacitaj_pasazierov(subor):
    with open(subor, encoding="utf-8") as f:
        riadky = list(csv.DictReader(f))
    return riadky
