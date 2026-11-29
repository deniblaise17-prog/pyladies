#3.Napíš funkciu vacsie(a, b), ktorá vráti vacsie z oboch čísiel. Funkciu max nepoužívaj.
def vacsie(a, b):
    if a > b:
        return a
    else:
        return b
input_a = int(input('Zadaj prvé číslo: '))
input_b = int(input('Zadaj druhé číslo: '))
print('Väčšie číslo je:', vacsie(input_a, input_b))
