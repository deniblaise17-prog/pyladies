def pozdrav_a_vrat(meno):
    print('Zdravím,', meno)
    return 'hotovo' #akonáhle Python narazí na return, funkciu opustí
    print('Tento riadok sa nikdy nevypíše.')

print(pozdrav_a_vrat('Deni'))