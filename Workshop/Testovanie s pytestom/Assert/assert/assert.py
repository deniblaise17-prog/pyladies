#ak neplatí podmienka za printom, program spadne s chybou AssertionError

def cena_vstupenky(vek):
    if vek < 15:
        return 100
   # elif vek > 65: schvýlne zle -> assertion error
    elif vek >= 65:  
        return 120
    else:
        return 180

assert cena_vstupenky(8) == 100
assert cena_vstupenky(40) == 180
assert cena_vstupenky(70) == 120
print('Prvé tri kontroly prešli.')

assert cena_vstupenky(65) == 120
print('Štvrtá kontrola prešla.')