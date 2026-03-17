#Peça oa usuario para inserir um numero e exiba a tabuada de 1 a 10 utilizando um loby while

numero = int(input("Digite um número: "))

indice = 1

while indice <= 10:
    resultado = numero * indice
    print(f"{numero} x {indice} = {resultado}")
    indice += 1
