#6.Ptej se na heslo. Když uživatel zadá "pyladies", vypiš "Vítej!" a skonči.
#Když se splete třikrát, vypiš "Zablokováno." a skonči taky. 
#Z cyklu se v obou případech dostaneš příkazem break.
pokusy = 0
while True:
    heslo = input('zadaj heslo: ')
    pokusy = pokusy + 1
    if heslo == 'pyladies':
        print('VITAJ!')
        break
    if pokusy == 3 :
        print('zablokované')
        break
    print('ZLE, skús to znovu.')