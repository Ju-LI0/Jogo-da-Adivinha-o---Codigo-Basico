# Jogo da Adivinhação

import random
num_secreto = random.randint(1,100) # Gerando o número 
chances = 1

print("Bem Vindo/a ao Jogo da Adivinhação")
while True:
    try:
        chute = int(input("Digite seu número de 1 a 100: "))
    except ValueError:
        print("Isso não é um número válido! Tente Novamente")
        continue # Volta para o inicio do Loop

    if chute > num_secreto: # Se o chute for maior 
        print("Mais Baixo") 
        chances += 1 # A cada chute, aumenta o numero de chances
        continue
    elif chute < num_secreto: # Se o chute for menor
        print("Mais Alto")
        chances += 1 # A cada chute, aumenta o numero de chances
        continue
    else:
        print(f"Parabens! O numero secreto era {num_secreto}, você acertou em {chances} chutes") # Mensagem parabenizando
    break

    