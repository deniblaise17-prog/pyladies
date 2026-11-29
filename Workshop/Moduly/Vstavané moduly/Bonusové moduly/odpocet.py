#Vypíš, koľko dní zostáva do Štedrého dňa. 
#Pomôcka: date z modulu datetime: date(2026, 12, 24) vytvorí dátum 24. 12. 2026 
#         date.today() je dnešné dátum
#Dva dátumy sa dajú od seba odčítať. Výsledok má hodnotu .days, ve ktorom je počet dní.

from datetime import date
dnes = date.today()
stedry_den = date(2026, 12, 24)
zostava = (stedry_den - dnes).days
print(f'Zostáva {zostava} dní do Štedrého dňa.')
