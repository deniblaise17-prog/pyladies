# Správca osobných financií – LOGIKA
#
# Patria sem funkcie, ktoré niečo spočítajú a výsledok vrátia (return).
# Nepatrí sem input() ani print() – tie sa píšu do app.py. Vďaka tomu pôjdu funkcie z tohto súboru testovať.
#
# Začni krokem 1: cviceni/01_zaklad.md
from ukazkove_data import transakcie

def celkovy_prijem(transakcie): #súčet všetkých príjmov
    sucet = 0
    for prijem in transakcie:
        if prijem['typ'] == 'príjem':
            sucet += prijem['čiastka']
    return sucet

print('Celkový príjem:', celkovy_prijem(transakcie), 'kč')

def celkovy_vydaj(transakcie): #súčet všetkých výdavkov
    sucet = 0
    for vydaj in transakcie:
        if vydaj['typ'] == 'výdaj':
            sucet += vydaj['čiastka']
    return sucet

print('Celkový výdaj:', celkovy_vydaj(transakcie), 'kč')

def zostatok(transakcie): #rozdiel medzi príjmom a výdajom
    return celkovy_prijem(transakcie) - celkovy_vydaj(transakcie)

print('Zostatok:', zostatok(transakcie), 'kč')