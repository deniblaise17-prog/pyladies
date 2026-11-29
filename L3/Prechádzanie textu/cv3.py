# Analýza věty. Uživatel zadá větu. Projdi ji znak po znaku a vypiš počet znaků, počet samohlásek, počet mezer a počet slov ve větě.
#(Počet slov = počet mezer + 1.)
veta = input('zadaj vetu:') #NESMIEM dávať práydne riadky a musím robiť odrážky!!!!!!!
samohlasky = 0
medzery = 0
for pismeno in veta:
    if pismeno in "aeiou":
        samohlasky = samohlasky + 1
    if pismeno == " ":
        medzery = medzery + 1          
print("počet medzier:", medzery)
print("počet slov:", medzery + 1)
print ('počet znakov:', len(veta))
print("počet samohlások:", samohlasky)







