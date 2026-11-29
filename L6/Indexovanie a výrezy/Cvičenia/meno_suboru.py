#4. Spýtaj sa na meno súboru a vypíš, či je to obrázok, tedy či končí na .png
subor=input('Ako sa súbor volá?')

if subor.endswith('.png'):
    print('Toto je obrázok.')
else:
    print('Toto nie je obrázok.')