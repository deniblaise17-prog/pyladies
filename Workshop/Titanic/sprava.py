# Titanic – SPRÁVA
#
# Súbor spustíme (Run). Súbor zavolá funkcie z analyza.py a vypíše výsledky. Patrí sem všetko s print() a input().

# Začni krokem 1: cviceni/01_nacteni.md

import analyza

print("Titanic")
print(f"Data jsou v souboru {analyza.SUBOR.name}.")

#Výpisy píšeš do sprava.py.
#Na začiatku sprava.py už je "import analyza". Funkcie a cestu k dátam z "analyza.py" preto voláme s bodkou, rovnako
#ako v testoch.

pasazieri = analyza.nacitaj_pasazierov(analyza.SUBOR)

#Import už nemení. Každá funkcia, ktorú do analyza.py pridáš, je v sprava.py hneď k dispozícii ako 
#analyza.meno_funkcie.

#KROK 1:
#Vypíš:
#Počet posažierov:
print(f"Počet pasažierov: {len(pasazieri)}")

#Názvy stĺpcov: 
#Kľúče slovníku ako zoznam získáš takto: list(pasazieri[0]).
# print(f"Názvy stĺpcov: {list(pasazieri[0].keys())}") Odstránime v KROKU 2

#Meno prvého pasažiera.
#print(f"Prvý pasažier: {pasazieri[0]}") Odstránime v KROKU 2

#Aj čísla sú v úvodzovkách. Z CSV prijmeme všetko ako text.

#KROK 2:
import analyza
#Výpisy stĺpcov a prvého pasažiera z KROKU 1 už môžete zmazať, splnil svoj účel.
#Výpisy píšeš do sprava.py.

#Vypíš počet pasažierov a to, u koľkých z nich nepoznáme vek. 
#Vek budeme za chvíľu potrebovať, poznač ho do poznamky.md.

pasazieri = analyza.uprav_hodnoty_pasazierov(pasazieri)

print(f"Počet pasažierov: {len(pasazieri)}")
print(f"Počet pasažierov bez známeho veku: {len([p for p in pasazieri if p['Age'] is None])}")

#KROK 3:
#Vypíš priemerný vek pasažierov s presnosťou na jedno desatinné miesto.
#Vypíš meno a vek najstaršieho a najmladšieho pasažéra.
print(f"Priemerný vek: {analyza.priemerny_vek_pasazierov(pasazieri):.1f}")
print(f"Najstarší pasažier: {analyza.najstarsi_pasazier(pasazieri)['Name']} ({analyza.najstarsi_pasazier(pasazieri)['Age']} rokov)")
print(f"Najmladší pasažier: {analyza.najmladsi_pasazier(pasazieri)['Name']} ({analyza.najmladsi_pasazier(pasazieri)['Age']} rokov)")

#KROK 4:
#Vypíš priemernú cenu lístku v každej triede.
for trieda in [1, 2, 3]:
    pasazieri_v_triede = analyza.filtruj(pasazieri, "Pclass", trieda)
    priemerna_cena = analyza.priemerna_cena_listkov(pasazieri_v_triede)
    print(f"Priemerná cena lístku v {trieda}. triede: {priemerna_cena:.2f} £")

#Vypíš najvyššiu cenu a mená tých, ktorí ju zaplatili. Pomôže ti "filtruj" podľa stĺpca "Fare". V každom prípade vypíš i číslo lístku zo stĺpca "Ticket".
najdrahsi_listok = analyza.najvyssia_cena_listka(pasazieri)
pasazieri_s_najdrahsim_listkom = analyza.filtruj(pasazieri, "Fare", najdrahsi_listok)
for pasazier in pasazieri_s_najdrahsim_listkom:
    print(f"Pasažier: {pasazier['Name']}, Cena: {pasazier['Fare']:.2f} £, Číslo lístku: {pasazier['Ticket']}")

#Vypíš, koľko ľudí má cenu lístku 0.
pasazieri_s_cenou_0 = analyza.filtruj(pasazieri, "Fare", 0)
print(f"Počet pasažierov s cenou lístku 0: {len(pasazieri_s_cenou_0)}")

#KROK 5:
#Vypíš funkciu titul:
print(analyza.titul("Braund, Mr. Owen Harris"))

print(analyza.krstne_meno("Braund, Mr. Owen Harris")) #Owen
print(analyza.krstne_meno('Smith, Mrs. ("Marry Ann")')) #Marry
print(analyza.krstne_meno("Brown, Mr. ")) #prázdny reťazec

skuska = [{"Sex": "male"}, {"Sex": "female"}, {}]
#Riadok vytvára malý skúšobný zoznam s 3 položkami:
# {"Sex": "male"} je slovník, v ktorom má kľúč "Sex" hodnotu "male" 
# {"Sex": "female"} je slovník, v ktorom má kľúč "Sex" hodnotu "female"
# {} je prázdny slovník na overenie, či funkcia zvládne chýbajúci údaj

#Vypíš všetky tituly a u každého označ, koľko ľudí ho má.
analyza.pridaj_mena(pasazieri)
pocty_titulov = analyza.pocty(pasazieri, "Titul")

for titul, pocet in pocty_titulov.items():
    print (f"{titul}:{pocet}")

# "pridaj_mena" doplní každému pasažierovi "Titul"
# "pocty" spočíta, koľkokrát sa každý titul opakuje a vráti slovník
# Cyklus "for" vypíše každý titul a počet ľidí, koľkí ho majú, napr.: Mr: ...

# Funkcia vyberie len mužov. Vypíš krstne mená, ktoré má aspoň 10 mužov, a u každého z nich vypíš ich počet.
muzi = analyza.filtruj(pasazieri, "Sex", "male")
pocty_mien = analyza.pocty (muzi, "Krstne meno")

for meno, pocet in pocty_mien.items():
    if meno != "" and pocet >= 10:
        print (f"{meno}: {pocet}")
#"items()" ti udáva dvojice meno a počet a "if" vyberie len neprázdne mená s počtom aspoň 10

#KROK 6:
#Vypíš, koľko ľudí prežilo a aká je to percentuálna časť.
print (f"Počet ľudí, ktorí prežili: {analyza.pocet_prezivsich(pasazieri)}")
print(f"Miera prežitia: {analyza.miera_prezitia(pasazieri): .0f} %")

#Vypíš percento preživších žien, mužov a ľudí z každj triedy.
zeny = [p for p in pasazieri if p["Sex"] == "female"]
muzi = [p for p in pasazieri if p["Sex"] == "male"]

print (f"ženy: {analyza.miera_prezitia(zeny): .0f} %")
print (f"muži: {analyza.miera_prezitia(muzi): .0f} %")

for trieda in ["1", "2", "3"]:
    skupina = [p for p in pasazieri if str(p["Pclass"]) == trieda]
    print (f"{trieda}. trieda: {analyza.miera_prezitia(skupina): .0f} %")





