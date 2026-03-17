import random
numero_secreto = random.randint(1,100)
palpite = 0
tentativas =0
while palpite != numero_secreto:
    palpite = int(input("tente adivinhar o numero"))

    tentativas = tentativas + 1

    if palpite > numero_secreto:
        print("numero alto")

    else:
        print("Muito Baixo!")
print(f"parabens!! Você acertou em {tentativas} tentativas")
