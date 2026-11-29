#Spýtaj sa, od koľkej se má odpočítávať. Potom vypisuj čísla dole až k jedničke, medzi každými dvoma počkaj sekundu, a nakoniec vypíš „Šťastný nový rok!“.
#Na čakanie použi sleep z modulu time.
from time import sleep
odpocitavanie=int(input('Do koľkej sa má odpočítavať?'))
for cislo in range(odpocitavanie, 0, -1):
    print(cislo)
    sleep(1)
print("Šťastný nový rok!")