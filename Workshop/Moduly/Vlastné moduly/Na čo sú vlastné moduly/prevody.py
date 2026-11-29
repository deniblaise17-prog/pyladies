# Modul s prevodmi jednotiek.
#
# Tento súbor sa nespoúšťa, je to modul.
# Iné súbory si z neho berú funkcie pomocou import. Preto sú tu len funkcie a žiadny input() ani print() mimo nich.

def na_fahrenheity(celsia):
    '''Prevedie teplotu zo stupňov Celsia na stupne Fahrenheita.'''
    return celsia * 9 / 5 + 32


def na_celsia(fahrenheity):
    '''Prevedie teplotu zo stupňov Fahrenheita na stupne Celsia.'''
    return (fahrenheity - 32) * 5 / 9


def mile_na_km(mile):
    '''Prevedie míle na kilometre, zaokrouhlí na jedno desetinné místo.'''
    return round(mile * 1.609, 1)