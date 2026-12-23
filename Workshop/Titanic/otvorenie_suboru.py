import csv

from analyza import SUBOR

with open(SUBOR, encoding="utf-8") as f: #SUBOR je cesta k dátam a je pripravená hore v analyza.py.
    riadky = list(csv.DictReader(f))
    
#SUBOR je cesta k dátam, je pripravená v analyza.py.
#"open" otvorí súbor a "with" se postará o tom, aby sa zase zavrel.
#"csv.DictReader" číta súbor riadok po riadku a z každého riadku spraví slovník, kde kľúčom sú názvy stĺpcov.
#list z toho spraví zoznam
