soubor = 'prezentacia.pdf'

print(soubor.endswith('.pdf'))      # True
print(soubor.startswith('prez'))    # True

#Hodí se to v podmínce:
if soubor.endswith('.pdf'):
    print('Toto je PDF.')
