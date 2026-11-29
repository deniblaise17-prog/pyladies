#Hra "Oko bere":
#Začínáš s 0 body.
#V každém kole se ukáže, kolik máš bodů, a zeptáš se, jestli si chceš líznout kartu.
#Když ano, počítač ti dá náhodnou kartu 2 až 10 (randrange(2, 11)) a přičte ji k bodům.
#Cíl je dostat se přesně na 21. Když přetáhneš přes 21, prohráváš.
#Když řekneš, že už nechceš, hra skončí a vypíše se výsledek. Nahoru na první řádek nezapomeň: from random import randrange 

from random import randrange
sucet = 0
while sucet < 21:
    print('Máš', sucet, 'bodov.')
    odpoved = input('Chceš si potiahnuť? (a/n) ')
    if odpoved == 'n':
        break
    karta = randrange(2, 11)
    print('potiahla si si:', karta)
    sucet = sucet + karta

if sucet == 21:
    print('Presne 21, vyhrávaš!')
elif sucet > 21:
    print('Pretiahla si cez 21, prehrávaš. Máš:', sucet)
else:
    print('Končíš s', sucet, 'bodmi.')