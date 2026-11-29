#1. Vypíš diplom v rámečku z hvězdiček:

#************************** * Deni Blaise * * Python pre začiatočníkov * **************************

#Rámček musí byť presne tak široký, ako je potreba. Keď meno alebo názov kurzu vymeníš za dlhšie, musí se prispôsobiť sám –
# šírku teda spočítaj, nepíš ji natvrdo.
meno = 'Deni Blaise'
kurz = 'Python pre začiatočníkov'

#Nejdlhší z oboch riadkov určuje šírku vnútrajšku. Ku každému riadku patrí ešte hviezdička a medzera z oboch strán, teda 4 znaky navyše.
vnutrajsok = max(len(meno), len(kurz))
sirka = vnutrajsok + 4

print('*' * sirka)
print(f'* {meno:{vnutrajsok}} *')
print(f'* {kurz:{vnutrajsok}} *')
print('*' * sirka)