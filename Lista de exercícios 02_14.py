#14. Verificação de Número Primo (para números 1 a 5): Peça um número de 1 a 5 e informe se ele é primo.

# Algoritmo para verificar se um número é primo (1 a 5)

# Função para verificar se o número é primo
def verificar_primo():
  # Lê o número
  num = int(input("Digite um número de 1 a 5: "))

  # Verifica se o número está no intervalo válido
  if num < 1 or num > 5:
    print("Número inválido. Digite um número de 1 a 5.")
  else:
    # Verifica se o número é primo
    if num in [2, 3, 5]:
      print(f"O número {num} é primo.")
    elif num in [1, 4]:
      print(f"O número {num} não é primo.")
    else:
      print(f"O número {num} não é primo.")

# Chama a função para verificar se o número é primo
verificar_primo()