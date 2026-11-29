# Wordle – HRA
#
# Tenhle soubor spouštíš (Run). Ptá se hráče na slova, volá funkce
# z logika.py a vypisuje výsledky. Patří sem všechno s input() a print().
#
# Začni krokem 1: cviceni/01_jeden_pokus.md

import logika

print("Wordle")
print(f"Hádáš slovo o {logika.DELKA_SLOVA} písmenech a máš {logika.POCET_POKUSU} pokusů.")

#Napiš funkci vypis_pokus(hadane, vysledek), která vypíše slovo a pod něj značky +, ? a - jako v ukázce nahoře.
def vypis_pokus(hadane, vysledek):
    print(hadane)
    for znamenko in vysledek:
        print(znamenko, end=" ")
    print()

#Tajné slovo si zatím napiš přímo do kódu. Zeptej se hráče na slovo, vyhodnoť ho a vypiš.
tajne_slovo = "kabel"

hadane = input("Hádej slovo: ")
vysledek = logika.vyhodnot(hadane, tajne_slovo)
vypis_pokus(hadane, vysledek)