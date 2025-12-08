pares = []
impares = []
for i in range(1, 6):
    n1 = int(input(f"Digite o {i}º número: "))
    if i % 2 == 0:
        pares.append(n1)
    else:
        impares.append(n1)
print(f"Os seguintes números são pares: {pares}")
print(f"Os seguintes números são impares: {impares}")
