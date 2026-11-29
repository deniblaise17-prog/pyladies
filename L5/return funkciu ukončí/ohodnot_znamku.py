#Funkcia môže mať returniv viac. Použije se ten, ku ktorému program dôjde ako k prvnému – takto si funkcia vyberá z niekoľkých odpovedí:
def ohodnot_znamku(znamka):
    if znamka == 1:
        return 'Výborne'
    elif znamka == 2:
        return 'Chválitebne'
    elif znamka == 3:
        return 'Dobre'
    else:
        return 'Ešte zaberieme'

for znamka in range(1, 6):
    print(znamka, "->", ohodnot_znamku(znamka))
    
