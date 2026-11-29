#Vytvor súbor texty.py s dvoma funkciami:
#ramcek(text) vráti text v rámčeku z hviezdiček, tri riadky:

#Kopírovať kód
# * Ahoj, svet! *
#***************
#(riadky spoj znakom nového riadku "\n")

#kricat(text) vrátí text vľlkými písmenami a s výkričníkom na konci: kricat("ahoj") vrátí "AHOJ!"

#funkcie text vracia (return), ale nevypíše ho

#Spýtaj sa na odkaz a vypíš ho v rámčeku a potom ho vypíš ešte raz s výkričníkom. 
#Funkcie si vezmi z texty.py.

import texty

odkaz = input("Co chceš vzkázat? ")

print(texty.ramcek(odkaz))
print(texty.kricat(odkaz))