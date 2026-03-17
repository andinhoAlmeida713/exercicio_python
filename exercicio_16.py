#16. Faça um algoritmo que receba um número de dois dígitos e exiba a soma dos 
dígitos (ex 45  4 + 5 = 9).


# Recebe o número de dois dígitos
termo = int(input("informe um número de dois dígitos: "))
# Separa os dígitos
dezena = termo // 10
unidade = termo % 10

# Calcula a soma dos dígitos
soma = dezena + unidade

# Exibe o resultado
print(f"A soma dos dígitos {dezena} e {unidade} é:{dezena+unidade}")