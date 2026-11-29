#Napíš asserty podľa zadania. Keď niekorý neprejde, oprav funkciu.

#Funkcia uprav_meno dostane meno tak, ako ho niekdo napísal do formulára, a vráti ho upravené: bez medzier na začiatku a na konci, 
# 1. písmeno veľké a ostatné malé.

#" jana " → "Jana" "PETRA" → "Petra" "eva" → "Eva"

def uprav_meno(meno):
    return meno.capitalize().strip()

#assert uprav_meno('  jana ') == 'Jana' má to spadnúť na 1.assert
assert uprav_meno('PETRA') == 'Petra'
assert uprav_meno('eva') == 'Eva'

print(uprav_meno("  jana "))     # jana


print('platí')

#Mezery zmizely, ale první písmeno zůstalo malé. capitalize dá velké písmeno prvnímu znaku – a prvním znakem byla mezera. 
#Mezery se musí uklidit dřív, než se zvětšuje: nejdřív strip, pak capitalize.

#Další dva asserty by prošly i s chybou. Chybu našel jen ten vstup, který měl mezery na začátku. Zkoušej vstupy, které se od sebe liší.
