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