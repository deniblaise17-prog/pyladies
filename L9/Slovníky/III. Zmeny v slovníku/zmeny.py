darceky = {'Betka': 'veterník', 'Diana': 'punčový rez'}

#Novú dvojicu pridáme priradením:
darceky['Deni'] = 'palacinky'
print(darceky)    # {'Betka': 'veterník', 'Diana': 'punčový rez', 'Deni': 'palacinky'}
#Dvojice zostávajú v poradí, v akom sú pridané.

#Rovnaký zápis hodnotu prepíše, ak kľúč už v slovníku je. Diana si to rozmyslela:
darceky["Diana"] = "bageta s kuracími cripsami"
print(darceky)    # {'Betka': 'veterník', 'Diana': 'bageta s kuracími cripsami', 'Deni': 'palacinky'}

#Hodnoty se  môžu opakovať:
darceky['Bohuš'] = 'veterník'
print(darceky)    # {'Betka': 'veterník', 'Diana': 'bageta s kuracími cripsami', 'Deni': 'palacinky', 'Bohuš': 'veterník'}

#Dianu ide vyhodiť metódou pop. Táto v slovníku odeberie dvojicu podľa kľúače a vráti jej hodnotu:
darcek = darceky.pop('Diana')
print(darcek)    # bageta s kuracími cripsami
print(darceky)    # {'Betka': 'veterník', 'Deni': 'palacinky', 'Bohuš': 'veterník'}

#Hodnotu ide zmeniť aj výpočtom. Spočítame počet pohárov, ktoré vypili Betka a Deni:
poháre = {'Betka': 4, 'Deni': 1}
poháre['Deni'] = poháre['Deni'] + 1
print(poháre)  # {'Betka': 4, 'Deni': 2}
#Najskôr sa vyhodnotí pravá strana: prečíta sa 1, pričíta sa 1 a výsledok 2 sa uloží späť pod kľúč "Deni".



