#Modul, ktorý importuje modul.

from random import randrange


def hod():
    return randrange(1, 7)


def hod_viacerymi_kockami(pocet):
    hody = []
    for poradie in range(pocet):
        hody.append(hod())
    return hody