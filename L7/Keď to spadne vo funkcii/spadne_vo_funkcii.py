def priemer(sucet, pocet):
    return sucet / pocet

def vypis_priemer(nazov, sucet, pocet):
    vysledok = priemer(sucet, pocet)
    print(f"{nazov}: {vysledok:.1f}")

vypis_priemer('január', 120, 4)
#vypis_priemer('február', 0, 0)
vypis_priemer('február', 90, 3) 