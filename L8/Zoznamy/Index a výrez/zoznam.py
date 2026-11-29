hostia = ["Anna", "Petra", "Jana", "Eva", "Marie", "Lucie"]
print(hostia)            # ['Anna', 'Petra', 'Jana', 'Eva', 'Marie', 'Lucie']

print(hostia[0])         # Anna
print(hostia[2])         # Jana
print(hostia[-1])        # Lucie

#Výrez vráti nový zoznam. Číslo pred dvojtečkou sa do neho počíta, číslo za dvojtečkou už ne:
prvy_dvaja = hostia[0:2]
print(prvy_dvaja)        # ['Anna', 'Petra']

print(hostia[:2])        # ['Anna', 'Petra']
print(hostia[4:6])       # ['Marie', 'Lucie']
print(hostia[-2:6])      # ['Marie', 'Lucie']

#Index je hodnota, ide ho uložiť do premennej:
posledna= len(hostia) - 1
print(hostia[posledna])  # Lucie

#Šesť hostí má indexy 0 až 5. Index 6 už v zozname nie je:
#print(hostia[6])         # IndexError: list index out of range
print(hostia[5])         # Lucie
