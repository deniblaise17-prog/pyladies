#Kalendár si ukladá schôdzky na čas v tvare hodina:minúta.

#Napíš triedu Termin. Konštruktor dostane hodinu a minútu ako čísla. Hodina musí byť 0 až 23 a minúta 0 až 59, inak konštruktor vyvolá ValueError s hláškou,
#čo je zle. __str__ vráti čas v tvare 9:30.

#Potom napíš funkciu z_textu(text), ktorá z textu "9:30" urobí Termin. Text rozdeľ metódou split(":"). Keď nevyjdú presne dve časti, vyvolaj ValueError.
#Obe časti preveď na int. Ak prevod spadne, chyť ho a vyvolaj ValueError s vlastnou, slovenskou hláškou.

#raise ide napísať aj dovnútra except. Ak takú chybu nikto nechytí, program vypíše obe hlášky, anglickú i tvoju, a medzi ne napíše:
# "During handling of the above exception, another exception occurred".
# Platí posledná hláška.

#Nakoniec prejdi zoznam časov nižšie. Vypíš platné časy a u neplatných časov vypíš dôvod. Program nesmie spadnúť:

#Schôdzka v 9:30.
#Neplatný čas 25:00 Hodina musí byť od 0 do 23.
#Neplatný čas 8:75 Minúta musí byť od 0 do 59.
#Neplatný čas obed: Čas musí mať tvar hodina:minuta. 
#Neplatný čas 12:pul: Hodina aj minúta musia byť čísla. Schůzka v 14:05
#Pozor na 14:05: minuta 5 se vypíše ako 05. f-string to zvládne: f"{minuta:02}" doplní číslo nulou zľava na dve číslice.

casy = ['9:30', '25:00', '8:75', 'obed', '12:pol', '14:05']

class Termin:
    def __init__(self, hodina, minuta):
        if hodina < 0 or hodina > 23:
            raise ValueError('Hodina musí byť od 0 do 23.')
        if minuta < 0 or minuta > 59:
            raise ValueError('Minúta musí byť od 0 do 59.')
        self.hodina = hodina
        self.minuta = minuta

    def __str__(self):
        return f"{self.hodina}:{self.minuta:02}"

def z_textu(text):
    casti = text.split(":")
    if len(casti) != 2:
        raise ValueError('Čas musí mať tvar hodina:minuta.')
    try:
        hodina = int(casti[0])
        minuta = int(casti[1])
    except ValueError:
        raise ValueError('Hodina aj minúta musia byť čísla.')
    return Termin(hodina, minuta)

#raise ide použiť aj vo vnútri except: chytí anglickou hlášku od int a miesto nej vyvolám svoju. 
#Všetky hlášky sú ValueError, a tak ich dole chytí jeden except.

for text in casy:
    try:
        termin = z_textu(text)
        print(f"Schôzka v {termin}")
    except ValueError as chyba:
        print(f"Neplatný čas {text}: {chyba}")