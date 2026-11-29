#7.Ptej se "Jméno: " a každé jméno vypiš. 
#Když uživatel nic nenapíše a jen zmáčkne Enter, přeskoč výpis příkazem continue. 
#Cyklus ukonči, když uživatel napíše "konec". (Prázdná odpověď z inputu je prázdný text: "")
while True:
    meno = input('meno: ')
    if meno == 'koniec':
        break
    if meno == '':
        continue
    print(meno)
print('KONIEC.')