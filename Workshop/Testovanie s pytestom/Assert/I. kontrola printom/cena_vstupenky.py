#Kino dáva zľavy podľa veku:
#Deti do 15 rokov platia 100 Kč,
#seniori od 65 rokov 120 Kč a
# ostatní 180 Kč.

def cena_vstupenky(vek):
    #if vek < 15: schválne chybne
    if vek <= 15:
        return 100
    elif vek >= 65:
        return 120
    else:
        return 180

print(cena_vstupenky(8))        # má byť 100
print(cena_vstupenky(40))       # má byť 180
print(cena_vstupenky(70))       # má byť 120

print(cena_vstupenky(65))       # má byť 120