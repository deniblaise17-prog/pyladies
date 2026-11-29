print('Začiatok programu')

from upovidany import pozdrav

print(pozdrav('Deni'))

#Vypíše sa aj niečo, čo v tomto súbore nie je. Otevři upovidany.py.

#Pri import Python súbor modulu spustí celý, riadok po riadku: def ... funkciu si len zapamätá, nevypíše sa.

#Ak by bol v module input(), program by se pri importe nečakane spýtal na odpoveď.
#Testy, ktoré budeme písať v lekcii o testováaí, by sa na ňom zasekli a program by nefungoval.

#PRAVIDLO:
#V module sú len funkcie. 
# Všetko, čo sa má previesť (input, print, volanie funkcií), patrí do programu, ktorý spúšťame.