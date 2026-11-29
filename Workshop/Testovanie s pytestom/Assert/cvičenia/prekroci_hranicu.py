#Napíš asserty podľa zadania. Mysli aj na prázdny zoznam.

#Funkcia drahé dostane zoznam cien a hranic. Vráti nový zoznam len s cenami, ktoré sú vyššie než hranica. Poradie zostane rovnaké.
#drahe([50, 300, 120, 80], 100) → [300, 120]
def drahe(ceny, hranice):
    vysledok = []
    for cena in ceny:
        if cena > hranice:
            vysledok.append(cena)
    return vysledok

#Sem napíš asserty. Over aspoň:
# - příklad zo zadania
assert drahe([50, 300, 120, 80], 100) == [300, 120]

# - zoznam, v ktorom nie je žiadna drahá cena
assert drahe([10, 20, 30], 100) == []

# - prázdny zoznam
assert drahe([], 100) == []

# - cenu, ktorá sa hranici presne rovná
assert drahe([100, 101], 100) == [101]

print('Hotovo, všetky asserty platia.')

#Prázdny zoznam a zoznam bez drahých cien vyzerajú ako zbytočné prípady, ale funkcie, ktoré si s nimi neporadia, sú pritom časté:
#napríklad funkcia, ktorá počíta priemer a delí dĺžkou zoznamu -> prázdny zoznam skončí delením nulou.

#Poslední assert hlídá hranici. Zadání říká „vyšší než“, takže stovka do výsledku nepatří a 101 ano.




