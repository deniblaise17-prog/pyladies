#Oba slovník aj zoznam držia viac hodnôt, ale lišia a podľa toho ako sa k hodnotám dostať: 
# v zozname – hodnoty stoja v poradí a siaha sa na ne indexom 0, 1, 2…
# slovník – každá hodnota má kľúč, ktorý si zvolíme, a siaha se podľa neho.

# napr. prístup  k rovnakým dátumom oboma spôsobmi:
# Koľko rokov má Denisa?

# prístup v zozname: Potrebujeme vedieť, že Denisa je druhá, tj. má index 1. Nejde to spoznať zo zoznamu:
veky_zoznam = [32, 34, 66]
print(veky_zoznam[1])   # 34

# prístup v slovníku: Pýtame sa rovno na Denisu:
veky_slovnik = {"Diana": 32, "Deni": 34, "Betka": 66}
print(veky_slovnik["Deni"])   # 34

#Index se navíc posouvá. Když Anna odejde, Petra je najednou první:
veky_zoznam.pop(0)
print(veky_zoznam[1])   # 66 –  už je to Betka

#Kľúč zostáva, nech sa v slovníku deje čokoľvek:
veky_slovnik.pop('Diana')
print(veky_slovnik['Deni'])    # 34

