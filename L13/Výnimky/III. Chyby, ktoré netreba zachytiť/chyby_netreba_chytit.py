#Za except netreba vždy písať meno chyby, lebo potom chytí úplne každú chybu. 
#Program má spočítať priemer a u prázdneho zoznamu to odhlásiť:
def priemer(cisla):
    #return sum(cisla) / len(cilsa)

    return sum(cisla) / len(cisla)

try:
    print(priemer([2, 4, 6]))
except:
    print('Zoznam je prázdny.')             # Zoznam je prázdny.

#Vo funkcii je zámerne preklep, "cilsa" namiesto "cisla", a program vyvolal NameError. VS Code ho dokonce podtrhne.
#except bez mena ho ale chytil a vypísal nezmysel. Vyzerá, že program funguje a bol by problém nájsť chybu.

#Rovnako problémové je except Exception. Exception je predkom skoro všetkých chýb, takže chytí i NameError.
#Za menom chyby to dopadne inak:

try:
    print(priemer([2, 4, 6]))
except ZeroDivisionError:
    print('Zoznam je prázdny.')

#NameError: name 'cilsa' is not defined. Did you mean: 'cisla'?
#ZeroDivisionError nenastal, NameError except nechytí a program spadne s hláškou, ktorá presne ukazuje preklep.

#Pravidlá:
# 1.) Chytaj len chybu, ktorú čakáš a vieš, čo s ňou spraviť. Typicky ide o vstup od užívateľa alebo dáta zo súboru.
# 2.) Vždy napíš meno chyby čo najpresnejšie.
# 3.) Do try pridaj len riadky, ktoré chybu môžu vyvolať. Čím viac kódu je pod try, tým viac chýb sa schová.
# 4.) Chybu v programe (preklep, chybnú premennú) nechytaj. Tento program má spadnúť, aby sa chyba našla a opravila.

#V ukážkach bol pod try aj print schválne, aby bolo vidieť, že sa zvyšok bloku try po chybe preskočí. 
#Vo vlastných programoch je print za try/except.
    
