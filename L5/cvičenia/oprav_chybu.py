#6. Oprav kód a súbor spusť (Run). V tejto funkci je chyba. Spusť súbor, prečítaj si hlášku a funkciu oprav. Zvyšok programu nechaj tak, ako je.
def obvod_stvorca(strana):
    return strana * 4

celkom = obvod_stvorca(3) + obvod_stvorca(5) #sčíta obsahy štvorcov so stranami 3 a 5
print('Súčet obsahov štvorcov:', celkom)