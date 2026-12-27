#Ku každému bloku dopíš do komentáre, čo vypíše. Ak program spadne, tak napíš podľa ktorej chyby. Potom súbor spusť a porovnaj. Blok, kvôli ktorému program
#spadne, zakomentuj a spusť znova, nech vidíš aj tie ďaľšie.

ceny = {'káva': 55, 'čaj': 40}

#1.)
try:
    print(ceny['káva'])
except KeyError:
    print('Toto nevedieme.')
    
#2.)
try:
    print(ceny['kakao'])
except KeyError:
    print('Toto nevedieme.')
    
#3.)
try:
    print(int('12 Kč'))
except ValueError:
    print('Cena nie je číslo.')

#4.)
try:
    print(ceny['čaj'] / 0)
except ArithmeticError:
    print('Nulou deliť nejde.')