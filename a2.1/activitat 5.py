 # Donada una llista amb elements repetits, crea una nova llista sense duplicats.  Crear una llista Nova
list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]
lista_nova = []
for elem in list_num:
    if elem not in lista_nova:
        lista_nova.append(elem)
print("La nova llista sense duplicats és:", lista_nova)
