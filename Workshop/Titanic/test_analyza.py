# Testy funkcí z analyza.py.
#
# Spouštěj je v panelu Testing (ikona baňky vlevo) nebo v terminálu
# příkazem: python -m pytest
#
# V prvních krocích najdeš v zadání připravené testy. Zkopíruj je na konec
# tohohle souboru a piš kód v analyza.py, dokud nebudou zelené.
# V dalších krocích sem píšeš testy vlastní.

import analyza


def test_subor_s_datami_existuje():
    # Tento test prejde hneď. Ak je zelený, testy ti funguj.
    assert analyza.SUBOR.exists()

#KROK 1:
def test_pocet_pasazierov():
    pasazieri = analyza.nacitaj_pasazierov(analyza.SUBOR)
    assert len(pasazieri) == 891

def test_kazdy_pasazier_ma_dvanast_stlpcov():
    pasazieri = analyza.nacitaj_pasazierov(analyza.SUBOR)
    assert len(pasazieri[0]) == 12

def test_meno_prveho_pasaziera():
    pasazieri = analyza.nacitaj_pasazierov(analyza.SUBOR)
    assert pasazieri[0]["Name"] == "Braund, Mr. Owen Harris"

#Po spustení v paneli Testing budú funkcie červené a v hláške bude vypísané:
# "AttributeError: module 'analyza' has no attribute 'nacitaj_pasazierov'., pretože testy popisujú funkciu, ktorá 
#  ešte neexistuje. Napíš ju tak, aby testy boli zelené."

#KROK 2:
def test_cislo():
    assert analyza.je_cislo("22") == 22

def test_prazdny_text():
    assert analyza.je_cislo("") is None

def test_uprav_hodnoty_pre_pasaziera():
    riadok = {"Survived": "1", "Pclass": "3", "SibSp": "1", "Parch": "0", "Fare": "7.25", "Age": ""}
    pasazer = analyza.uprav_hodnoty_pre_pasaziera(riadok)
    assert pasazer["Survived"] == 1
    assert pasazer["Fare"] == 7.25
    assert pasazer["Age"] is None
