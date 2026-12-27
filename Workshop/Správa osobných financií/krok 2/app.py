# Správca osobných financií – MENU
#
# Tento súbor sa spúšťa (Run). Pýta sa užívateľa, čo chce spraviť, volá funkcie z financie.py a vypisuje výsledky.
# Patrí sem všetko s input() a print().
#
# Začína sa krokom 1: cviceni/01_zaklad.md

from ukazkove_data import transakcie
from financie import zostatok

print('Správce osobných financií')
print(f'Počet načítaných transakcií: {len(transakcie)}')

#Napíš funkciu vypis(transakcie), ktorá vypíše každú transakciu na jeden riadok: poradové číslo od jednotky, datum,
#plus alebo mínus podľa typu, čiastku, kategóriu a popis. Stĺpce zarovnaj, nech je to čitateľné. 
#Keď je zoznam prázdny, vypíš o tom správu.

def vypis(transakcie):
    if not transakcie:
        print('Žiadne transakcie na zobrazenie.')
        return
    
    for i, transakcia in enumerate(transakcie, start=1):
        typ = '+' if transakcia['typ'] == 'prijem' else '-'
        print(f'{i}. {transakcia["dátum"]} {typ} {transakcia["čiastka"]} {transakcia["kategória"]} {transakcia["popis"]}')
    
print(vypis(transakcie))

#Pod túto funkcie napíš nekonečný cyklus, ktorý vypíše menu, spýta sa na voľbu a podľa nej zavolá vypis, vypíše zostatek alebo skončí.
while True:
    print('\n--- MENU ---')
    print('1. Zobraziť transakcie')
    print('2. Vypísať zostatok')
    print('3. Ukončiť')
    volba = input('Vyberte možnosť: ')

    if volba == '1':
        vypis(transakcie)
    elif volba == '2':
        # Funkcia na výpočet zostatku by mala byť implementovaná v financie.py
        pass
    elif volba == '3':
        print('Ďakujeme za použitie správcu osobných financií.')
        break
    else:
        print('Neplatná voľba. Skúste znova.')
