#1. Cyklem vypiš čísla od 1 do 10, každé na svůj řádek.
for i in range(1, 11):
    print(i)
    
#2. Cyklem vypiš pětkrát text "PyLadies".
for j in range(5):
    print("PyLadies")

#3. Cyklem vypiš násobky tří od 3 do 30 (tedy 3, 6, 9, ... až 30).
for k in range(3, 31, 3):
    print(k)

#4. Spočítej součet všech čísel od 1 do 100 pomocí cyklu for (ne funkcí sum) a výsledek vypiš.
sum=0
for x in range(1, 101):
    sum = sum + x
print(sum)

#5. Uživatel zadá číslo. Cyklem vypiš jeho malou násobilku – tedy cislo * 1 až cislo * 10, každý řádek třeba "7 * 3 = 21".
y = int(input('zadaj číslo: '))
for z in range(1, 11):
    print(y, "*", z, "=", y * z)

#B1. Uživatel zadá číslo N. Spočítej cyklem jeho faktoriál – tedy 1 * 2 * 3 * ... * N – a výsledek vypiš. (Faktoriál z 5 je 120.)
n = int(input('zadaj číslo: '))
faktorial = 1
for i in range(1, n + 1):
    faktorial = faktorial * i
print(faktorial)

#B2. Spočítej cyklem součet všech sudých čísel od 1 do 100 a vypiš ho.
sucet = 0
for a in range (0, 101, 2):
    sucet = sucet + a
print(sucet)

#B3. Uživatel zadá počáteční částku na spořicím účtu. 
#Úrok je 5 % ročně. Spočítej cyklem, kolik na účtu bude po deseti letech (každý rok se částka vynásobí 1.05),
#a výsledek vypiš.
zaciatok= 1000
for rok in range(10):
    zaciatok = zaciatok * 1.05
print(zaciatok)