#Spusť súbor (Run), prečítaj hlášku a chybu oprav.
#Program má spočítať priemer známok.

znamky = "13245"

sucet = 0
pocet = 0

for znak in znamky:
    sucet = sucet + int(znak)
    pocet = pocet + 1

print(f'Priemer známok: {sucet / pocet:.1f}')