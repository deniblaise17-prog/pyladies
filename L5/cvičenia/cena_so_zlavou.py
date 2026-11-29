#1.Napíš funkciu cena_po_zlave(cena, cena_po_zlave), ktorá vráti cenu zníženú o zľavu v percentách.
# cena_po_zlave(200, 25) vráti 150.0. Vypíš cenu 200 Kč so zľavou 25 % a cenu 1200 Kč so zľavou 10 %.

def cena_po_zlave(cena, zlava):
    return cena - (cena * zlava / 100)

print("Cena so zľavou 25 %:", cena_po_zlave(200, 25))
print("Cena so zľavou 10 %:", cena_po_zlave(1200, 10))