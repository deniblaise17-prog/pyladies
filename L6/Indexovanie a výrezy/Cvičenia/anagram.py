#5. Spýtaj sa na slovo a vypíš, či se číta rovnako spredu a zozadu. Na veľkosti písmen  nezáleží, takže "Oko" prejde tiež.
slovo=input ('zadaj prosím slovo: ').strip().lower()

if slovo == slovo[::-1]:
    print(f'{slovo} číta sa to rovnako spredu a zozadu.')
else:
    print(f'{slovo} je to niečo iné spredu a zozadu.')