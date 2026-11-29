def ohodnot_znamku(znamka):
    if znamka == 1:
        return 'Výborne'
    elif znamka == 2:
        return 'Chválitebne'
    elif znamka == 3:
        return 'Dobre'
    else:
        return 'Ešte zaberieme'

hodnotenie = ohodnot_znamku(1)
print("Na vysvedčení bude:", hodnotenie)