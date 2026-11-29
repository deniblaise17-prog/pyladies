def skontroluj_dlzku_hesla(heslo):
    if len(heslo) < 8:
        print(heslo, '– prikrátke')
    else:
        print(heslo, '– pridlhé')

skontroluj_dlzku_hesla('kolo')