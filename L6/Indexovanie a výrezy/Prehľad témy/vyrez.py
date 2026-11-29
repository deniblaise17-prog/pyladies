slovo = 'Cestovanie'
#Dvojbodka medzi 2 indexami vyberie čast textu. Druhé číslo se do výřezu nepočíta:
print(slovo[0:2])       # Cest
print(slovo[2:8])       # estova

#Keď 1.číslo .chýba, berie sa od začiatku:
print(slovo[:2])        # Cest

#Keď chýba 2.číslo, ide sa až do konce:
print(slovo[2:])        # estovanie

#Záporné indexy fungujú aj tu. Posledné 3 znaky a všetko okrem nich:
print(slovo[-3:])      # nie
print(slovo[:-3])      # Cestovanie

#Za druhou dvojbodkou sa dá pridať krok – o koľko znakov se zakaždým posunúť:
print(slovo[::2])       # Csoai

#Krok -1 jde spiatočky a otočí celý text:
print(slovo[::-1])      # einovotseC

#Pôvodný text zostáva, ako bol – výrez je nový reťazec:
print(slovo)            # Cestovanie

