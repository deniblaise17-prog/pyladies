#Napíš funkciu obdlznik(sirka, vyska), ktorá z hviezdičiek vypíše obdĺžnik zadané veľkosti. 
#obdlznik(5, 3) vypíše tri riadky po piatich hviezdičkách.
def obdlznik(sirka, vyska):
    for i in range (vyska):
        print('*' * sirka)

obdlznik (15,30)