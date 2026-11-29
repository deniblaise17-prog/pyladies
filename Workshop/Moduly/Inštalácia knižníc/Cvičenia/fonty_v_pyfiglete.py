#pyfiglet.figlet_format pozná aj iné písmená, ich mená vráti pyfiglet.FigletFont.getFonts()
#Spýtaj sa užívateľa o texte a vypíš ho troma náhodne vybranými písma. Nad každý nápis napiš meno písma, ať vieš, ktoré sa ti páčia.

from random import choice

import pyfiglet

text = input('Text: ')
pisma = pyfiglet.FigletFont.getFonts()

for poradi in range(3):
    pismo = choice(pisma)
    print(f"--- {pismo} ---")
    print(pyfiglet.figlet_format(text, font=pismo))