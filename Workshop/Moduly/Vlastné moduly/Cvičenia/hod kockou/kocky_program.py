#Vytvor súbor kocky.py s funkciami:
#hod() vráti náhodné číslo od 1 do 6 hod_viac(pocet) vráti zoznam s toľkými hodmi, aký je počet

#Modul kocky.py si sám importuje randrange z modulu random. Moduly môžu importovať ďalšie moduly, rovnako ako programy.
#Spýtaj sa, koľkými kockami je treba hodiť, hoď nimi a vypíš všetky hody a ich súčet.

from kocky import hod_viacerymi_kockami

pocet = int(input('Koľkými kockami hodíme? '))
hody = hod_viacerymi_kockami(pocet)

print('Padlo:', hody)
print('Súčet:', sum(hody))