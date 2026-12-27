#Meno chyby sa píše za except.
#except chytí iba chybu, ktorá je vymenovaná. Cenník je slovník slovník a tovar, ktorý v ňom nie je, skončí hláškou KeyError:
cennik = {'rožok': 3, 'mlieko': 25}

tovar = 'chlieb'
try:
    print(cennik[tovar])
except KeyError:
    print(f'{tovar} v cenníku nie je.')        # Chlieb v cenníku nie je.
#Ak by tu bolo except ValueError, KeyError by prešiel a program by spadol. Preto meno chyby vždy opisujeme z hlášky.

#Chyby sú triedy a tvoria strom. except chytí menovanú chybu aj všetky jej potomky. 
#Delenie nulou je druh aritmetickej chyby:
pocet_ludi = 0
try:
    print(1000 / pocet_ludi)
except ArithmeticError:
    print("Nulou nejde deliť.Nulou nejde deliť.")             #Nulou nejde deliť.

#ZeroDivisionError zdedí od ArithmeticError, a tak ho except ArithmeticError chytí. Platí test „je“, pretože delenie nulou JE aritmetická chyba.
#Väčšinou potrebujeme chytať tú najpresnejšiu chybu: ZeroDivisionError.

#Príklad ukazuje, prečo nie je vhodné chytať priširoko:
#Chybu ide chytiť aj v inej funkcii. Hláška se šíri od miesta, kde vznikla, von cez všetky volania, pokým ju niekto nechytí:
def cena(tovar):
    return cennik[tovar]

try:
    print(cena('maslo'))
except KeyError:
    print('Maslo nie je v cenníku.')           # Maslo nie je v cenníku.

#Funkcia cena o try nevie. KeyError vznikol vo funkcii cena, vyletel von a zachytila ho funkcia try okolo volania.
