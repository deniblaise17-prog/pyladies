sucet = 0
while True:
    odpoved = input('Zadaj číslo (alebo \'koniec\'): ')
    if odpoved == "koniec":
            break
    cislo = int(odpoved)
    if cislo < 0:
        print("Záporné číslo preskakujeme.")
        continue          # spať nahor, ďalšie riadky se neprevedú
    sucet = sucet + cislo
    print('Zatiaľ máme:', sucet)
print("Súčet:", sucet)