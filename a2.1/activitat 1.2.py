llista=['Maria','Jose','Pepe','Ana']

print("mostra el primer element", llista[0])
#El fallo que tienes en tu código es que estás intentando acceder a llista[4], pero la lista solo tiene 4 elementos (Maria, Jose, Pepe, Ana).
# print(llista[0])
# print(llista[1])
# print(llista[2])
# print(llista[3])
# print(llista[4]) # Esto generará un error de índice fuera de rango



# como no se puede utilizar llista[-1]

ultim= len(llista)-1
print("mostra l'últim element", llista[ultim])