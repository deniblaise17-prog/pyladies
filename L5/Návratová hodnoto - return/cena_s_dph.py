def cena_s_dph(cena):
    return cena * 1.21

print('Celkom:', cena_s_dph(100) + cena_s_dph(250), 'Kč') #vypočítal to ako 350.0, čo je správne, pretože 100 * 1.21 + 250 * 1.21 = 121 + 302.5 = 423.5