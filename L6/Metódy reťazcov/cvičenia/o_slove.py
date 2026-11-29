#Spýtaj sa na slovo a vypiš o ňom 4 riadky:
# - slovo veľkými písmenami,
# - slovo malými písmenami,
# - dĺžka slova,
# - počet výskytov písmena "a".

slovo = input("Zadaj slovo: ")
print(slovo.upper())
print(slovo.lower())
print(len(slovo))
print(slovo.count('a'))