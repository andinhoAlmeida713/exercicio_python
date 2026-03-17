#9. Faça um algoritmo que receba quatro números (a, b, c, d) e exiba o resultado da expressão (a × b) - (c × d).
# Recebe os quatro números

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))
d = float(input("Digite o valor de d: "))

# Calcula a expressão

resultado = (a * b) - (c * d)

# Exibe o resultado

print(f"O resultado da expressão é: {resultado}")