n1 = int(input("Digite o primeiro número: "))
total = 0
i = 0
while i < n1:
    n2 = int(input(f"Digite o {i+1}º número: "))
    total += n2
    i += 1

print(f"A media desses números é {total/n1:.2f}")
