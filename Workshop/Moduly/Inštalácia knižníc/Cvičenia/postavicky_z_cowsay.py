#Spýtaj sa užívateľa, čo má postavička povedať a ktorá to má byť (napríklad cow, tux nebo dragon). Potom ju nechaj hovoriť.
#cowsay.draw(text, cowsay.CHARS[jmeno]) nechá hovoriť postavičku podľa mena.
#Zoznam mien je v cowsay.char_names. Ak meno v zozname nie je, vypíš, z ktorých ide vyberať.

import cowsay
text = input('Čo má postavička povedať? ')
meno = input('Ktorá postavička? ').strip().lower()

if meno in cowsay.char_names:
    cowsay.draw(text, cowsay.CHARS[meno])
else:
    print('Takúto postavičku nepoznám. Vyber si z:', ', '.join(cowsay.char_names))