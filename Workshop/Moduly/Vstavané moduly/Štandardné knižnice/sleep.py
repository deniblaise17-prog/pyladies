#time – napríklad sleep, ktoré program na chvíľu uspia

from time import sleep

for cislo in range(3, 0, -1):
    print(cislo)
    sleep(1)            # počkaj jednu sekundu
print('Štart!')


