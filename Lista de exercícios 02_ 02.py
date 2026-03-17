#2. Par ou Ímpar: Leia um número e exiba se ele é par ou ímpar.

# Algoritmo para verificar se um número é par ou ímpar

# Função para verificar se o número é par ou ímpar
def verificar_par_impar():
  # Lê o número do usuário
  num = int(input("Digite um número: "))

  # Verifica se o número é par ou ímpar
  if num % 2 == 0:
    print(f"O número {num} é par.")
  else:
    print(f"O número {num} é ímpar.")

# Chama a função para verificar se o número é par ou ímpar
verificar_par_impar()