#5. Napíš funkciu hodnotenie(body), ktorá vráti "prešla" pro 50 a viac bodov a "neprešla" pro menej.
#   Potom sa v cykle while pýtaj na body tak dlho, pokým uživateľ nezadá -1, a u každého zadania vypíš hodnotenie.
def hodnotenie(body):
    if body >= 50:
        return 'prešla'
    else:
        return 'neprešla'
input = int(input('Koľko si dostala bodov? '))
print ('Test si', hodnotenie(input))