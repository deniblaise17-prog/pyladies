slovo = 'PyLadies'
#Počíta sa od 0, takže 1. písmeno má index 0:
print(slovo[0])     # P
print(slovo[1])     # y
print(slovo[2])     # L

#Posledný index je preto o 1 menší než dĺžka:
print(len(slovo))   # 8
print(slovo[7])     # s

#Od konca sa dá počítať záporne a je to kratšie:
print(slovo[-1])    # s
print(slovo[-2])    # e

#Index ide dosadiť aj z premennej alebo z výpočtu:
pozicia = 3
print(slovo[pozicia])            # a
print(slovo[len(slovo) - 1])     # s

#Index, ktorý v textu nie je, skončí chybou IndexError:
print(slovo[8])





