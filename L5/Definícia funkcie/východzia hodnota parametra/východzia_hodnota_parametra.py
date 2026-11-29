def skontroluj_heslo(heslo, min_dlzka=8):
    if len(heslo) < min_dlzka:
        print(heslo, '– prikrátke')
    else:
        print(heslo, '– pridlhé')

skontroluj_heslo('pyladies')          # min_dlzka zostane 8
skontroluj_heslo('pyladies', 20)      # 20 prebije východziu hodnotu