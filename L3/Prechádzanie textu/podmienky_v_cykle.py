for cislo in range(1, 11):
    if cislo % 2 == 0:
        print(cislo)          # 2, 4, 6, 8, 10

pocet = 0
for cislo in range(1, 21):
    if cislo % 2 == 0:
        pocet = pocet + 1
print("párnych čísel:", pocet)     # 10

slovo = "ananas"
samohlasky = 0
for pismeno in slovo:
    if pismeno in "aeiou":
        samohlasky = samohlasky + 1
print("počet samohlások:", samohlasky)  # 3