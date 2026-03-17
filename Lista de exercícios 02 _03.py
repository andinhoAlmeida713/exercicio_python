#3. Maior entre Dois Números: Peça dois números e exiba o maior deles.

# Algoritmo para encontrar o maior entre dois números

# Função para encontrar o maior número
def encontrar_maior():
  # Lê os dois números do usuário
  num1 = float(input("Digite o primeiro número: "))
  num2 = float(input("Digite o segundo número: "))

  # Encontra o maior número
  if num1 > num2:
    print(f"O maior número é: {num1}")
  elif num2 > num1:
    print(f"O maior número é: {num2}")
  else:
    print("Os números são iguais.")

# Chama a função para encontrar o maior número
encontrar_maior()
