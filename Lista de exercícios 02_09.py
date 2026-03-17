#9. Categoria de Atleta: Peça a idade de um atleta e classifique como infantil (até 12 anos), juvenil (13 a 17) ou adulto (18+)

# Algoritmo para classificar a categoria de um atleta

# Função para classificar a categoria
def classificar_categoria():
  # Lê a idade do atleta
  idade = int(input("Digite a idade do atleta: "))

  # Verifica a categoria do atleta
  if idade <= 12:
    print("O atleta é da categoria Infantil.")
  elif 13 <= idade <= 17:
    print("O atleta é da categoria Juvenil.")
  else:
    print("O atleta é da categoria Adulto.")

# Chama a função para classificar a categoria
classificar_categoria()