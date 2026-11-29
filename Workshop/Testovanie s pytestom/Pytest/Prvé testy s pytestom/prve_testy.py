def cena_vstupenky(vek):
    if vek < 15:
        return 100
    elif vek >= 65:
        return 120
    else:
        return 180

def test_dieta_plati_100():
    assert cena_vstupenky(8) == 100

def test_dospely_plati_180():
    assert cena_vstupenky(40) == 180

def test_senior_plati_120():
    assert cena_vstupenky(70) == 120

def test_seniorska_zlava_plati_od_65():
    assert cena_vstupenky(65) == 120
    
#Asserty z minulej zložky sú teraz každý vo vlastnej funkcii. Takejto funkcii sa hovorí test. Má 3 pravidlá:
#1.PRAVIDLO: meno sa začína test_,
#2.PRAVIDLO: nemá žiadne parametre,
#3.PRAVIDLO: vo vnútri je assert.

#Za test_ sa píše, čo test overuje. Ak test raz neprejde, meno napovie, čo sa rozbilo, skôr než sa otvorí kód.
#Nikde v súbore se testy nevolajú, ale robí to pytest: nájde všetky funkcie, ktorých meno začína test_, a postupne ich zavolá.