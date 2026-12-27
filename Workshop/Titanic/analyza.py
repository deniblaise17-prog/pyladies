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

#KROK 2:
#funkcia prevedie text na desatinné číslo; z prázdného textu spraví None
def je_cislo(text):
    if text == "":
        return None
    else:
        return float(text)

#Funkcia "uprav_hodnoty_pre_pasaziera" vráti kópiu údajov o pasažierovi, v ktorej sú číselné stĺpce prevedené z textu na čísla.

#Funkcia "uprav_hodnoty_pre pasažiera" dostane údaje o jednom pasažierovi ako slovník "riadok", v ktorom sú všetky
# hodnoty uložené ako text.

#1. Funkcia najprv vytvorí kópiu slovníka a nazve ju "new", takže pôvodný slovník "riadok" sa nezmení.
#2. Hodnoty "Age" (vek) a "Fare" (cena lístka) prevedie pomocou funkcie "je_cislo" na čísla. 
   #Pri prázdnom texte sa vráti hodnota "None".
#3. Hodnoty "Survived" (prežil cestujúci?), "Pclass" (trieda), "SibSp" (počet súrodencov na palube) a "Parch" (počet
   #rodičov a detí na palube) prevedie funkcia na celočíselné hodnoty pomocou int().  
#4. Funkcia vráti upravenú kópiu "new". Ostatné údaje (meno)  zostaanú ako text.
 
def uprav_hodnoty_pre_pasaziera(riadok):
    new = riadok.copy()
    new["Age"] = je_cislo(riadok["Age"])
    new["Fare"] = je_cislo(riadok["Fare"])
    new["Survived"] = int(riadok["Survived"])
    new["Pclass"] = int(riadok["Pclass"])
    new["SibSp"] = int(riadok["SibSp"])
    new["Parch"] = int(riadok["Parch"])
    return new

#funkcia vráti zoznam upravených slovníkov, jeden slovník na každého pasažiera
def uprav_hodnoty_pasazierov(riadky):
    return [uprav_hodnoty_pre_pasaziera(riadok) for riadok in riadky]

#KROK 3:
#Funkcia vráti priemerný vek pasažierov so známym vekom.
#Ak by sme nepoznali vek žiadneho pasažiera, vráti "None".
def priemerny_vek_pasazierov(riadky):
    veky = [riadok["Age"] for riadok in riadky if riadok["Age"] is not None]
    if not veky:
        return None
    return sum(veky) / len(veky)

#Funkcia nájde pasažiera s najvyšším vekom a vráti o ňom celý záznam (slovník).
#Ak by sme nepoznali vek žiadneho pasažiera, vráti "None".
def najstarsi_pasazier(riadky):
    riadky_s_vekom = [riadok for riadok in riadky if riadok["Age"] is not None]
    if not riadky_s_vekom:
        return None
    return max(riadky_s_vekom, key=lambda x: x["Age"])
#"key=" udáva funkcii "max", podľa čoho má porovnávať (podľa veku)
#"lambda x: x["Age"]" je funkcia, ktorá vezme pasažiera "x" a vráti jeho vek.

#Funkcia nájde pasažiera s najnižším vekom a vráti o ňom celý záznam (slovník).
#Ak by sme nepoznali vek žiadneho pasažiera, vráti "None".
def najmladsi_pasazier(riadky):
    riadky_s_vekom = [riadok for riadok in riadky if riadok["Age"] is not None]
    if not riadky_s_vekom:
        return None
    return min(riadky_s_vekom, key=lambda x: x["Age"])

#KROK 4:
#Funkcia filtruj vyberie zo zoznamu pasažierov len tých, ktoré spĺňajú danú podmienku.
#Dostane zoznam, názov stĺpca a hodnotu. Prejde pasažierov po jednom, a ak má niekto v danom stĺpci presne tú hodnotu, zaradí ho do nového
#zoznamu.
#Pôvodný zoznam ostane nezmenený, a ak nikto nevyhovuje, vráti prázdny zoznam.

def filtruj(pasazieri, stlpec, hodnota):
    return [riadok for riadok in pasazieri if riadok[stlpec] == hodnota]

#Parametre sú údaje, ktoré fukcii zadáme pri zavolaní:
#pasazieri - zoznam, z ktorého sa vyberajú pasažieri. Každý pasažier je slovník s údajmi ako meno, pohlavie, trieda, či vek
#stĺpec - názov údaju, podľa ktorého sa filtruje. Napríklad "Sex" alebo "Pclass"
#hodnota - to, čo v stĺpci hľadáme, napr. "female" alebo 3.

#filtruj (pasazieri, "Pclass", 3) vráti zoznam všetkých pasažierov v  3.triede


#Funkcia vráti priemernú cenu lístkov v danom zozname pasažierov.
#Ak by neboli dané ceny lístkov, vráti 0.
def priemerna_cena_listkov(pasazieri):
    ceny = [riadok["Fare"] for riadok in pasazieri if riadok["Fare"] is not None]
    if not ceny:
        return 0
    return sum(ceny) / len(ceny)

#Funkcia vráti najvyššiu cenu lístku.
#Ak by neboli dané ceny lístkov, vráti 0.
def najvyssia_cena_listka(pasazieri):
    ceny = [riadok["Fare"] for riadok in pasazieri if riadok["Fare"] is not None]
    if not ceny:
        return 0
    return max(ceny)