#Napíš funkciu nacitaj_cislo(otazka), ktorá sa pýta znovu a znovu, pokým odpoveď nejde previesť na int. Použi "try" a "except". Vráti celé číslo.
#Vyskúšaj to na teplote:
#Ak je teplota záporná, vypíš: "Vonku je ({teplota}) °C, vezmi si čapicu."
#Ak je teplota kladná, vypíš:  "Venku je ({teplota}) °C.", choď bez čapice."

def nacitaj_cislo(otazka):
    while True:
        odpoved = input(otazka)
        try:
            return int(odpoved)
        except ValueError:
            print('Toto nie je celé číslo, skús to znovu.')

#"return" vo vnútri "try" funkciu rovno ukončí. Keď "int" spadne, "return" sa neprevedie a cyklus sa spýta znovu.

stupne = nacitaj_cislo('Koľko je vonku stupňov? ')
if stupne > 0:
    print(f'Vonku je {stupne} °C, choď bez čapice.')
else:
    print(f'Vonku je {stupne} °C, vezmi si čepicu.')