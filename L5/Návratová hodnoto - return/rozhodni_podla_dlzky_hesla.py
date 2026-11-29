def je_heslo_dost_dlhe(heslo):
    return len(heslo) >= 4

heslo = input('Zvoľ si heslo: ')
if je_heslo_dost_dlhe(heslo):
    print('Heslo je prijaté.')
else:
    print('Príliš krátke, skús ďaľšie.')