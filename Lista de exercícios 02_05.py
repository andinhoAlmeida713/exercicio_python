#5. Verificação de Igualdade: Leia dois números e informe se eles são iguais ou diferentes.

# Algoritmo para verificar se dois números são iguais ou diferentes

# Função para verificar a igualdade
def verificar_igualdade():
  # Lê os dois números do usuário
  num1 = float(input("Digite o primeiro número: "))
  num2 = float(input("Digite o segundo número: "))

  # Verifica se os números são iguais ou diferentes
  if num1 == num2:
    print("Os números são iguais.")
  else:
    print("Os números são diferentes.")

# Chama a função para verificar a igualdade
verificar_igualdade()