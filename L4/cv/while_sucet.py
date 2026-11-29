#4.Uživatel postupně zadává čísla. Sčítej je. Jakmile zadá 0, přestaň se ptát a vypiš celkový součet.
sucet = 0
cislo = int(input('Zadaj číslo (0 = konec): '))
while cislo != 0:
    sucet = sucet + cislo
    cislo = int(input('Zadej číslo (0 = konec): '))
print('Súčet je', sucet)

