#Na večierku je bar a toto je jeho cenník. Postupne:

# 1.) vypíš, koľko stojí voda,
# 2.) pridaj colu za 40 Kč,
# 3.) zdraž pivo o 5 Kč,
# 4.) vodu odeber, došla,
# 5.)vypíš celý cenník a koľko položiek v ňom je.

cenik = {"pivo": 45, "víno": 60, "džús": 35, "voda": 20}
print(f'Voda stojí {cenik["voda"]} Kč.')

cenik["cola"] = 40
cenik["pivo"] = cenik["pivo"] + 5
cenik.pop("voda")

print(cenik)
print(f'Položiek: {len(cenik)}')