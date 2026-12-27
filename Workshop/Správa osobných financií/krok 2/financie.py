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

#KROK 2:
#Napíš funkciu, ktorá poskládá z údajov slovník, pridá ho na koniec zoznamu a vráti ho.
def pridaj_transakciu(transakcie, typ, čiastka, popis):
    nova_transakcia = {
        'typ': typ,
        'čiastka': čiastka,
        'popis': popis
    }
    transakcie.append(nova_transakcia)
    return transakcie

pridaj_transakciu(transakcie, 'príjem', 1000, 'bonus')

for t in transakcie:
    print(f'{t["typ"]:<8} {t["čiastka"]:<8} Kč {t["popis"]}')

#for t in transakcie: vezme jednu transakciu po druhej, takže každá je na vlastnom riadku
#{t["typ"]:<8} zarovná typ doľava na šírku 8 znakov
#{t["čiastka"]:>8} zarovná čiastku doprava, takže čísla sú pod sebou

#Napíš funkciu, ktorá odstráni transakciu s daným pořadovým číslem a vrátí ju; když taková není, vrátí None a seznam nechá být