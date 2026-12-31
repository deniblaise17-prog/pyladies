#KROK 1:
#Na konci tohot kroku program načíta dáta a ukáže, čo v nich je:

#Počet pasažierov: ???
#Stĺpce: ['PassengerId', 'Survived', 'Pclass', ...]
#{'PassengerId': '1', 'Survived': '0', 'Pclass': '3', ...}
#Otázniky v ukáźkach nahradíme číslom, které dostaneme. Odpovede v zadaní nie sú, zistíme ich z dát.

#"CSV" je tabuľka uložená v textovom súbore. Otvor si "Titanic-Dataset.csv" vo VS Code: 
#v prvom riadku sú názvy stĺpcov a v každom ďaľšom riadku je jeden pasažér.

#Python vie takýto súbor prečítať modulom "csv", ktorý je jeho súčasťou, takže nic neinštalujeme:

import csv

from analyza import SUBOR

with open(SUBOR, encoding="utf-8") as f: #SUBOR je cesta k dátam a je pripravená hore v analyza.py.
    riadky = list(csv.DictReader(f))
    
#SUBOR je cesta k dátam, je pripravená v analyza.py.
#"open" otvorí súbor a "with" se postará o tom, aby sa zase zavrel.
#"csv.DictReader" číta súbor riadok po riadku a z každého riadku spraví slovník, kde kľúčom sú názvy stĺpcov.
#list z toho spraví zoznam.

#KROK 3:
#Na konci tohTO kroku budeme vidieť, koľkoroční ľudia na Titaniku cestovali:
#priemerný vek: ??
#vek najstaršieho pasažiera: ??
#vek najmladšieho pasažiera:

#KROK 4:
#Titanic bol rozdelený 3 triedy a lístok na každú mal inú cenu.
#Spočítame priemerné ceny lístkov v jednotlivých triedach:
#1. tr.:  ??.? £
#2. tr.:  ??.? £
#3. tr.:  ??.? £
#Cena najdrahšieho lístka: ???.? £
#Počet pasažierov cestujúcich zadarmo: ?? ľudí

#KROK 5:
#Zisti ako sa pasažieri volali a kým boli. Mená v súbore majú pevný tvar: "Priezvisko, Titul., krstné meno". 
#Tituly:
  #Mr: ???
  #Mrs: ???
  
#Najčastejšie mužské mená:
  #?????: ??







