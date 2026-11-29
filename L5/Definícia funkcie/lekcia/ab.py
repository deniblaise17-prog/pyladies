def oddelovac():
    print("*" * 30)

def cena_jizdenky(vek, cena):
    if vek <= 10:
        return 0
    elif vek <= 18:
        return cena / 2
    elif vek >= 65:
        return cena / 3
    else:
        return cena

print("8 let:", cena_jizdenky(8, 30))
print("10 let:", cena_jizdenky(10, 30))
print("15 let:", cena_jizdenky(15, 30))
print("40 let:", cena_jizdenky(40, 30))
print("70 let:", cena_jizdenky(70, 30))