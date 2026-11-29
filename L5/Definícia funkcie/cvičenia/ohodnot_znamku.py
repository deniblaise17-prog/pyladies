#3.Napíš funkciu ohodnot_znamku, ktorá má na vstupe celé číslo a vypíše:
# 1 → 'výborne', 2 → 'chvalitebne', 3 → 'dobre', čokoľvek  iné → 'ešte zaberieme'.
# Zavolaj ju v cykle for pro známky 1 až 5.
def ohodnot_znamku(znamka):
    if znamka == 1:
        print('výborne')
    elif znamka == 2:
        print('chválitebne')
    elif znamka == 3:
        print('dobre')
    else:
        print('ešte zaberieme')

for znamka in range(1, 5):
    ohodnot_znamku(znamka)