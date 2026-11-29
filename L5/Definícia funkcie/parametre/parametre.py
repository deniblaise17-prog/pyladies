#V minulom súbore bola hranice 8 napevno v tele funkce. 
#Keď si ju chceme vybrať až pri volaní, pridáme druhý parametr:
def skontroluj_heslo(heslo, min_dlzka):
    if len(heslo) < min_dlzka:
        print(heslo, '– prikrátke')
    else:
        print(heslo, '– pridlhé')

skontroluj_heslo('pyLadies', 8)
skontroluj_heslo('pyLadies', 20)