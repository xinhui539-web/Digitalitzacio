# inserto sort significa ordenación por inserción
# -- Cogemos un munero de la llista
# -- Lo compara com los números anteriores
# -- Si los anteriores son mayores, lo movemos al derecha.
# -- Coloca el número en su posición correcta.

list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

for i in range(1, len(list_num)):
    numero = list_num[i]
    j = i - 1

    while j >= 0 and list_num[j] > numero:
        list_num[j + 1] = list_num[j]
        
        j = j - 1

    list_num[j + 1] = numero
    
print("Lista ordenada:", list_num)


