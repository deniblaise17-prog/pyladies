#4.Napíš funkciu odpocet(od), ktorá odpočíta od zadaného čísla dole k 1 a nakoniec vypíše 'TERAZ!'.
# Zavolaj ju pre 3 a pre 5. krok. Krok v range ide nastaviť aj tak, aby se počítalo dole.
def odpocet(od):
    for cislo in range(od, 0, -1):
        print(cislo)
    print('TERAZ!')

odpocet(3)
odpocet(5)
