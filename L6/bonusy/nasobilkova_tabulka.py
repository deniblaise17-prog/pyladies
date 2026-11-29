#2. V lekcii 3 si vnorenými cyklami vypísala násobilkovú tabuľku. Stĺpce sa v nej rozišli, pretože dvojciferné čísla sú širšie:
# Napíš ju znovu tak, aby čísla boli pod sebou. Tabuľku rovno zväčši na 10x10, nech je rozdiel poriadne vidieť.

# Vnorené cykly i print s end poznáš z lekce 3. Nové je len to, koľko miesta každému číslu dáš.

for riadok in range(1, 11):
    for stlpec in range(1, 11):
        print(f'{riadok * stlpec:4}', end='')
    print()
    
#Každé číslo dostane 4 místa a zarovná se doprava, takže jednotky skončia pod jednotkami. 
# Nejväčšie číslo v tabuľke je 100 a na to stačia 3 miesta – štvrté spraví medzeru medzi stĺpcami.

#V lekcii 3 bolo v printe end=" ", tady medzera. Tu je end="" prázdne, pretože medzeru už obstaráva tá šírka.