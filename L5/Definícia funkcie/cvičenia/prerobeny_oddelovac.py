#5. Prerob oddelovač z predošlej úlohy tak, aby šlo pri volaní vybrať znak a dĺžku riadku.
# Keď se nevyberie nič, nech vypíše 30 hviezdiček ako predtým.
# Funkcia musí zvládnúť všetky tri volania: oddelovac() oddelovac("=") oddelovac("-", 10)
def oddelovac(znak="*", dlzka=30):
    print(znak * dlzka)

oddelovac()
oddelovac("=")
oddelovac("-", 10)