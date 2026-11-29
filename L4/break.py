from random import randrange
hod = randrange(1, 7)
while hod != 6:
    if hod == 1:
        print('Padla jednička, končíme.')
        break                 # break = okamžite opusť cyklus
    print('Padlo', hod, '- hádžeme znovu.')
    hod = randrange(1, 7)
print('Koniec hry.')