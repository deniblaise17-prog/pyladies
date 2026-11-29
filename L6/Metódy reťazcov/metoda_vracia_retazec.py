slovo = 'pyladies'

slovo.upper() #zavoláme metódu a s výsledkom nič nerobíme:
print(slovo)            # pyladies
#Riadok so slovo.upper() prebehol. Veľké písmená nikde nie sú, pretože metóda výsledok vrátila a nikto si ho nevzal. 

print(slovo.upper())    # PYLADIES

velke = slovo.upper()
print(velke)            # PYLADIES

print(slovo)