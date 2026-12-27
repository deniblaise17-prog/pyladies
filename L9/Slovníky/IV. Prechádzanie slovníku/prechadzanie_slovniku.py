darceky = {"Deni": "džíny", "Betka": "dovolenka", "Diana": "omaľovánky"}

#Cyklus for prechádza kľúčmi:
for meno in darceky:
    print(meno)

#Hodnotu ku kľúču sa čítajú takto:
for meno in darceky:
    print(f'{meno} prinesie {darceky[meno]}.')

#Metóda values vráti len hodnoty:
for hodnota in darceky.values():
    print(hodnota)

#V cyklu alebo v sum sa s hodnotami ale pracuje ako so zoznamom:
print(darceky.values())   # dict_values(['džíny', 'dovolenka', 'omaľovánky'])

#Metóda items vráti dvojice kľúč–hodnota. Rozbalí sa rovnako ako zoznam n-tíc. Je to najčastejší spôsob, ako slovník prejsť:
for meno, darcek in darceky.items():
    print(f'{meno} dostane {darcek}.')

#Na čísla v slovníku fungujú sum, min a max, treba im priradiť hodnoty:
uctenka = {"kuracia polievka": 60, "platba v práčovni": 180, "fox": 170, 'ovocie': 40, 'jedlo': 60}
print(sum(uctenka.values()))     # 520
print(max(uctenka.values()))     # 180

