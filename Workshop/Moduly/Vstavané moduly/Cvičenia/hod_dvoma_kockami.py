#Hoď dvoma kockami (každá má čísla 1 až 6) a vypíš obe čísla aj ich súčet. Použi randrange z modulu random. 
#Ukážka výstupu: Padlo 3 a 5, dohromady 8.

from random import randrange
kocka1 = randrange(1, 7)
kocka2 = randrange(1, 7)
sucet = kocka1 + kocka2

print(f'Padlo {kocka1} a {kocka2}, dohromady {sucet}.')