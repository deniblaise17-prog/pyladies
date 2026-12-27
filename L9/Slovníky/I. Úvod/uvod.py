#Na konci predošlej lekcie sme hľadali, čo prinesie Petra. Zoznam dvojíc musel prejsť cyklom,
#pokým sme to nenašli:
darceky = [('Betka', 'pivo'), ('Diana', 'pastelky'), ('Denisa', 'fox')]

for meno, darcek in darceky:
    if meno == 'Betka':
        print(darcek)        # pivo

#Slovník ukladá dvojice: kľúč a hodnotu. Na rozdiel od zoznamu, kde sa k hodnote pristupuje indexom, pri slovniku sa používa kľúč. 
#Slovník umožňuje rýchly prístup k hodnote podľa kľúča, bez potreby prechádzania celého zoznamu.

#Slovník sa píše do zložených zátvoriek. Pred dvojbodkou je kľúč, za ňou je hodnota a dvojica oddeľujúca čiarky:
darceky = {'Betka': 'pivo', 'Diana': 'víno', 'Denisa': 'fox'}
print(darceky['Betka'])  # pivo

print(darceky)        # {'Betka': 'pivo', 'Diana': 'pastelky', 'Denisa': 'fox'}
print(len(darceky))   # 3 – počet dvojic

#Ak sa v f-stringu číta hodnota podľa textového kľúča, tak kľúč sa píše do apostrofov.
#Rovnaké úvodzovky ako okolo celého f-stringu by ho ukončili:
print(f'Darček pre Betku: {darceky["Betka"]}')  # Darček pre Betku: pivo

#Slovník funguje ako prekladový slovník: nájdeme slovo a vedľa neho stojí preklad.
#Anglicky sa mu hovorí dictionary, v Pythone skrátene dict. To slovo je v chybových hláškach.
preklady = {'pes': 'dog', 'kočka': 'cat', 'večierok': 'party'}
print(preklady['večierok'])  # party

#Hľadá se len jedným smerom, podobne ako v telefónnom zozname ide dohľadať podľa mena číslo, ale podľa čísla meno nie:
#print(preklady['dog'])  # ->toto nefunguje, lebo kľúčom je slovo v slovenčine, nie v angličtine
telefony = {'Deni': "+420 704 704 669", 'Betka': "+421 917 806 499"}
print(telefony["Deni"])     # +420 704 704 669

#V zozname je kľúčom poradie (index). V slovníku si klúč vyberáte samai. Najčastejšie je to text, ale môže to byť aj číslo:
miestenky = {13: 'Deni', 24: 'Diana', 19: 'Betka'}
print(miestenky[24])             # Diana

#Hodnotou môže byť napr.: text, číslo, True a False, zoznam i n-tica. Klúčom býva text alebo číslo:
oblubene = {'Betka': ['víno', 'slepačia polievka'], 'Diana': ['maľovanie'], 'Deni': ['fox', 'cestovanie'], 'Anna': ['dort', 'víno']}
print(oblubene['Betka'])     # ['víno', 'slepačia polievka']

#V jednom slovníku môžu byť hodnoty rôznych druhov. Keď v slovníku hľadáme (obľúbené veci, miestenky ap.), držíme hodnoty rovnakého druhu, inak by sme u každej museli sledovať, či s ňou ide o prípustné operácie.
