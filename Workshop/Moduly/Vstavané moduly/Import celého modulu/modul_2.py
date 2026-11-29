#2.Spôsob ako pracovať s import: Namiesto jednej funkcie sa prenesie celý modul a funkcia sa z neho volá cez bodku:
import random

hod = random.randrange(1, 7)
print('Na kocke padlo:', hod)
print('Dnes bude:', random.choice(['zákusok', 'palacinky', 'zmrzlina']))
