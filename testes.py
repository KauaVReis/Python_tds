print(list(range(10, -10, -1)))
print(list(range(100, -110, -10)))
print(max(list(range(100, -110, -10))))
print(min(list(range(100, -110, -10))))

print(list(map(lambda x: x * x, range(100))))
print(list(filter(lambda x: x % 2 == 0, range(100))))

pares = [(1, 2), (3, 1), (5, 4)]
pares_ordenados = sorted(pares, key=lambda par: par[1])

print(pares_ordenados)


print()


def crivo_de_eratostenes(limite):
    primos = []
    e_primo = [True] * (limite + 1)
    e_primo[0] = e_primo[1] = False

    for num in range(2, int(limite**0.5) + 1):
        if e_primo[num]:
            for multiplo in range(num*num, limite + 1, num):
                e_primo[multiplo] = False

    for num in range(2, limite + 1):
        if e_primo[num]:
            primos.append(num)

    return primos


# Exemplo: Calcular primos até 100
limite = 1000
primos = crivo_de_eratostenes(limite)
print(f"Primos até {limite}: {primos}")
print(f"Contagem total: {len(primos)}")
