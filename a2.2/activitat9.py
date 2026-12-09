notes = {
    'Anna': [8, 9, 7],
    'Pau': [5, 6, 6]
}

mitjanes = {}

for alumne, llista in notes.items():
    mitjana = round(sum(llista) / len(llista), 2)
    mitjanes[alumne] = mitjana
    print(alumne, "→", mitjana)

millor = max(mitjanes, key=mitjanes.get)

print("Millor mitjana:", millor)