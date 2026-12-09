preus = {'motxilla': 45, 'llapis': 1, 'calculadora': 25}

nous_preus = {}

for producte, preu in preus.items():
    if preu > 20:
        nous_preus[producte] = preu

print(nous_preus)