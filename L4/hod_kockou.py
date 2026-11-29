from random import randrange
hod = randrange(1, 7)
while hod != 6:
    print("Padlo", hod, "- hádžeme znovu.")
    hod = randrange(1, 7)     # DŮLEŽITÉ: měníme proměnnou z podmínky
print("Šestka! Možeš začať.")