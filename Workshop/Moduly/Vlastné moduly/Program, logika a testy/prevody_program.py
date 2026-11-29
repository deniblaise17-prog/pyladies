from prevody import na_celsia, na_fahrenheity

print('Prevodník teplôt')
smer = input('Previesť na C, nebo na F?  ').strip().upper()
hodnota = float(input('Teplota: '))

if smer == 'F':
    print(f"{hodnota} °C je {round(na_fahrenheity(hodnota), 1)} °F.")
elif smer == 'C':
    print(f"{hodnota} °F je {round(na_celsia(hodnota), 1)} °C.")
else:
    print('Napiš C, nebo F.')