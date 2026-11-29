hostia = ['Anna', 'Petra', 'Jana', 'Adéla']
#Cyklus for prechádza zoznam rovnako ako reťazec. Miesto znakov dostaneš po jednej položke zoznamu.
#Pozvánky sú hotové na dva riadky:
for host in hostia:
    print(f'Milá {host}, príď v sobotu na večierok!')

#prepísanie cyklu pomocou "range" a indexu:
for i in range(len(hostia)):
    print(f'Milá {hostia[i]}, príď v sobotu na večierok!')
    
#Koľkým hosťkám sa meno začína na A? 
# V lekcii 3 sme počítali párne čísla v range: premenná začne na 0 a v cykle sa jej přičíta jedotka zakaždým, keď platí podmienka.
# Takejto premennej sa hovorí "počítadlo". 
# V zozname to funguje rovnako, len miesto čísiel prechádzame mená:

zacina_na_A = 0

for host in hostia:
    if host[0] == "A":
        zacina_na_A = zacina_na_A + 1

print(f'počet mien začínajúcich na A: {zacina_na_A}')     # počet mien začínajúcich na A: 2

#prepísanie cyklu pomocou "range" a indexu:
zacina_na_A = 0
for i in range(len(hostia)):
    if hostia[i][0] == "A":
        zacina_na_A = zacina_na_A + 1

print(f'počet mien začínajúcich na A: {zacina_na_A}')     # počet mien začínajúcich na A: 2