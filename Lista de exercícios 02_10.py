#10. Número de Dígitos: Peça um número inteiro e informe se ele tem um, dois ou três dígitos.

# Algoritmo para contar o número de dígitos de um número inteiro

# Função para contar os dígitos
def contar_digitos():
  # Lê o número inteiro
  num = int(input("Digite um número inteiro: "))

  # Verifica o número de dígitos
  if num < 0:
    num = -num  # Converte para positivo
  if num < 10:
    print("O número tem 1 dígito.")
  elif num < 100:
    print("O número tem 2 dígitos.")
  elif num < 1000:
    print("O número tem 3 dígitos.")
  else:
    print("O número tem mais de 3 dígitos.")

# Chama a função para contar os dígitos
contar_digitos() 