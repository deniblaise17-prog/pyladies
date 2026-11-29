#1. Vypíš číslo karty tak, aby boli vidieť len posledné 4 číslice. Zvyšok nahraď hviezdičkami, nech ich je presne toľko ako skrytých číslic.
cislo = '4539112233447788'
print("*" * (len(cislo) - 4) + cislo[-4:])
