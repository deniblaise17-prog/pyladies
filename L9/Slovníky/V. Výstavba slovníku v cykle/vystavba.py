#Slovník môže byť prázdny. Píše se ako prázdne zložené zátvorky:
hlasy = {}
print(hlasy)            # {}
print(len(hlasy))       # 0

#Preveď zoznam dvojíc na slovník:
zoznam_darcekov = [('Deni', 'denný krém'), ('Betka', 'opaľovací krém'), ('Diana', 'pena do kúpeľa')]

darceky = {}
for meno, darcek in zoznam_darcekov:
    darceky[meno] = darcek

print(darceky)            # {'Deni': 'denný krém', 'Betka': 'opaľovací krém', 'Diana': 'pena do kúpeľa'}
print(darceky['Betka'])   # opaľovací krém


#Takto sa spočíta počet písmen jednotlivých mien:
hostia = ["Deni", "Petr", "Ivan"]

dlzky = {}
for meno in hostia:
    dlzky[meno] = len(meno)

print(dlzky)            # {'Deni': 4, 'Petr': 4, 'Ivan': 4}

#Kľúče môžu byť aj čísla. Na začiatku cesty nesedí na žiadnom mieste v kupé nikdo:
v_kupe = {}
for sedacka in range(1, 7):
    v_kupe[sedacka] = 0

print(v_kupe)          # {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

#Slovník ide postaviť aj z textu. Metóda split vracia zoznam a ten se dá rozbaliť stejně jako n-tice:
sprava = "Deni:medovník, Betka:veterník, Fero:sacherova torta, Bohuško:medovina"

darceky = {}
for odpoved in sprava.split(", "):
    meno, darcek = odpoved.split(":")
    darceky[meno] = darcek

print(darceky)            # {'Deni': 'medovník', 'Betka': 'veterník', 'Fero': 'sacherova torta', 'Bohuško': 'medovina'}






