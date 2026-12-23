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
print(f"Názvy stĺpcov: {list(pasazieri[0].keys())}")

#Meno prvého pasažiera.
print(f"Prvý pasažier: {pasazieri[0]}")

#Aj čísla sú v úvodzovkách. Z CSV prijmeme všetko ako text.

