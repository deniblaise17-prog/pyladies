#Za assert je možné napísat akúkoľvek podmienku, podobne ako pri if. V testoch sa najčastejšie objeví týchto pár tvarov:

# Všetky asserty platia, takže se vypíše len posledný riadok.
def pozdrav(meno):
    return f'Ahoj, {meno}!'

def je_parne(cislo):
    return cislo % 2 == 0

def kladne_cislo(cisla):
    vysledok = []
    for cislo in cisla:
        if cislo > 0:
            vysledok.append(cislo)
    return vysledok

#Rovná sa je najčastejší tvar. Porovnať ide číslo, text aj zoznam.
assert pozdrav('Jana') == 'Ahoj, Jana!'
assert kladne_cislo([3, -1, 0, 5]) == [3, 5]
assert kladne_cislo([]) == []

print('Prvé tri kontroly prešli.')

#Funkcia vracia True alebo False. Stačí napísať volanie, porovnanie s True nie je potrebné. Pred False sa používa pred volaním not.
assert je_parne(4)
assert not je_parne(7)

print('Druhé dve kontroly prešli.')

#Ďaľšie moňosti pre assert sú: časť textu v dlhšom textu alebo položka v zozname:
assert 'Jana' in pozdrav('Jana')
assert 5 in kladne_cislo([3, -1, 0, 5])

print ('Ďaľšie dve kontroly prešli.')

#Assert ide použiť aj na kontrolu dĺžky:
assert len(kladne_cislo([3, -1, 0, 5])) == 2
print('Platí.')



