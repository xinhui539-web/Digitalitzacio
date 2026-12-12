textdna = "atggatcattta"
contador = 0

for i in range(len(textdna)):
    if textdna[i] == "a":
        contador += 1
        print("Posición:", i)

print("Total:", contador)