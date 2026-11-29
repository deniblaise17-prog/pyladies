#Záleží na poradí, v ktorom sa funkcia volá.
#Python si pri šítaní definicie funkciu len zapamätá, ale nepozrie sa do nej.
print('PRED definíciou') #vypíše sa ako 1.

def pozdrav():
    print('VO VNÚTRI funkcie') 

print('PO definícii') #vypíše sa ako 2.
pozdrav() #vypíše sa ako 3.
print('PO zavolání') #vypíše sa ako 4.