#12. Acesso ao Sistema: Peça um nome de usuário e senha. Se forem "admin" e "1234", exiba "Acesso permitido"; senão, "Acesso negado".

# Algoritmo para verificar o acesso ao sistema

# Função para verificar o acesso
def verificar_acesso():
  # Lê o nome de usuário e a senha
  usuario = input("Digite o nome de usuário: ")
  senha = input("Digite a senha: ")

  # Verifica se o usuário e a senha são válidos
  if usuario == "admin" and senha == "1234":
    print("Acesso permitido")
  else:
    print("Acesso negado")

# Chama a função para verificar o acesso
verificar_acesso()