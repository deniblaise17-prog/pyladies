# Wordle – LOGIKA
#
# Sem piš funkce s pravidly hry. Dostanou data a výsledek vrátí (return).
# Nepatří sem žádný input() ani print(), ty piš do wordle.py.
# Díky tomu půjdou funkce z tohohle souboru testovat.
#
# Začni krokem 1: cviceni/01_jeden_pokus.md

DELKA_SLOVA = 5
POCET_POKUSU = 6

def test_uhodnute_slovo():
    assert logika.vyhodnot("panna", "panna") == [S, S, S, S, S]

def test_zadna_shoda():
    assert logika.vyhodnot("mléko", "sušit") == [N, N, N, N, N]

def test_pismeno_na_jinem_miste():
    assert logika.vyhodnot("kabát", "kočka") == [S, J, N, N, N]

def test_diakritika_je_jine_pismeno():
    assert logika.vyhodnot("město", "mesto") == [S, N, S, S, S]

#seznam pěti řetězců, jeden pro každé písmeno hádaného slova
def vyhodnot(hadane, tajne_slovo):
    vysledek = []
    for i in range(DELKA_SLOVA):
        if hadane[i] == tajne_slovo[i]:
            vysledek.append("spravne")
        elif hadane[i] in tajne_slovo:
            vysledek.append("jinde")
        else:
            vysledek.append("neni")
    return vysledek

vyhodnot("kabát", "kočka")
# ["spravne", "jinde", "neni", "neni", "neni"]
