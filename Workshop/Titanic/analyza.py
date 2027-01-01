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

#KROK 5.:
#Napíš funkciu, ktorá vráti titul, teda text mezi čiarkou a bodkou.
def titul(meno):
    if "," not in meno or "." not in meno:
        return ""
    
    po_ciarke = meno.split (",") [1]
    pred_bodkou = po_ciarke.split (".") [0]
    return pred_bodkou.strip()

#napr. pre meno "Braund, Mr. Owen Harris":
# "split (",") [1]" vezme časť za čiarkou: "Mr. Owen Harris"
# "split (".") [0]" vezme časť pred bodkou: "Mr"
# "strip ()" odstráni medzeru "Mr"

#Napíš funkciu, ktorá vráti prvné slovo za bodkou, bez úvodzoviek a zátvoriek.
#Ak za bodkou nič nie je, vrátí "".

#Funkcia dostane celé meno a vyberie si z neho krstné meno, teda prvé slovo za bodku.
#napr. pre meno "Braund, Mr. Owen Harris":
# "meno.split(".",1)" rozstrihne text pri prvej bodke na 2 časti: ["Braund, Mr", "Owen Harris"].
# Číslo "1" znamená "strihaj len raz".
# "if len(casti)<2" je kontrola, či tam vôbec bodka bola. Ak nie, zoznam má len jednu časť a funkcia vráti "".

def krstne_meno(meno):
    casti = meno.split(".", 1) 
    if len(casti)<2: 
        return ""
    
    text = casti[1].replace('"', "").replace("(","").replace(")","")
    slova = text.split() 
    
    if not slova: 
        return ""
    return slova [0]
    
    
#Funkcia dostane celé meno a vyberie si z neho krstné meno, teda prvé slovo za bodku.
#napr. pre meno "Braund, Mr. Owen Harris":
# "meno.split(".",1)" rozstrihne text pri prvej bodke na 2 časti: ["Braund, Mr", "Owen Harris"].
# Číslo "1" znamená "strihaj len raz".
# "if len(casti)<2" je kontrola, či tam vôbec bodka bola. Ak nie, zoznam má len jednu časť a funkcia vráti "".

# "casti[1]" je časť za bodkou (počítame od nuly).
# Tri "replace" z nej vymažú úvodzovky a zátvorky tak, že ich nahradia ničím.
# "test.split()" rozdelí zvyšok na slová " ["Owen", "Harris"] "    

# "if not slova" znamená "ak je zoznam prázdny", napr. pri "Brown, Mr.". Vtedy vráti "".
# "return.slova[0]" vráti prvé slovo: "Owen"
# Príkaz "return" funkciu hneď ukončí. Preto, ak sa splní niektorá z kontrol, zvyšok kódu sa už nevykoná.    

#Funkcia každému pasažierovi pridá stĺpce: "Titul" a "Krstné meno"; nič nevracia.
def ziskaj_titul (meno):
    if "," not in meno or "." not in meno:
        return ""
    return meno.split(",")[1].split(".")[0].strip()
    
def pridaj_mena(pasažieri):
    for pasazier in pasazieri:
        meno = pasazier ["Name"]
        pasazier["Titul"] = ziskaj_titul(meno)
        pasazier["Krstné meno"] = krstne_meno(meno)

#Funkcia "ziskaj_titul(meno)" vyberie titul, napr. z "Braund, Mr. Owen Harris":
# - ak v mene chýba čiarka alebo bodka, vráti ""
# - "split(",") [1]" vezne časť slova za čiarkou
# - "split(",") [0]" vezme časť slova pred bodkou: "Mr."
# - "strip()" ostráni medzeru "Mr."

#Funkcia "pridaj_mena(pasazieri)" prejde pasažierov po jednom. Každému prečíta meno a pridá 2 nové údaje:
# "Titul" ("Mr") a "Krstne meno ("Owen")". Nič nevracia, iba doplní pôvodné údaje do zoznamu.

#Funkcia vráti slovník, kde kľúče sú hodnoty zo stĺpca a hodnoty udávajú, koľko pasažierov ich má.
def pocty(pasazieri, stlpec):
    vysledok = {}
    for pasazier in pasazieri:
        hodnota = pasazier [stlpec]
        if hodnota not in vysledok:
            vysledok[hodnota] = 0
        vysledok [hodnota] += 1
    return vysledok

#Funkcia pridaj_mena pridá pasažierom z ukazka() oba stĺpce. Aký titul má prvý z nich?
def pridaj_mena(pasazieri):
    for pasazier in pasazieri:
        pasazier["Titul"] = titul(pasazier["Name"])
        pasazier["Krstne meno"] = krstne_meno(pasazier["Name"])

#KROK 6:
#Funkcia vráti počet přeživších.
def pocet_prezivsich(pasazieri):
    pocet = 0
    for pasazier in pasazieri:
        if pasazier ["Survived"] in (1, "1"):
            pocet += 1
    return pocet

#Funkcia začne na 0 a pri každom pasažierovi, ktorý prežil ("Survived" má hodnotu "1") sa pričíta jeden pasažier.
#"str()" zabezpečí, že program bude fungovať bez ohľadu na to, či je hodnota uložená ako test "1" alebo ako číslo 1

#Funkcia vypočíta percento preživších cestujúcich.
#Pro prázdny zoznam vráti 0.
def miera_prezitia(pasazieri):
    if len (pasazieri) == 0:
        return 0 #riadky vyriešia problém s prázdnym zoznamom
    return pocet_prezivsich(pasazieri)/len(pasazieri) * 100
    

    



