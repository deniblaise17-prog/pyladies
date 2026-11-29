# 2.Veta z firemnej prezentácie je plná fráz. Vymeň ich za zrozumiteľné slová a výsledok vypíš:
#proaktivne -> včas implementovať -> zariadiť synergie -> spolupráca
#Výmeny rob po krokoch, nech se riadky dajú prečítať.

veta = 'Musíme proaktivne implementovať synergie naprieč tímami.'

zrozumitelne = veta.replace('proaktivne', 'hneď')
zrozumitelne = zrozumitelne.replace('implementovať', 'zariadiť')
zrozumitelne = zrozumitelne.replace('synergie', 'spoluprácu')

print(zrozumitelne)     # Musíme včas zariadiť spolupráca naprieč tímami.

#Každý replace() vracia nový reťazec, takže ďaľší se volá rovno na ňom.
#Reťaziť sa dajú i za seba na jeden riadok, u 3 výmen by ale bol dlhý cez celú obrazovku.