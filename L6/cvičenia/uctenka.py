#2.Vypíš účtenku tak, aby ceny boly pod sebou: názov zarovnaný doľava na 12 miest, cena doprava na 8 miest s dvoma desetinnými miestami. 
# Na koniec pridaj riadok so súčtom.
#Keď je súčet vyšší než 150 Kč, pridaj ešte riadok so zľavou 10%  a riadok s cenou po zľave.
polozka1 = 'káva'
cena1 = 59
polozka2 = 'torta'
cena2 = 84.5
polozka3 = 'čaj'
cena3 = 45

def riadok(nazov, ciastka):
    print(f'{nazov:12}{ciastka:8.2f}')

riadok(polozka1, cena1)
riadok(polozka2, cena2)
riadok(polozka3, cena3)

sucet = cena1 + cena2 + cena3
riadok('súčet', sucet)

if sucet > 150:
    zlava = sucet * 0.1
    riadok('zlava', zlava)
    riadok('k platbe', sucet - zlava)
