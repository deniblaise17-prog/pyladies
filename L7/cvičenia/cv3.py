#3.Spusť súbor (Run), prečítaj hlášku a chybu oprav.
#Program má vypísať každú číslicu PINu na vlastný riadok a pod tým ich súčet.
#Všimni si, koľko riadkov se vypísalo, než to spadlo.
def cislica_na(pin, pozicia):
    return int(pin[pozicia])

pin = '779'
sucet = 0

for i in range(len(pin) ):
    cislica = cislica_na(pin, i)
    sucet = sucet + cislica
    print(f"{i + 1}. číslice: {cislica}")

print(f'Součet: {sucet}')
#funkcia ktorá sčíta dve číslice a vráti ich súčet


          