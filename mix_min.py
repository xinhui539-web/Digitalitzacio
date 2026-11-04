list_num=[2,7,4,5,1,8,3,9,6,10]

# inicialitzo max i min
maxim= None
minim= None
# recorrer la llista de nums
    #si és el primer cop   
        #assigno valor max i min
    # sino comparo amb els valors de max i min
        #si valor< minim
            #actualitzo valor de min
        #si valor> max
            #actualitzo valor de max

for elem in list_num:
    if (maxim == None or minim == None):
        maxim=elem
        minim=elem
    else:
        if elem<minim:
            minim=elem
        if elem>maxim:
            maxim=elem
