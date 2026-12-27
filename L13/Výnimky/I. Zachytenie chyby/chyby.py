#cislo = int("ahoj")
#ValueError: invalid literal for int() with base 10: 'ahoj'

#Kód, ktorý môže spadnúť, sa dáva pod try. To čo sa má stať keď program spadne, sa píše pod except a meno chyby:
odpoved = 'ahoj'
try:
    cislo = int(odpoved)
    print(f'Číslo je {cislo}.')
except ValueError:
    print(f'{odpoved} nie je číslo.')         # ahoj nie je číslo

print('Program beží ďalej.')                  # Program beží ďalej.

#Python spracováva riadky pod try. Ak jeden z nich vyvolá ValueError, tak zvyšok bloku try preskočí a pokračuje blokom except.
#Program nespadne a ide ďalej za celým try/except.

#Ak žiadna chyba nenastane, blok except se preskočí:
odpoved = '42'
try:
    cislo = int(odpoved)
    print(f'Číslo je {cislo}.')             # Číslo je 42.
except ValueError:
    print(f'{odpoved} nie je číslo.')         # 42 nie je číslo

#Doteraz sme vstup kontrolovali metódou isdigit. Táto ale odpovie len na otázku „sú tu samé číslice?“. Niektoré čísla nie sú číslicami:
for odpoved in ['42', '-5', 'ahoj']:
    print(odpoved, odpoved.isdigit())

#"-5" je pre int() v poriadku, ale isdigit ho odmietne.
# try sa pýta priamo int(): zvládneš toto previesť? A ten to vie najlepšie.
for odpoved in ['42', '-5', 'ahoj']:
    try:
        print(f'{odpoved} → {int(odpoved)}')
    except ValueError:
        print(f'{odpoved} → nie je číslo')