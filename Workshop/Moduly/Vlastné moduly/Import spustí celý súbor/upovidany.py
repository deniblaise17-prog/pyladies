# Ukážkový modul, ktorý se správa zle.
# Importuje ho 03_import_spusti_cely_soubor.py.


def pozdrav(meno):
    return f'Ahoj, {meno}!'


# Tento riadok nie je vo funkcii. Spustí sa pri každom importe.
print('Toto vypísal modul upovidany, napriek tomu, že nebola zadaná požiadavka.')