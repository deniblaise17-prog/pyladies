#2. Napíš funkciu ucet(cena, pocet), ktorá vypíše riadok účtenky: počet kusov, cena kusu a celková cena. 
#   Napríklad ucet(25, 4) vypíše: 4 x 25 Kč = 100 Kč
def ucet(cena, pocet):
    print(pocet, 'x', cena, 'Kč =', cena * pocet, 'Kč')

ucet(13, 8)
ucet(218, 9)