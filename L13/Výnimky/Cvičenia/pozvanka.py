#Spusť súbor (Run). Výsledok je zlý. Nájdi chybu debuggerom.
#Na pozvánku na oslavu odpovedajú rodiny, koľko ich príde. Niektoré odpovede sú nezmysly ie ty program preskočí. 
#Program má vypísať:

#Odpoveď 'neviem' preskakujem. Odpoveď '' preskakujem. Príde 8 ľudí.

#Nič nespadne a hlášky o preskočení sedia, ale ľudí vyjde viac. 
#Daj "breakpoint" na riadok 
# celkem += pocet
#a spusť debugger.

# Stláčaj "Continue" a v panelu "Variables" sleduj odpoveď, počet a celkom.
# Čo je v "pocet" v kolese? Kedy je odpoveď 'neviem'? Odkiaľ sa tam vzala?"

odpovede = ['2', '1', 'neviem', '3', '', '2']

celkom = 0
for odpoved in odpovede:
    try:
        pocet = int(odpoved)
    except ValueError:
        print(f"Odpoveď '{odpoved}' preskakujem.")
        continue #toto sa sem pridalo ako oprava, aby sa preskočila odpoveď, ktorá nie je číslo
    celkom += pocet

print(f"Príde {celkom} ľudí.")

#V kolese s odpoveďou 'neviem' int spadol a do "pocet" sa nič nového neuložilo. 
#Zostala v nej jednotka z minulého kola a riadok "celkom += pocet" ju pričítal druhýkrát. U prázdnej odpovede sa rovnako pričítala trojka.

#Hláška o preskočení sa vyísala, ale preskočenie nie: program po "except" pokračoval ďalej pod "try/except".
# "continue" z skočí rovno na ďaľšie kolo, a tak sa zlá odpoveď skutočne preskočí.

#Šlo by tiež dať "celkom += pocet" do "try" hneď pod "int". Potom by sa ale do "try" dostal riadok, ktorý spadnúť nemôže a to nechceme.

#Bez opravy by program vypísal: "Príde 12 ľudí."


