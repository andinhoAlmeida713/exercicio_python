#4. Maior entre Três Números: Peça três números e exiba o maior.

# Algoritmo para encontrar o maior entre três números

# Função para encontrar o maior número
def encontrar_maior():
  # Lê os três números do usuário
  num1 = float(input("Digite o primeiro número: "))
  num2 = float(input("Digite o segundo número: "))
  num3 = float(input("Digite o terceiro número: "))

  # Encontra o maior número
  if num1 >= num2 and num1 >= num3:
    print(f"O maior número é: {num1}")
  elif num2 >= num1 and num2 >= num3:
    print(f"O maior número é: {num2}")
  else:
    print(f"O maior número é: {num3}")

# Chama a função para encontrar o maior número
encontrar_maior()