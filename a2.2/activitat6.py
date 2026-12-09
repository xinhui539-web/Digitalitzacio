frase = input("Introdueix una frase: ").lower().split()

freq = {}

for paraula in frase:
    paraula = paraula.strip(".,;:!?")
    freq[paraula] = freq.get(paraula, 0) + 1

print(freq)

mes_frequent = max(freq, key=freq.get)
print("La paraula més freqüent és:", mes_frequent)