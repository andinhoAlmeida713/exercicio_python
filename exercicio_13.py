#13. Faça um algoritmo que receba uma temperatura em Celsius e exiba o valor em Fahrenheit (F = C × 9/5 + 32). 


# Recebe a temperatura em Celsius

celsius = float(input("Digite a temperatura em Celsius: "))

# Converte para Fahrenheit

fahrenheit = (celsius * 9/5) + 32

# Exibe o resultado

print(f"{celsius}°C é igual a {fahrenheit:.2f}°F")