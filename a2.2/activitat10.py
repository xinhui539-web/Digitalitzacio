alumnes = {
    'Marta': {'edat': 18, 'nota_final': 8.5},
    'Joan': {'edat': 19, 'nota_final': 6.7}
}

def calcular():
    notes = {}

    for nom in alumnes:
        notes[nom] = alumnes[nom]['nota_final']

    print("Millor nota:", max(notes, key=notes.get))
    print("Mitjana:", round(sum(notes.values()) / len(notes), 2))

calcular()

alumnes['Laia'] = {'edat': 18, 'nota_final': 9.1}

calcular()