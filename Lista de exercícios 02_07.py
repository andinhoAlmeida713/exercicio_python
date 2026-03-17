#7. Nota do Aluno: Leia a nota de um aluno e informe se ele está aprovado (nota ≥ 7,0) ou reprovado. 


# Algoritmo para verificar a aprovação de um aluno

# Função para verificar a aprovação
def verificar_aprovacao():
  # Lê a nota do aluno
  nota = float(input("Digite a nota do aluno: "))

  # Verifica se a nota é válida
  if nota < 0 or nota > 10:
    print("Nota inválida. A nota deve ser entre 0 e 10.")
  # Verifica se o aluno está aprovado ou reprovado
  elif nota >= 7.0:
    print("O aluno está aprovado.")
  else:
    print("O aluno está reprovado.")

# Chama a função para verificar a aprovação
verificar_aprovacao()