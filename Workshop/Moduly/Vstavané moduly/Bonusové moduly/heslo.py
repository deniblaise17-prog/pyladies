#Vyrob náhodné heslo s 12 znakmi z písmen a číslic v reťazci znaky.
#V cykle pridávaj po jednom znaku, ktorý vyberieš funkciou choice – tá vie vyberať aj z reťazca.
from random import choice
znaky = 'abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789'
heslo = ''
for znak in range(12):
    heslo += choice(znaky)
print(heslo)
