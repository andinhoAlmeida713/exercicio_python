#6. Classificação de Idade: Peça a idade de uma pessoa e diga se ela é criança (0 12), adolescente (13-17) ou adulta (18+)

# Algoritmo para classificar a idade de uma pessoa

# Função para classificar a idade
def classificar_idade():
  # Lê a idade do usuário
  idade = int(input("Digite a sua idade: "))

  # Verifica a faixa etária
  if idade < 0:
    print("Idade inválida.")
  elif idade <= 12:
    print("Você é uma criança.")
  elif idade <= 17:
    print("Você é um adolescente.")
  else:
    print("Você é um adulto.")

# Chama a função para classificar a idade
classificar_idade()