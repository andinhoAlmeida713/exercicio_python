#13. Cálculo de Desconto: Leia o valor de um produto e, se for maior que R$ 100, aplique 10% de desconto.

# Algoritmo para calcular o desconto de um produto

# Função para calcular o desconto
def calcular_desconto():
  # Lê o valor do produto
  valor = float(input("Digite o valor do produto: R$ "))

  # Verifica se o valor é maior que R$ 100
  if valor > 100:
    desconto = valor * 0.10
    valor_com_desconto = valor - desconto
    print(f"Desconto de 10%: R$ {desconto:.2f}")
    print(f"Valor com desconto: R$ {valor_com_desconto:.2f}")
  else:
    print(f"Valor do produto: R$ {valor:.2f}")

# Chama a função para calcular o desconto
calcular_desconto()
