#Urč polomer kruhu a vypíš jeho obvod (2 · π · r) a obsah (π · r · r), oba zaokrúhlené na dve desatinné miesta. 
#Použi zápis import math a π z modulu math.

import math
polomer = float(input('Zadaj polomer kruhu: '))
print('Obvod kruhu je', round(2 * math.pi * polomer, 2))
print('Obsah kruhu je', round(math.pi * polomer ** 2, 2))