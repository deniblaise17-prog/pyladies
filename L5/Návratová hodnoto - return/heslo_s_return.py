def je_heslo_dost_dlhe(heslo):
    if len(heslo) >= 8:
        return True
    else:
        return False

vysledok = je_heslo_dost_dlhe('kolo')
print('kolo:', vysledok)
vysledok = je_heslo_dost_dlhe('pyladies2026')
print('pyladies2026:', vysledok)