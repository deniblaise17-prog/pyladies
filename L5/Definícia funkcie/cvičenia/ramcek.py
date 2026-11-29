#2. Napíš funkciu ramcek, ktorá má na vstupu reťazec. 
#Vypíše riadok hviezdičiek, pod neho ten text a pod neho ďaľší riadok hviezdičiek.
#Zavolaj ju pre dva rôzne texty.
#Môžeš v nej použiť oddelovac() z prvej úlohy – skopíruj si jeho definíciu sem hore, súbory sa navzájom nevidia.
def oddelovac ():
    print('*' * 30)
    
def ramcek (string):
    oddelovac ()
    print(string)
    oddelovac ()

ramcek('Je pekná jeseň.')
ramcek('Mama skvelo varí.')