#2. Napíš funkciu je_plnoleta(vek), ktorá vráti True alebo False. Spýtaj sa užívateľky na vek a podľa výsledku vypíš "Môžeš ďalej." alebo "Ešte nie.".
def je_plnoleta(vek):
    return vek >= 18

vek = int(input('Koľko máš rokov? '))
if je_plnoleta(vek):
    print('Môžeš ďalej.')
else:
    print('Ešte nie.')
    
