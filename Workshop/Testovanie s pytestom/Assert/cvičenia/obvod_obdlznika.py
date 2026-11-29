#Funkcia na výpočet obvodu obdĺžnika.
#Napíš 3 asserty, ktoré overia, že správnosť výpočtu. Výsledky spočítaj samostatne, nie funkciou.
def obvod(a, b):
    return 2 * a + 2 * b

assert obvod(3, 4) == 14
assert obvod(5, 6) == 22
assert obvod(1, 1) == 4

print ('platí')