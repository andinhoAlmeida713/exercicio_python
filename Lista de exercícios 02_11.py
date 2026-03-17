#11. Maioridade: Peça a idade de uma pessoa e diga se ela é maior ou menor de idade.

# Algoritmo para verificar a maioridade de uma pessoa

# Função para verificar a maioridade
def verificar_maioridade():
  # Lê a idade da pessoa
  idade = int(input("Digite a sua idade: "))

  # Verifica se a pessoa é maior ou menor de idade
  if idade < 0:
    print("Idade inválida.")
  elif idade < 18:
    print("Você é menor de idade.")
  else:
    print("Você é maior de idade.")

# Chama a função para verificar a maioridade
verificar_maioridade()
