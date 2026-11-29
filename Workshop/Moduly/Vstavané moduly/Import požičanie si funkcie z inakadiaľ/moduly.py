#1. spôsob ako pracovať s modulom:

#Modul je súbor, v ktorom sú pripravené funkcie. 
#Modul random je už pripravený. Vyberieme si, čo potrebujeme.

from random import randrange
hod = randrange(1, 7)
print('Na kocke spadlo:', hod)

#Z jedného modulu si ide vziať viac funkcií naraz, oddeľujú sa čiarkou. 
#Funkcia choice vyberie náhodnú položku zo zoznamu:
from random import choice, shuffle
dezerty = ['zákusok', 'palacinky', 'zmrzlina', 'jablko']
print('Vybraný dezert:', choice(dezerty))

#shuffle zoznam zamieša – ako balíček kariet:
shuffle(dezerty)
print('Poradie ochutnávky:', dezerty)

