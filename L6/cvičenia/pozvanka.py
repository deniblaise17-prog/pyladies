#5.Zlož pozvánku na niekoľko riadkov a vypíš ju jedným printom. Použi 3 úvodzovky a f-string dohromady, hodnoty ber z premenných. Má výjsť niečo ako:

#POZVÁNKA Anna Nováková

#Kurz pokračuje vo štvrtok od 18 hodín. Miesto: Dlouhá 5

titulok = 'POZVÁNKA'
meno = 'Anna Nováková'
den = 'štvrtok'
cas = '18 '
miesto = 'Dlouhá 5'

print(f'''{titulok} {meno} \n Kurz pokračuje vo

{den} od {cas}-tej hodiny. \n Miesto: {miesto}''')