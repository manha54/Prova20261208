print("Algoritmo ")
print()


#A valor = float(input("Informe o valor"))
pagamento = float(input("Informe a forma de pagamento"))
print("Calculadora de desconto de 10%")

preco = float(input("Digite o preço do produto: "))

desconto = preco * 0.10
valor_final = preco - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor com desconto: R$ {valor_final:.2f}")

pagamento = float(input("Informe a forma de pagamento"))
print("Calculadora de desconto de 5%")

preco = float(input("Digite o preço do produto: "))

desconto = preco * 0.5
valor_final = preco - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor com desconto: R$ {valor_final:.2f}")

#D print("Cálculo de acréscimo de 15%")
print()

valor = float(input("Digite o valor da compra: "))
pagamento = int(input("Digite a quantidade de parcelas: "))

if pagamento == 4:
    valor = valor * 1.15
    print(f"Valor com acréscimo: R$ {valor:.2f}")
    print(f"Valor de cada parcela: R$ {valor / 4:.2f}")
else:
    print(f"Valor total: R$ {valor:.2f}")

