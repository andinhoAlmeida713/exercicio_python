#8. Classificação de Peso: Leia o peso de uma pessoa e informe se está abaixo do peso (< 18,5), peso ideal (18,5 a 24,9) ou sobrepeso (≥ 25,0).

# Algoritmo para classificar o peso de uma pessoa

# Função para classificar o peso
def classificar_peso():
  # Lê o peso e a altura do usuário
  peso = float(input("Digite o seu peso (em kg): "))
  altura = float(input("Digite a sua altura (em metros): "))

  # Calcula o IMC
  imc = peso / (altura ** 2)

  # Verifica a classificação do peso
  if imc < 18.5:
    print(f"Seu IMC é {imc:.2f}. Você está abaixo do peso.")
  elif 18.5 <= imc <= 24.9:
    print(f"Seu IMC é {imc:.2f}. Você está no peso ideal.")
  elif 25.0 <= imc <= 29.9:
    print(f"Seu IMC é {imc:.2f}. Você está com sobrepeso.")
  else:
    print(f"Seu IMC é {imc:.2f}. Você está com obesidade.")

# Chama a função para classificar o peso
classificar_peso()