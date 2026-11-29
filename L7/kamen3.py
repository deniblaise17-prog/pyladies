
from random import randrange

def uklid_vstupu(text):
    return text.strip()

def tah_pocitace():
    cislo = randrange(1, 4)
    if cislo == 1:
        return "kamen"
    elif cislo == 2:
        return "nuzky"
    else:
        return "papir"

def je_platny(tah):
    return tah == "kamen" or tah == "nuzky" or tah == "papir"

def kdo_vyhral(tvuj, pocitacuv):
    if tvuj == pocitacuv:
        return "remiza"
    vyhrala_kamenem = tvuj == "kamen" and pocitacuv == "nuzky"
    vyhrala_nuzkami = tvuj == "nuzky" and pocitacuv == "papir"
    vyhrala_papirem = tvuj == "papir" and pocitacuv == "kamen"
    if vyhrala_kamenem or vyhrala_nuzkami or vyhrala_papirem:
        return "vyhra"
    else:
        return "prohra"

tvuj_tah = uklid_vstupu(input("Tvůj tah (kamen/nuzky/papir): "))

if  not je_platny(tvuj_tah): #toto je zbyte
    print("Takový tah neznám.")
else:
    pocitacuv_tah = tah_pocitace()
    print(f"Ty hraješ: {tvuj_tah}")
    print(f"Počítač hrál: {pocitacuv_tah}")
    
    vysledek = kdo_vyhral(tvuj_tah, pocitacuv_tah)
    if vysledek == "vyhra":
        print("Vyhrála jsi!")
    elif vysledek == "remiza":
        print("Remíza.")
    else:
        print("Prohrála jsi.")
        
for a in ["papir", "nuzky", "kamen"]:
    for b in ["papir", "nuzky", "kamen"]:
        print(f"{a} vs {b} => {kdo_vyhral(a, b)}")