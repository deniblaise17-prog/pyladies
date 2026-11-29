def vypis_dph(cena):
    print(cena * 1.21)

def spocitaj_dph(cena):
    return cena * 1.21

vypis_dph(100)
print(spocitaj_dph(100)) #dve rôzne funkcie, jedna VYPÍŠE hodnotu, druhá VRÁTI hodnotu, ktorú môžeme použiť ďalej

s_printom = vypis_dph(100)
s_returnom = spocitaj_dph(100)

print('z vypis_dph:', s_printom) #funkcia vypis_dph číslo vypísala, ale von nič nepredala – a keď funkcia nemá return, vracia Python práve None (teda „nič"). 
print('zo spocitaj_dph:', s_returnom)
#print(s_printom + 50)     # TypeError
print(s_returnom + 50)    # 171.0

print('Cena s DPH:', spocitaj_dph(100), 'Kč')
print('Dohromady:', spocitaj_dph(100) + spocitaj_dph(250), 'Kč') #vypočítal to ako 350.0, čo je správne, pretože 100 * 1.21 + 250 * 1.21 = 121 + 302.5 = 423.5

print(round(spocitaj_dph(99.9), 2))

if spocitaj_dph(1000) > 1000:
    print('Toto už je na drahšiu objednávku.')