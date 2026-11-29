#4. Napíš funkciu prumer(a, b, c), ktorá vráti priemer troch čísiel zaokrúhlený na jedno desetinné miesto.
def priemer(a, b, c):
    return round((a + b + c) / 3, 1)

input_a= int(input('Zadaj prvé číslo: '))
input_b = int(input('Zadaj druhé číslo: '))
input_c = int(input('Zadaj tretie číslo: '))
print('Priemer je:', priemer(input_a, input_b, input_c))
