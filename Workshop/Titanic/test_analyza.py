# Testy funkcí z analyza.py.
#
# Spouštěj je v panelu Testing (ikona baňky vlevo) nebo v terminálu
# příkazem: python -m pytest
#
# V prvních krocích najdeš v zadání připravené testy. Zkopíruj je na konec
# tohohle souboru a piš kód v analyza.py, dokud nebudou zelené.
# V dalších krocích sem píšeš testy vlastní.

import analyza

import pytest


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

#KROK 3:
def ukazka():
    # Päť vymyslených pasažierov. V malom zozname ide spočítať výsledok z hlavy.
    # Každý test si zavolá ukazka() a dostane vlastný nový zoznam.
    return [
        {"Name": "Nováková, Mrs. Anna", "Sex": "female", "Pclass": 1, "Age": 30.0, "Survived": 1, "SibSp": 1, "Parch": 0, "Fare": 80.0, "Embarked": "S"},
        {"Name": "Novák, Mr. Jan", "Sex": "male", "Pclass": 1, "Age": 35.0, "Survived": 0, "SibSp": 1, "Parch": 0, "Fare": 80.0, "Embarked": "S"},
        {"Name": "Svoboda, Master. Petr", "Sex": "male", "Pclass": 3, "Age": 8.0, "Survived": 1, "SibSp": 0, "Parch": 1, "Fare": 10.0, "Embarked": "C"},
        {"Name": "Dvořák, Mr. Karel", "Sex": "male", "Pclass": 3, "Age": None, "Survived": 0, "SibSp": 0, "Parch": 0, "Fare": 0.0, "Embarked": "Q"},
        {"Name": "Černá, Miss. Eva", "Sex": "female", "Pclass": 3, "Age": 70.0, "Survived": 1, "SibSp": 0, "Parch": 0, "Fare": 10.0, "Embarked": "C"},
    ]

def test_prumerny_vek_pocita_jen_znamy_vek():
    assert analyza.priemerny_vek_pasazierov(ukazka()) == 35.75

def test_prumerny_vek_kdyz_vek_nikdo_nema():
    assert analyza.priemerny_vek_pasazierov([{"Age": None}]) is None

def test_nejstarsi():
    assert analyza.najstarsi_pasazier(ukazka())["Name"] == "Černá, Miss. Eva"

def test_nejmladsi():
    assert analyza.najmladsi_pasazier(ukazka())["Name"] == "Svoboda, Master. Petr"
    
#KROK 4:
def test_filtruj_podla_textu():
    assert len(analyza.filtruj(ukazka(), "Sex", "female")) == 2

def test_priemerna_cena_prazdneho_zoznamu():
    assert analyza.priemerna_cena_listkov([]) == 0

def test_filtruj_podle_cisla():
    assert len(analyza.filtruj(ukazka(), "Pclass", 3)) == 3

def test_priemerna_cena_listkov():
    assert analyza.priemerna_cena_listkov(ukazka()) == 36.0

def test_najvyssia_cena_listka():
    assert analyza.najvyssia_cena_listka(ukazka()) == 80.0

#Vlastný test:
#Test overuje, čo sa stane, ak filtru nikto nevyhovuje
def test_filtruj_nikto_nevyhovuje():
    assert len(analyza.filtruj(ukazka(), "Sex", "nonexistent")) == 0
    
#KROK 5:
def test_titul():
    assert analyza.titul("Braund, Mr. Owen Harris") == "Mr"
    assert analyza.titul("Rothes, the Countess. of (Lucy Noel Martha Dyer-Edwards)") == "the Countess"

def test_krstne_meno():
    assert analyza.krstne_meno("Braund, Mr. Owen Harris") == "Owen"
    assert analyza.krstne_meno('Navratil, Mr. Michel ("Louis M Hoffman")') == "Michel"

def test_krstne_meno_v_zatvorke():
    assert analyza.krstne_meno("Duff Gordon, Lady. (Lucille Christiana Sutherland)") == "Lucille"

def test_pocty():
    assert analyza.pocty(ukazka(), "Sex") == {"female" : 2, "male" :3}

#Skontroluj, že pridaj_mena pridá pasažierom z ukazka() oba stĺpce. Aký titul má prvý z nich?
def test_pridaj_mena():
    pasazieri = ukazka()
    analyza.pridaj_mena(pasazieri)
    for pasazier in pasazieri:
        assert "Titul" in pasazier
        assert "Krstne meno" in pasazier
    assert pasazieri [0] ["Titul"] == "Mrs"

#KROK 6:
#Prežili 3 z 5 pasažierov (Anna, Petr a Eva) -> miera prežitia je 60%
def test_pocet_prezivsich():
    assert analyza.pocet_prezivsich(ukazka()) == 3

def test_miera_prezitia():
    assert analyza.miera_prezitia(ukazka()) == 60

def test_miera_prezitia_prazdneho_zoznamu():
    assert analyza.miera_prezitia([]) == 0 # [] značí prázdny zoznam

#Vlastný test: Aká je miera prežita mužov z ukazka()?
#Vyjde 100 / 3, teda číslo s nekonečne mnoho desetinnými miestami.
#Desatinné čísla sa v počítači ukladají nepresne, preto ich porovnávaj cez pytest.approx.
#Hore v súboru k tomu pridaj "import pytest"

def test_miera_prezitia_muzov():
    muzi = [p for p in ukazka() if p ["Sex"] == "male"] #zober každého pasažiera "p" z ukážky, ktorý je muž
    assert analyza.miera_prezitia(muzi) == pytest.approx(100/3) 
    # "pytest.approx" dovolí drobnú nepresnosť desatinných čísel, takže 33,333... sa porovnáva správne