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


# "Age" převeď funkciou "je_cislo".
# Kópiu slovníku dostaneš takto: "riadok.copy()". Pôvodný riadok sa nezmení.
