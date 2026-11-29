#2. Spýtaj sa na slovo a vypíš jeho posledné 3 znaky. Keď je slovo kratšie než 3 znaky, vypíš miesto toho, že je prikrátke.
#Dĺžku zmeriaš len() z lekcie 3, rozhodneš se podmienkou z lekcie 2.
slovo=input('Aké je slovo?')

if len(slovo) > 3:
    print(slovo[-3:])
else:
    print('Slovo je prikrátke.')