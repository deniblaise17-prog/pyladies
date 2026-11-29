def skontroluj_heslo(heslo, min_dlzka=8):
    '''Vypíše, či je heslo dosť dlhé.
    heslo je text, ktorý se kontroluje
    min_dlzka je  nejmenšia povolená dĺžka, je to celé číslo väčšia než nula'''

    if len(heslo) < min_dlzka:
        print(heslo, '– prikrátke')
    else:
        print(heslo, '– pridlhé')

skontroluj_heslo('koleso')
skontroluj_heslo('pyladies2026')