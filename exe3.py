print("Algoritmo que solicite 12 números e coloque em ordem")
print()

a = []

for i in range(12):
    numero = int(input(f"Digite o {i + 1}º valor: "))
    a.append(numero)

print("\nValores digitados:")

for numero in a:
    print(numero)
    list.sort()
    