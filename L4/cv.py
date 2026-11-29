#1. Odpočítávej cyklem while od 10 do 1 a nakonec vypiš "Start!".
a = 10
while a >= 1:
    print(a)
    a = a - 1
print('Štart!')

#2.Začni s číslem 1 a v cyklu ho pořád zdvojnásobuj. Zastav se, jakmile přesáhne 1000, a vypiš, kolikrát jsi ho zdvojnásobila.
b = 90
pocet_zdvojnasobeni = 0
while b <= 1000:
    b = b * 2
    pocet_zdvojnasobeni = pocet_zdvojnasobeni + 1
print('Číslo', b, 'bolo získané po zdvojnásobení', pocet_zdvojnasobeni, 'krát.')

