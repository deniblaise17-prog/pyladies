#Napíš asserty podľa zadania. Jeden z nich neprejde. Nájdi prečo a oprav funkciu.

#Funkcie je_plnoleta vráti True, ak má človek 18 rokov alebo viac, inak False.
#Over tieto veky: 10, 17, 18, 30.
def je_plnoleta(vek):
    return vek >= 18

assert not je_plnoleta(10)
assert not je_plnoleta(17)
assert je_plnoleta(18)
assert je_plnoleta(30)

print('platí')