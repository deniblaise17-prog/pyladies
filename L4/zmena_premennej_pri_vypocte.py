dlzka = 76
strihnutie = 0
while dlzka > 0.5:
    dlzka = dlzka / 2       # meníme premennú z podmínky
    strihnutie = strihnutie + 1
    print('strihnutie', strihnutie, '– dĺžka:', dlzka, 'cm')
print('Počet strihnutí:', strihnutie)