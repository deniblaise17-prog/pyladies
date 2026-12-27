class Ucet:
    def __init__(self, majitel, zostatok=0):
        self.majitel = majitel
        self.zostatok = zostatok

    def vypis(self):
        print(f'{self.majitel}: {self.zostatok} Kč')

    def moze_vybrat(self, ciastka):
        return ciastka > 0 and ciastka <= self.zostatok

    def vloz(self, ciastka):
        if ciastka <= 0:
            return False
        self.zostatok += ciastka
        return True

    def vyber(self, ciastka):
        if not self.moze_vybrat(ciastka):
            return False
        self.zostatok -= ciastka
        return True

deni = Ucet('Deni', 1000)

if not deni.vyber(5000):
    print('Na účte nie je dosť peňazí.')       #Na účte nie je dosť peňazí.
if not deni.vloz(-200):
    print('Vložiť ide len kladnú čiastku.') #Vložiť ide len kladnú čiastku.
deni.vyber(300)
deni.vypis()                                # Deni: 700 Kč

#Účet z lekcie 11 stráži pravidlá tak, že metóda vráti False:
if not deni.vyber(5000):
    print('Nemáš dosť peňazí.')       #Na účte nie je dosť peňazí.

#Konštruktor nemôže vrátiť False. Ak dostane záporný zostatok, účet by bol chybný. 
#V takýchto prípadoch môžeme chybu vyvolať sami slovom raise. Za ním napíšeme druh chyby a do zátvorky hlášku:

class Ucet:
    def __init__(self, majitel, zostatok=0):
        if zostatok < 0:
            raise ValueError('Zostatok nesmie byť záporný.')
        self.majitel = majitel
        self.zostatok = zostatok

    def __str__(self):
        return f'Účet {self.majitel}: {self.zostatok} Kč'

deni = Ucet('Deni', 1000)
print(deni)                     # Účet Deni: 1000 Kč

#ValueError: Zostatok nesmie byť záporný.
#Hláška je mnou zadaný text. Rozbitý účet vôbec nevznikne. ValueError je druh chyby pro zlú hodnotu - rovnaký ako vyvolá int("ahoj").
#Pri vytváraní účtu ide chybu zachytiť tak, že za except ValueError napíšeme as a meno premennej. Do nej Python uloží chybu a tá se vypíše ako zadaná hláška:

try:
    eva = Ucet('Betka', -5000)
except ValueError as chyba:
    print(f'Účet nevznikol: {chyba}')    # Účet nevznikol: Zostatok nesmie byť záporný.

#Kedy sa viac hodí "False" a kedy "raise"?

#False je bežná odpoveď „teraz to nejde“, napr. na účte nie je dosť peňazí, miesto v kine je obsadené. 
#Program s odpoveďou False počíta a pýtá sa na ňu "if".

#raise je pre hodnotu, ktorá nedáva zmysel a s ktorou se nedá pokračovať,napr. záporný zostatok nového účtu, hodina 25.
#Program buď spadne, alebo chybu chytí ten, kto vie, čo s ňou.