while True:
    odpoved = input('Chceš pokračovat? (ano/nie) ')
    if odpoved == "nie": #čokoľvek iné ako 'nie', bude to považované za pokračovanie
        break
    print("Pokračujeme!")
print("Koniec.")