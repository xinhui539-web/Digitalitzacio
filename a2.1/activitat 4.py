# Troba el valor més gran i el més petit dins d’una llista.

list_num = [2, 7, 4, 5, 1, 8, 3, 9, 6, 10]
maxim = None
minim = None
for elem in list_num:
    if (maxim == None or minim == None):
        maxim=elem
        minim=elem
    else:
        if elem<minim:
            minim=elem
        if elem>maxim:
            maxim=elem

print("El valor més gran és:", maxim)
print("El valor més petit és:", minim)
