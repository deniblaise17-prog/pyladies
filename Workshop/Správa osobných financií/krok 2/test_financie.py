# Testy pre správcu financí.

# Spúšťajú sa v paneli Testing (ikona baňky vlevo) nebo v terminále príkazom: python -m pytest

# Ke každému kroku sú v zadaní pripravené testy. Skopíruj ich na koniec tohto súboru. Kód zapisuj vo finance.py, pokým nebudú zelené.
# Píš sem aj vlastné testy.

import financie


def ukazka():
    # Malá sada transakcí na testovanie. Každý test si zavolá ukazka() a dostane vlastny čerstvý zoznam, takže si testy navzájom nič nezmenia.
    return [
        {'dátum': '2026-10-28', 'typ': 'výdaj',  'čiastka': 300,  'kategória': 'jedlo',   'popis': 'pizza'   },
        {'dátum': '2026-11-01', 'typ': 'príjem', 'čiastka': 1000, 'kategória': 'vyplata', 'popis': 'brigáda' },
        {'dátum': '2026-11-03', 'typ': 'výdaj',  'čiastka': 200,  'kategória': 'jedlo',   'popis': 'oběd'    },
        {'dátum': '2026-11-05', 'typ': 'výdaj',  'čiastka': 150,  'kategória': 'doprava', 'popis': 'jízdenky'},
        {'dátum': '2026-11-09', 'typ': 'výdaj',  'čiastka': 250,  'kategória': 'jedlo',   'popis': 'nákup'   },
    ]


def test_ukazka_ma_pat_transakcii():
    # Tento test prejde ihneď. Ak je zelený, testy fungujú.
    assert len(ukazka()) == 5

def test_celkovy_prijem():
    assert financie.celkovy_prijem(ukazka()) == 1000 #tieto výsledky odkazujú na funkciu ukazka()

def test_celkovy_vydaj():
    assert financie.celkovy_vydaj(ukazka()) == 900

def test_zostatek():
    assert financie.zostatek(ukazka()) == 100

def test_zostatok_bez_transakcii():
    assert financie.zostatek([]) == 0
    
#Vlastný test
def vlastny_test():
    # Moje testovacie dáta. Každý test si zavolá ukazka() a dostane vlastny čerstvý zoznam, takže si testy navzájom nič nezmenia.
    return [
        {'dátum': '2026-11-27', 'typ': 'výdaj',  'čiastka': 300,  'kategória': 'zábava',   'popis': 'oblečenie'          },
        {'dátum': '2026-11-27', 'typ': 'výdaj',  'čiastka': 170,  'kategória': 'ostatné',  'popis': 'žuvací tabak'       },
        {'dátum': '2026-11-27', 'typ': 'výdaj',  'čiastka': 180,  'kategória': 'ostatné',   'popis': 'poplatok za pranie'},
    ]

def test_celkovy_vydaj():
    assert financie.celkovy_vydaj(vlastny_test()) == 900

def test_zostatek():
    assert financie.zostatek() == 100

def test_zostatek():
    assert financie.zostatek(vlastny_test()) == 100