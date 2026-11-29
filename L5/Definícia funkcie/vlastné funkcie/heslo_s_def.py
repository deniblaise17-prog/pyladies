def skontroluj_heslo(heslo):
    if len(heslo) < 8:
        print(heslo, '– prikrátke')
    else:
        print(heslo, '– pridlhé')
skontroluj_heslo('kolo')   #zavolanie funkcie
skontroluj_heslo('pyladies2026')
skontroluj_heslo('abc')