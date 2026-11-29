c1  = int(input("zadaj prvé číslo: "))
c2  = int(input("zadaj druhé číslo: "))
print(max(c1, c2))

sekundy = int(input("zadaj počet sekúnd: "))
minuty = sekundy // 60
hodiny = sekundy // 3600
print (hodiny, minuty, sekundy)

sekundy = int(input("Zadej počet sekund: "))
hodiny = sekundy // 3600            # kolik celých hodin
minuty = sekundy % 3600 // 60       # ze zbytku kolik celých minut
zbyle = sekundy % 60                # a co zbyde jsou sekundy
print(hodiny, minuty, zbyle, sep=":")   # pro 3661 vypíše 1:1:1

print (sum(range(1,10))) #súčet čísel od 1 do 11

meno="denisa"
print(len(meno))

print(abs(4-11))
print(round(2.71828))
print(round(2.71828,1))

a = 17
b = 4
c = 23
print(max(a,b,c))
print(min(a,b,c))


