kniha = 'Malý princ' #v fstringu môže vyť aj funkcia
stran_celkom = 320
precitane = 184

print(f'zostáva {stran_celkom - precitane} stran.')  # Zostáva 136 stran. #fstring s výpočtom
print(f'Název má {len(kniha)} znakov.')  # Název má 10 znaků. #fstring so vstavanou funkciou
print(f'Som za polovicou? {precitane > stran_celkom / 2}')    # True #fstring s porovnaním

def percenta(cast, celok): #fstring so vstavanou funkciou
    return cast / celok * 100

print(f'Prečítané: {percenta(precitane, stran_celkom)} %')