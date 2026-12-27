#Súbor skončí po spustení chybou:
darceky = {'Deni': 'francúzske zemiaky', 'Betka': 'rezeň s ryžou', 'Diana': 'bageta so šunkou'}

#Zápis v slovníku hľadá medzi klúčmi, nie medzi hodnotami:
print("Betka" in darceky)     # True
print("bageta so šunkou" in darceky)      # False – bageta so šunkou je hodnota, nie kľúč

#Čítanie kľúče, ktorý v slovníku nie je, skončí chybou. Preto se pred čítením hodí spýtať sa, či tam kľúč je:
meno = "Lena"

if meno in darceky:
    print(darceky[meno])
else:
    print(f'{meno} nie je na zozname.')     # Petr nie je na zozname.
    
#Kratšia cesta je metóda get. Ak kľúč chýba, nespadne a vráti None:
print(darceky.get('Deni'))   # francúzske zemiaky
print(darceky.get('Lena'))   # None

#To, či niekto dostane darček, zistíme zápisom is None:
darcek = darceky.get('Lena')
if darcek is None:
    print('Lena nič nedostane.')   # Lena nič nedostane

#rozdiel medzi "is" a "==":
#porovnanie == se pýta, či majú dve veci rovnaký obsah 
#zápis is sa pýta, či ide o tú istú vec
#kópia zoznamu má rovnaký obsah, ale je to iný zoznam

hostia = ['Deni', 'Diana']
catering = hostia.copy()

print(catering == hostia)    # True – rovnaký obsah
print(catering is hostia)    # False – dva rôzne zoznamy

#None existuje v Pythonu len jedno. Otázka, či máme None, znamená či je to práve toto jedno None, a to je otázka pro is.
#Zápis == None by většinou fungoval tiež, ale is None je presnejšie a takto je bežne v kódoch.
print(darceky.get('Lena', 'nič'))    # nič

#Kľúče rozlišují veľké a malé písmená. "deni" je iný kľúč než "Deni":
print('deni' in darceky)     # False

#Ak kľúč chýba a číta sa s hranatými zátvorkami, program spadne. Je to obdoba IndexError zo zoznamov: číta niečo, čo tam nie je.
#print(darceky['Lena'])       # KeyError: 'Lena'

