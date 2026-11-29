hostia = ['Betka', 'Denisa', 'Petr']
#Zápis "in" poznáme z lekcií 3 a 6, kde program hľadal písmeno v texte. Rovnako zistí, či je hodnota v zoznamu, a vráti True alebo False:
print('Petr' in hostia)             # True
print('Karel' in hostia)             # False

#opačne:
print('Diana' not in hostia)         # True

#Pozor, toto "in" nie je to isté ako "in v cykle for".
# Vo for in precháza zoznam po jednej položke, tu sa len pýta, či v ňom hodnota je.
if 'Anna' in hostia:
    print('Anna je pozvaná.')       # Anna je pozvaná.
else:
    print('Anna nie je pozvaná.')   # Anna nie je pozvaná.

#V reťazci "in" hľadá aj kus textu. V zozname porovnáva celé položky:
print('Pet' in 'Petr')             # True
print('Pet' in hostia)               # False

