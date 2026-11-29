def ramcek(text):
    print('*' * 30)
    print(text)
    print('*' * 30)

def je_heslo_dost_dlhe(heslo):
    return len(heslo) >= 8

def zaregistruj(meno, heslo): #funkcia "zaregistruj" zavolá funkciu "je_heslo_dost_dlhe" a táto zavolá funkciu "ramcek"
    if je_heslo_dost_dlhe(heslo):
        ramcek('Vítej, ' + meno)
    else:
        print('Heslo je prikrátke, skús iné.')

zaregistruj('Deni', 'kolo')
zaregistruj('Betka', 'pyladies2026')