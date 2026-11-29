for x in range(3):
    print(x, 'Čau')

for y in range(5):
    print('hm',y)

for z in range(4, 7):
    print('right',z)           

for a in range(0, 10, 2):
    print(a)              # párne čísla

for b in range(0, 10, 2):
    print(b+1)              # nepárne čísla

for c in range(1, 7):
    print(c, "na druhú je", c * c)

for d in range(3):
    print("v cykle:", d)
print("hotovo")              # vypíše se jednou, až cyklus doběhne

sucet = 0
for e in range(1, 5):
    sucet=sucet + e
    print(sucet)
print(sucet)

for kolo in range(1, 4):
    print("Kolo", kolo)
    for pokus in range(1, 3):
        print("  pokus", pokus)

slovo = "Ahoj"
for pismeno in slovo:
    print(pismeno)        # A, h, o, j – každé na svůj řádek