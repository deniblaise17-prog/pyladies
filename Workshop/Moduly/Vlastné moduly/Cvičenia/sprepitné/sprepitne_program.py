#Uprav kód podľa zadania a súbor spusť (Run).
#Program má počítať sprepitné. Funguje, ale logika a program sú v jednom súbore. Rozdeľ ich:

#V zložke "cviceni" vytvor nový súbor sprepitne.py (pravým tlačítkom na zložku → New File).
#Presuň doň obe funkcie.

#Obe funkcie sem importuj a skontroluj, či program robí to isté, ako predtým.

from sprepitne import celkom, sprepitne

ciastka = int(input('Koľko stál obed? '))
percenta = int(input('Koľko percent je sprepitné? '))

print(f'Sprepitné: {sprepitne(ciastka, percenta)} Kč')
print(f'Celkom zaplatíš: {celkom(ciastka, percenta)} Kč')